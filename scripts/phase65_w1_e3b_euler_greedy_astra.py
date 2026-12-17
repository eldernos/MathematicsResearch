"""Exact tests for the frozen Euler chain and its two-tail recurrence."""

import ast
import sys
from bisect import bisect_right
from fractions import Fraction as F
from functools import cache
from itertools import permutations
from math import gcd, isqrt, lcm
from pathlib import Path


def require(test, witness):
    if not test:
        raise ValueError(witness)


def audit(source):
    banned = {"float", "complex", "eval", "exec", "compile", "__import__"}
    for x in ast.walk(ast.parse(source)):
        require(not isinstance(x, (ast.Div, ast.Assert)), "operator")
        if isinstance(x, ast.Constant):
            require(type(x.value) in (int, str, bytes, bool, type(None)), "literal")
        if isinstance(x, (ast.Name, ast.Attribute)):
            require(getattr(x, "id", getattr(x, "attr", "")) not in banned, "name")
        if isinstance(x, ast.BinOp) and isinstance(x.op, ast.Pow):
            require(isinstance(x.right, ast.Constant) and type(x.right.value) is int
                    and x.right.value >= 0, "exponent")


def power(a, n):
    require(type(n) is int and n >= 0 and type(a) is int, "power")
    return pow(a, n)


def self_test():
    source = Path(__file__).read_bytes()
    require(b"\r" not in source, "CR")
    audit(source)
    cases = ("3.0", "1j", "float()", "complex(1)", "m.float", "m.complex",
             "1/3", "a/=2", "assert True", "3**-1", "3**z", "eval('0')")
    for bad in cases:
        try:
            audit(bad)
        except ValueError:
            continue
        raise ValueError(bad)
    try:
        power(2, -1)
    except ValueError:
        return f"AST rejects={len(cases)} power guard active"
    raise ValueError("power guard")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def det4(rows):
    value = 0
    for p in permutations(range(4)):
        neg = sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))
        value += power(-1, neg) * rows[0][p[0]] * rows[1][p[1]] * rows[2][p[2]] * rows[3][p[3]]
    return value


def step(z, row, back=False):
    """Forward from z, or its exact inverse from z+4 to z."""
    p, a, b, c = row
    t = z + 2
    if back:
        return p, -c, 2*t*c - b, -a + t*b - t*t*c
    return p, -t*t*a - t*b - c, -2*t*a - b, -a


def fractional_series(n):
    """Integer coefficients through degree n in 1/z, z=4k."""
    zero = [0] * (n + 1)

    def inverse(c, tail):
        # 1/(z+c+tail), tail has no constant term.
        out = zero.copy()
        out[1] = 1
        for j in range(2, n + 1):
            out[j] = -c*out[j-1] - sum(tail[i]*out[j-1-i] for i in range(1, j-1))
        return out

    def product(a, b):
        return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(n+1)]

    x = y = zero
    for j in reversed(range(n)):
        x = inverse(-2 - 4*j, x)
        y = inverse(6 + 4*j, y)
    a = inverse(2, [u+v for u, v in zip(x, y)])
    xa = product(x, a)
    b = [2*u for u in xa]
    b[0] = -1
    c = [u-v for u, v in zip(product(x, xa), x)]
    require(a[:4] == [0, 1, -2, 2] and c[:4] == [0, -1, -2, -2], "seeds")
    return a, b, c


def annihilator(rows):
    """A primitive integer null vector by exact forward elimination."""
    pivots = []
    mat = [list(map(F, row)) for row in rows]
    for col in range(len(mat[0])):
        start = len(pivots)
        idx = next((j for j in range(start, len(mat)) if mat[j][col]), None)
        if idx is None:
            x = [F(0)] * len(mat[0])
            x[col] = F(1)
            for j in reversed(range(start)):
                k = pivots[j]
                x[k] = -dot(mat[j], x) * F(1, mat[j][k])
            d = lcm(*(v.denominator for v in x))
            out = [int(v*d) for v in x]
            require(gcd(*out) == 1 and all(dot(row, out) == 0 for row in rows), "null")
            return out
        mat[start], mat[idx] = mat[idx], mat[start]
        pivots.append(col)
        for j in range(start+1, len(mat)):
            m = mat[j][col] * F(1, mat[start][col])
            if m:
                mat[j] = [v-m*w for v, w in zip(mat[j], mat[start])]
    raise ValueError("nullity")


def approximants(h):
    d = 7*h//2
    series = fractional_series(d+h)
    equations = [s[j:j+d+1] for s in series for j in range(1, h+1)]
    p = annihilator(equations)
    cap = power(128*h, 28*h)
    size = power(128*h, d+h)
    require(max(map(abs, p)) <= cap and max(abs(a) for r in equations for a in r) <= size,
            "height")
    require(power(cap+1, d+1) > power(2*(d+1)*size*cap+1, 3*h), "pigeonhole")
    polys = [p] + [[dot(p[j:], s[:d+1-j]) for j in range(d+1)] for s in series]

    def block(z, r):
        rows = []
        for i in range(r, r+4):
            a = z+4*i
            row = tuple(sum(v*power(a, j) for j, v in enumerate(poly)) for poly in polys)
            for j in reversed(range(i)):
                row = step(z+4*j, row, True)
            for j in range(i, 0):
                row = step(z+4*j, row)
            rows.append(row)
        return rows

    # Ordinary polynomial degree bound before cancellations is 4d+12.
    diffs = [det4(block(z, 0)) for z in range(4*d+13)]
    degree = -1
    while any(diffs):
        degree += 1
        diffs = [v-u for u, v in zip(diffs, diffs[1:])]
    require(0 <= degree <= h//2+9, "det degree")
    return block, degree


def columns():
    q, p = [1, 1], [1, 3]
    cf = [(2, 1), (3, 1)]
    for k in range(1, 420):
        for a in (q, p):
            a.append((4*k+2)*a[-1]+a[-2])
        for sign in (-1, 1, 0):
            div = 2 if sign else 1
            r, d = ((a[-1]+sign*a[-2])//div for a in (p, q))
            i = len(cf)
            u, v = cf[-1]
            j = 2*((i+1)//3) if i % 3 == 2 else 1
            require((r, d) == (j*u+cf[-2][0], j*v+cf[-2][1]), "triple")
            require(r*v-d*u == power(-1, i+1), "CF determinant")
            cf.append((r, d))
        require(p[k]*q[k-1]-p[k-1]*q[k] == 2*power(-1, k-1), "Pade determinant")
    return q, p, cf


Q, E, CF = columns()
FACT = [(1, 1)]
for index in range(1, 1401):
    num, den = FACT[-1]
    FACT.append((index*num+1, index*den))
TOP, BOT = FACT[-1]


def values(k, a, m):
    """m times the normalized symmetric column, evaluated at e=a/m."""
    i = power(-1, k)*(Q[k]*a-E[k]*m)
    j = power(-1, k-1)*(Q[k-1]*a-E[k-1]*m)
    nums = (Q[k]*i, Q[k-1]*i-Q[k]*j, -Q[k-1]*j)
    require(Q[k-1]*i+Q[k]*j == 2*m, "Wronskian")
    return (2*m,) + nums


def effective(block):
    """Newton coefficients at 16384 for the full half-line of integral z."""
    def bounds(z):
        rows = block(z, -2)
        yield det4(rows)
        for row in rows:
            yield z**74 - row[0]
            yield z**74 + row[0]
        for i in (0, 1):
            for j in (0, 1):
                a, c, d, e = i, 1, j, 1
                for m in reversed(range(56)):
                    a, c = c, (z-2-4*m)*c+a
                    d, e = e, (z+6+4*m)*e+d
                den = (z+2)*c*e+a*e+c*d
                yield den
                nums = (c*e, a*e-c*((z+2)*e+d), -a*((z+2)*e+d))
                for row in rows:
                    for v, w in zip(row[1:], nums, strict=True):
                        r = z**5*(v*den-row[0]*w)
                        yield den-r
                        yield den+r

    tests = list(zip(*(bounds(z) for z in range(16384, 16384+349)), strict=True))
    require(len(tests) == 109, "polynomial roster")
    for i, seq in enumerate(tests):
        if i == 0 and seq[0] < 0:
            seq = [-x for x in seq]
        require(seq[0] > 0, ("anchor", i))
        j = 0
        while seq:
            require(seq[0] >= 0, ("Newton", i, j))
            seq = [b-a for a, b in zip(seq, seq[1:])]
            j += 1
    return len(tests)


def ranks():
    for k in range(1, 419):
        for a in (TOP, TOP+1):
            v = values(k, a, BOT)
            w = values(k+1, a, BOT)
            require(v[1] > 0 and step(4*k, v) == w and step(4*k, w, True) == v, "tensor")
    results = []
    for h in (4, 8, 12, 16, 20, 24):
        block, degree = approximants(h)
        best = -1000000
        for k in (64, 192, 384):
            for r in (-h//4-5, 0, h//4+5):
                rows = block(4*k, r)
                require(det4(rows) == det4(block(4*(k+r), 0)) != 0, "rank")
            rows = block(4*k, -2)
            err = max(abs(2*BOT*row[j] - row[0]*v[j])
                      for a in (TOP, TOP+1) for v in (values(k, a, BOT),)
                      for row in rows for j in (1, 2, 3))
            best = max(best, BOT.bit_length()-err.bit_length()-1)
        results.append((h, degree, best))
    require(len(results) == 6 and results[-1][-1] >= 10, "finite ranks")
    return f"rank (h,degree,best bits)={results} Newton={effective(block)}"


def logbox(a):
    x = F(a-1, a+1)
    y, s = x, F(0)
    for j in range(32):
        s += 2*y*F(1, 2*j+1)
        y *= x*x
    return s, s+2*y*F(1, 65)*F(1, 1-x*x)


def horizon(b, h):
    n = power(2, h)
    out = []
    for x in logbox(2):
        x *= h
        y = x*x
        u = -(-y.numerator//y.denominator)
        k = -1
        while (b+1)*power(b, k+2)*x**3 <= n:
            k += 1
        out.append((u, k))
    require(out[0] == out[1], "schedule")
    return out[0]


def chain(b):
    s = b-1
    base = power(b, 56)
    P, R, hit, exc = [], [], [], []
    for j in range(1201):
        q = s*power(b, j)
        lo = q*TOP*base//BOT
        require(q*(TOP+1)*base//BOT == lo, "factorial ambiguity")
        p = (lo+base//2)//base
        r = lo-base*p
        require(r*(r+1) > 0 and max(abs(r), abs(r+1))*2 <= base, "nearest")
        small, large = sorted((abs(r), abs(r+1)))
        def status(y):
            return ((b+1)*y >= base, power(b, 7*j)*((b+1)*y)**8 < (b*base)**8)
        require(status(small) == status(large), "clip")
        P.append(p)
        R.append(r)
        hit.append(status(small)[0])
        exc.append(status(small)[1])
    def t(u):
        return hit.index(True, u)

    @cache
    def digit(i):
        return (power(b, i)*TOP//BOT) % b

    sq = [q*q for q in Q]
    cf16 = [q**16 for _, q in CF]
    denoms = [d for _, d in FACT]

    @cache
    def lattice(u):
        q, p = s*power(b, u), P[u]
        k = bisect_right(sq, power(b, t(u)))-1
        sig = power(-1, k-1)
        a, h = sig*(Q[k-1]*p-E[k-1]*q), sig*(E[k]*q-Q[k]*p)
        require(a*Q[k]+h*Q[k-1] == 2*q and a*E[k]+h*E[k-1] == 2*p, "lattice")
        for end in (TOP, TOP+1):
            v = values(k, end, BOT)
            require(dot((a*a, a*h, h*h), v[1:]) == power(-1, k)*4*q*(q*end-p*BOT),
                    "two tails")
        d = 2*u-t(u)
        require(max(a*a, h*h)*power(b, max(0, -d))
                <= 64*(4*k+2)**2 * power(b, max(0, d)), "balance")
        return k, a, h

    @cache
    def cfbox(j):
        r = power(b, 15*j)
        i = bisect_right(cf16, r)-1
        return sorted(F(*CF[m]) for m in (i+4, i+5))

    def band(j, lower, upper):
        q = s*power(b, j)
        p = P[j]
        lo, hi = q*lower-p, q*upper-p
        require(lo*BOT <= q*TOP-p*BOT and hi*BOT >= q*(TOP+1)-p*BOT, "box")
        near = 0 if lo <= 0 <= hi else min(abs(lo), abs(hi))
        far = max(abs(lo), abs(hi))
        def inside(y):
            return power(b, 7*j)*((b+1)*y)**8 < b**8
        require(not inside(far) or exc[j], "false positive")
        require(inside(near) or not exc[j], "false rejection")
        return inside(near)

    @cache
    def flags(j):
        m = max(1, bisect_right(denoms, s*power(b, (15*j+7)//8)-1))
        a, d = FACT[m]
        c, e = FACT[m+2]
        require(band(j, F(c, e), F(c+1, e)) == exc[j], "refined factorial")
        trial = band(j, F(a, d), F(a+1, d))
        left, right = cfbox(j)
        require(band(j, left, right) == exc[j], "CF decision")
        k, u, v = lattice(j)
        def scaled(x):
            return power(-1, k)*dot((u*u, u*v, v*v), values(k, x.numerator, x.denominator)[1:])*F(1, 4*x.denominator)
        q = s*power(b, j)
        require(all(scaled(x) == q*(q*x-P[j]) for x in (left, right)), "scaled CF")
        return trial
    stats = [0]*6
    extras = []

    def check(u, k):
        l = t(u)
        v = l+k
        z = power(b, v-u)
        w = power(b, k)
        eps = 1 if R[u] > 0 else -1
        c = eps*(P[v]-z*P[u])
        q = s*power(b, u)
        require(P[v]*q-P[u]*q*z == q*eps*c, "determinant")
        # Exact transport, both endpoints of both CF boxes and of the true factorial band.
        for lo, hi in (cfbox(u), cfbox(v), (F(TOP, BOT), F(TOP+1, BOT))):
            for x in (lo, hi):
                require(eps*z*(q*x-P[u]) == c+eps*(z*q*x-P[v]), "signed transport")
        low, high = sorted((eps*R[v], eps*(R[v]+1)))
        yl, yh = base*c+low, base*c+high
        require((b+1)*yl >= w*base and (b+1)*yh < b*w*base, "hit band")
        require(l > u or 2*yh <= w*base, "immediate")
        require((power(b, 7*u)*((b+1)*yh)**8 < (b*z*base)**8) == exc[u], "left")
        require((power(b, 7*v)*((b+1)*max(abs(low), abs(high)))**8 < (b*base)**8)
                == exc[v], "right")
        # Signed anchored factorial integers around the balanced height.
        m = next(i for i, (_, d) in enumerate(FACT) if d*d >= power(b, l))
        for j in range(max(1, m-1), m+2):
            a, d = FACT[j]
            left, right = q*a-P[u]*d, z*q*a-P[v]*d
            require(right == z*left-eps*c*d, "factorial carry")
            require(0 < TOP*d-a*BOT < BOT and (TOP+1)*d-a*BOT <= BOT, "tail")
            require((right-z*q*a) % d == 0 and (right+P[v]*d) % (q*z) == 0, "residue")
        require(digit(l+1) != digit(l+2), "hit change")
        require(all(digit(j) == digit(j+1) for j in range(u+1, l)), "packet")
        return v, c, (flags(u), flags(v))

    for u in range(1, 161):
        for k in range(1, 9):
            v, c, (fa, fb) = check(u, k)
            w = t(v)+k
            for j in (w, t(w)+k):
                diff = P[j]-power(b, j-u)*P[u]
                l, a = 0, u
                while a < j:
                    z = t(a)+k
                    sign = 1 if R[a] > 0 else -1
                    carry = sign*(P[z]-power(b, z-a)*P[a])
                    require(carry >= 0, "orientation")
                    l += sign*carry*power(b, j-z)
                    a = z
                require(l == diff, "overlap")
            for j in range(u, t(u)):
                require(t(j) == t(u) and P[j] == power(b, j-u)*P[u], "common start")
            if fa and fb and not (exc[u] and exc[v]):
                extras.append((u, k))
            for i, flag in enumerate((1, exc[u], exc[v], exc[u] and exc[v],
                                      fa and fb, R[u] < 0)):
                stats[i] += int(flag)
    require(stats[0] == 1280 and stats[3] == 3-b, "grid")
    require(extras == ([(1, 1), (1, 4)] if b == 2 else [(1, 1)]), "coarse extras")
    seed, k = horizon(b, 24)
    u = seed
    edges = []
    while t(u)+k <= 1024:
        v, c, _ = check(u, k)
        require(not exc[u] and not exc[v], "literal edge")
        changes = [j for j in range(u+1, v+1) if digit(j) != digit(j+1)]
        require(t(u)+1 in changes and len(changes) <= k+1, "restart loss")
        edges.append((u, t(u), v, c, len(changes)))
        u = v
    def size(j):
        return min(abs(R[j]), abs(R[j]+1))*1000000//base
    near = min(edges, key=lambda a: max(size(a[0]), size(a[2])))
    u, l, v, c, count = near
    require(abs(P[v]-power(b, v-u)*P[u]) == c, "positive oriented carry")
    def below(j):
        return (abs(R[j])+1)*1000000//base
    require(size(u) == below(u) and size(v) == below(v), "decimal floor")
    require((seed, k) == (277, {2: 9, 3: 5}[b]), "width")
    return (f"b={b} flags={stats} extras={extras} "
            f"prefix seed={seed} K={k} edges={len(edges)} changes={sum(a[4] for a in edges)} "
            f"near={near} micro={(size(u), size(v))} Pade={(lattice(u)[0], lattice(v)[0])}")


def boundary():
    """All starts with t(u) in the first effective balance cell, starting in that cell."""
    k = 4096
    z = 4*k
    qm, q, pm, p = 1, 1, 1, 3
    for i in range(1, k):
        qm, q = q, (4*i+2)*q+qm
        pm, p = p, (4*i+2)*p+pm
    q1, p1 = (z+2)*q+qm, (z+2)*p+pm
    q2, p2 = (z+6)*q1+q, (z+6)*p1+p
    q3, p3 = (z+10)*q2+q1, (z+10)*p2+p1
    require(p*qm-q*pm == -2, "large determinant")
    a, d = FACT[-1]
    i = len(FACT)-1
    goal = (q3*q3) << 128
    while d <= goal:
        i += 1
        a, d = i*a+1, i*d
    require(p2*d < q2*a and q3*(a+1) < p3*d, "large enclosure")
    out = []
    for b in (2, 3):
        s = b-1

        def ceiling(value):
            lo, hi = 0, value.bit_length()
            while hi-lo > 1:
                mid = (lo+hi)//2
                if power(b, mid) >= value:
                    hi = mid
                else:
                    lo = mid
            return hi

        lo, hi = ceiling(q*q), ceiling(q1*q1)
        restart = horizon(b, 24)[1]
        hit, ps = [], {}
        unit = power(b, 24)
        for j in range(lo, hi+restart):
            den = s*power(b, j)
            h = den*a*unit//d
            require(den*(a+1)*unit//d == h, "large ambiguity")
            ps[j] = (h+unit//2)//unit
            r = h-ps[j]*unit
            low, high = sorted((abs(r), abs(r+1)))
            require(low > 0 and 2*high <= unit, "large sign")
            if (b+1)*low >= unit:
                hit.append(j)
            else:
                require((b+1)*high <= unit, "large hit")
        tests = []
        for u in range(lo, hi):
            t = next((j for j in hit if j >= u), hi)
            if t >= hi:
                break
            v = t+restart
            den = s*power(b, u)
            a1, h1 = pm*den-qm*ps[u], q*ps[u]-p*den
            require(a1*q+h1*qm == 2*den and a1*p+h1*pm == 2*ps[u], "large inverse")
            c = ps[v]-power(b, v-u)*ps[u]
            scale = power(b, 2*u-t-restart)
            row = (-2*s*scale*c, a1*a1, a1*h1, h1*h1)
            height = max(map(abs, row))
            require(z**5 < 8*height <= 512*(z+2)**2 * power(b, 2*u-t), "large height")
            tests.append((height, u, t, v, c, a1, h1, row))
        delayed = [entry for entry in tests if entry[2] > entry[1]]
        height, u, t, v, c, _, _, row = min(delayed)
        for end in (a, a+1):
            x, y = q*end-p*d, pm*d-qm*end
            f = (2*d, q*x, qm*x-q*y, -qm*y)
            require(dot(row, f) == 4*s*power(b, 2*u-v)*(s*power(b, v)*end-ps[v]*d),
                    "large signed form")
        out.append(f"cell b={b} [{lo},{hi}) trials={len(tests)} delayed={len(delayed)} min={(u,t,v,c)} "
                   f"height_bits={height.bit_length()} cap_bits={(z**5//8).bit_length()}")
    return out


def controls(b):
    """Compressed interior packets, no Euler numerator assigned to these orbits."""
    seed, k = horizon(b, 8192)
    r, h = F(33, 32), 0
    c = F(6, 5) if b == 2 else F(3, 4)
    spikes = []
    for j in range(320, 1601):
        while r <= j:
            h += 1
            r *= F(33, 32)
        m = j-h
        v = c*r*F(32, 33)*power(2, m)
        n = v.numerator//v.denominator
        spikes.append((j, m, n, n+isqrt(n)))
    counts = [0, 0]
    for (j, m, n, a), (_, mm, nn, aa) in zip(spikes, spikes[1:]):
        double = mm == m+1
        require(double or mm == m, "reset")
        counts[int(double)] += 1
        u, t = a+k-1, aa-1
        require(a > seed and aa < power(2, 8192) and t-u > k, "interior")
        require((8*t > 15*u) if double else (8*(t+1) <= 15*u), "status")
        for length in (1, 2*isqrt(j+1)+1):
            require(k > length+4, "restart")
            # From just before the packet, its next digit is 1.
            block = (power(b, length+1)-1)//(b*b-1)
            exact = (b-1)*block*power(b, k-length)
            require((b+1)*exact >= power(b, k)
                    and (b+1)*(exact+1) < power(b, k+1), "first hit")
            require(((b-1)*block) % b != 0, "primitive")
            require(2*a-t > isqrt(a)//3, "wide deficit")
        if double:
            require(nn in (2*n, 2*n+1), "base spike")
            # Earlier B=0 shift. Bound Q_l by (4l+3)^l before using z>=4l.
            old_t = nn+mm//2-1
            old_d = 2*(n+m//2)-old_t
            l = power(2, m//2)
            require(l >= 4096 and 2*(4*l+3).bit_length()*l <= old_t, "index")
            require(1024*power(b, max(old_d, 1)) <= (4*l)**3, "effective exclusion")
    return f"control b={b} K={k} resets,doubles={counts}"


def main():
    lines = [self_test(), ranks(), chain(2), chain(3), *boundary(), controls(2), controls(3)]
    sys.stdout.buffer.write(("\n".join(lines)+"\n").encode("ascii"))


if __name__ == "__main__":
    main()
