"""Finite arithmetic for Phase 95 G. All endpoints and tests are exact."""

from fractions import Fraction as Q
from math import gcd, isqrt, lcm
from sys import stdout


def check(ok, message):
    if not ok:
        raise ValueError(message)


def reject(action, message):
    try:
        action()
    except ValueError as exc:
        check(str(exc) == message, "wrong rejection")
    else:
        raise ValueError("accepted " + message)


def curve(a, c, prime, m, expected):
    # y^2 + y = x^3 + a*x^2 + c*x. The origin is None.
    def rhs(x):
        return x**3 + a*x*x + c*x

    def add(p, q):
        if p is None or q is None:
            return q if p is None else p
        (x, y), (u, v) = p, q
        if x == u and y + v == -1:
            return None
        s = (v-y)/(u-x) if u != x else (3*x*x+2*a*x+c)/(2*y+1)
        z = s*s-a-x-u
        w = s*(x-z)-y-1
        check(w*w+w == rhs(z), "group law")
        return z, w

    b2, b4, b6, b8 = 4*a, 2*c, 1, a-c*c
    c4 = b2*b2-24*b4
    c6 = -b2**3+36*b2*b4-216*b6
    disc = -b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6
    check(c4**3-c6*c6 == 1728*disc and abs(disc) == prime, "discriminant")
    check(gcd(c4, prime) == 1, "multiplicative")
    counts = [1+sum((y*y+y-rhs(x)) % p == 0 for x in range(p)
                    for y in range(p)) for p in (2, 3)]
    check(counts == [5, 7-a] and gcd(*counts) == 1, "torsion")
    # T^3 + 2a T^2 + 4c T + 2
    h, k = 2*a, 4*c
    check(h*h*k*k-4*k**3-8*h**3-108+36*h*k == 4*disc, "cubic")
    f = lambda t: t**3+h*t*t+k*t+2
    if a == 0:
        check([f(i) for i in (-3, -2, 0, 1, 2)] == [-13, 2, 2, -1, 2],
              "unit signs")
        check(4*148 < 9*81, "Minkowski real")
    else:
        check([i for i in range(3) if f(i) % 3 == 0] == [2] and f(-1) == 3,
              "norm three")
        check(8**2*172 < 4**2*27**2, "Minkowski mixed")
    g = lambda x: 4*rhs(x)+1
    singular = [i for i in range(prime)
                if g(i) % prime == (12*i*i+8*a*i+4*c) % prime == 0]
    check(len(singular) == 1 and g(singular[0]) % prime**2 != 0, "bad lift")
    pts = [None, (Q(0), Q(0))]
    for i in range(2, 4*m+1):
        pts.append(add(pts[-1], pts[1]))
        x, y = pts[i]
        if i % 2 == 0:
            u = pts[i//2][0]
            check(x*g(u) == u**4-2*c*u*u-2*u-b8, "duplication")
        check(isqrt(x.denominator)**2 == x.denominator, "square denominator")
    check({p[0] for p in pts[1:4]} == {-1, 0, 1}, "small points")
    check(all(2*pts[i*m][1]+1 < 0 for i in (1, 2, 4)), "real lift")
    ds = tuple(isqrt(pts[i*m][0].denominator) for i in (1, 2, 3))
    check(ds == expected, "finite correction")
    return f"{prime}a1 Delta={disc} c4={c4} c6={c6} m={m} d={ds}"


def log_bounds(t):
    # 1/2 <= t <= 9. Reduce to [1,2] and sum the odd series.
    def small(u):
        check(1 <= u <= 2, "log domain")
        scale = 1 << 52
        z = Q(((u-1)*scale)//(u+1), scale)
        v = 2*sum(z**i/i for i in range(1, 40, 2))
        return v, v + Q(4, scale)

    check(Q(1, 2) <= t <= 9, "scale")
    k = 0
    while t < 1:
        t *= 2
        k -= 1
    while t > 2:
        t /= 2
        k += 1
    l, u = small(t)
    x, y = small(Q(2))
    return l+min(k*x, k*y), u+max(k*x, k*y)


def height_37():
    # Outward rounding of the normalized homogeneous doubling map.
    s = 1 << 192
    a = A = 0
    b = B = s
    low = high = Q(0)
    for i in range(1, 25):
        f = (a*a+b*b)**2-2*A*B**3
        F = (A*A+B*B)**2-2*a*b**3
        g = 4*a**3*b-4*A*B**3+b**4
        G = 4*A**3*B-4*a*b**3+B**4
        l, u = max(f, g), max(F, G)
        check(0 <= min(f, g) and l <= u and 2*l >= s**4, "height interval")
        low += log_bounds(Q(l, s**4))[0]/4**i
        high += log_bounds(Q(u, s**4))[1]/4**i
        a, A = f*s//u, min(s, -(-F*s//l))
        b, B = g*s//u, min(s, -(-G*s//l))
        check(0 <= a <= A <= s and 0 <= b <= B <= s, "normalize")
    return low-Q(1, 4**24), high+Q(1, 4**24)


def period_37():
    s, n = 1 << 40, 65536
    lo, hi = 920912935117, 920912935118
    f = lambda a: 4*a**3-4*a*s*s+s**3
    check(f(lo) < 0 < f(hi) and 5*lo > 4*s and hi < s, "root")
    check(3*lo**2 >= 2*s*s and 3*hi**2 <= 3*s*s, "radicand")

    def mid(a):
        t = 2*n
        u, v, w = s*s, 3*a*s, 3*a*a-s*s
        check(0 < v <= 3*u and u <= w <= 2*u, "derivative bounds")
        total = sum(isqrt((s**4*t**4)//(p*t**4+v*i*i*t*t+q*i**4))
                    for i in range(1, t, 2) for p, q in ((u, w), (w, u)))
        return Q(total, s*n)

    error = Q(2*170, 24*n*n)
    return 4*(mid(hi)-error), 4*(mid(lo)+error+Q(2, s))


def product_37():
    h, H = height_37()
    w, W = period_37()
    check(0 < h < H and 0 < w < W, "positive intervals")
    l, u = h*w, H*W
    scale = 10**10
    a, b = l*scale//1, -(-u*scale//1)
    for q in range(1, 8001):
        check(-(-a*q//scale) > b*q//scale, "small denominator")
    return f"37a1 product times {scale} in [{a},{b}] excluded q=1..8000"


def determinant(M):
    if not M:
        return 1
    return sum((-1)**i*x*determinant([row[:i]+row[i+1:] for row in M[1:]])
               for i, x in enumerate(M[0]))


def bordered():
    w = Q(13, 4)
    u, ell = [Q(1, 5), Q(1, 7)], [Q(2, 5), Q(-7, 3)]
    gram = [[Q(3), Q(-1)], [Q(-1), Q(2)]]
    m = [10, 14]
    for r in range(3):
        rows = range(r)
        G = [row[:r] for row in gram[:r]]
        D = [[m[i]*m[j]*G[i][j]+ell[i]*u[j]/w for j in rows] for i in rows]
        M = [[w]+u[:r]]+[[ell[i]]+D[i] for i in rows]
        factor = (1, 10, 140)[r]
        check(determinant(M) == w*factor**2*determinant(G), "border")
        if r:
            check(determinant(M) != w*factor*determinant(G), "index square")
        if r == 2:
            check(D[0][1] != D[1][0], "asymmetry")
    for m0 in m:
        for n in range(-4, 5):
            H = lambda t: Q(3*t*t, 7)
            check(H(2*m0*n)-H(m0*n) == 3*m0*m0*H(n), "height scaling")
            check((H(3*n)-2*H(2*n)+H(n))/2 == H(n), "mixed difference")


def alternatives(reg_nonzero):
    # Formal monomial models (R, Omega*R) = (T^n, T^(n+1)).
    check(reg_nonzero, "zero regulator")
    return {(n == 0, n+1 == 0) for n in (-1, 0, 1)}


def ceil_log(n):
    check(n > 0, "log input")
    return (n-1).bit_length()


def precision(C, tau, j, d, bits):
    return C+1+(tau+1)*(ceil_log(j)+d*bits)


def budget(j, C, tau, charged):
    d = 2**j-1
    v = (4*j)**d
    k = ceil_log(8*d*4*j*v)
    t = 2+ceil_log(v)
    h = 0
    for _ in range(d-1):
        h = 2+2*t
        t = h
    q = k+(d-1)*(h+ceil_log(d))
    s = max(3+h+t, t+C+charged*q, ceil_log(2*(3*j+1)*v))
    check(s >= t+C+tau*q, "missing exponent")
    p = precision(C, tau, j, d, s+1)
    check(p > C+(tau+1)*(ceil_log(j)+d*(s+1)), "boundary precision")
    return s, p


def enclosure(name, p):
    scale = 1 << p
    if name == "sqrt2":
        a = isqrt(2*scale**2)
        check(a*a < 2*scale**2 < (a+1)**2, "square brackets")
        return Q(a, scale), Q(a+1, scale)
    check(name == "log2", "source")
    a = sum(Q(1, k*2**k) for k in range(1, p+1))
    return a, a+Q(1, (p+1)*scale)


def scan(name, C, tau, j, used, hit):
    # Decide every coordinate until the first obstruction, in ascending base order.
    d = 2**j-1
    p = precision(C, tau, j, d, ceil_log(hit))
    lo, hi = enclosure(name, p)
    check(0 < hi-lo <= Q(1, 1 << p), "enclosure")
    tested = coords = 0
    for b in range(2, hit+1):
        if b in used:
            continue
        tested += 1
        power = 1
        for _ in range(d):
            power *= b
            coords += 1
            left, right = power*lo, power*hi
            cell = left*j//1
            check(cell < left*j and right*j < cell+1, "undecided cell")
            if cell % j:
                break
        else:
            check(b == hit, "earlier hit")
            used.add(b)
            return tested, coords, p
    raise ValueError("missing hit")


def orders():
    used = set()
    for j, hits in ((2, (10, 9)), (3, (4764, 1075))):
        for (name, C, tau), hit in zip((("sqrt2", 2, 1), ("log2", 45, 21)), hits):
            s, p = budget(j, C, tau, tau)
            tests, coords, bits = scan(name, C, tau, j, used, hit)
            check(hit.bit_length() <= s+1 and bits <= p, "cost")
            yield (f"j={j} {name} s={s} p={p} hit={hit} "
                   f"tested={tests} coordinates={coords} bits={bits}")
        filler = next(b for b in range(2, 3*j+2) if b not in used)
        check(filler == j, "filler")
        used.add(filler)
    reject(lambda: budget(3, 45, 21, 0), "missing exponent")


def measure():
    L = 1
    for n in range(1, 129):
        L = lcm(L, n)
        check(L <= 4**n, "lcm")
    for q in range(1, 257):
        n = 3*(q.bit_length()+1)
        check(2*q*3**n < 4**n, "small integral")
        check(6*108**n < 2**45*q**21, "uniform separation")
    check(2*32**2 > 45**2, "kernel maximum")


def inference(prefix, length, normal):
    # Append a normal or a sparse irrational tail. Test both enclosing cylinders.
    outcomes = set()
    for bit in (0, 1):
        left = Q(2*prefix+bit, 2**(length+1))
        right = left+Q(1, 2**(length+1))
        if all(0 <= 2**i*left < 2**i*right < Q(1, 2) for i in range(1, 4)):
            outcomes.add(bit == 1)  # 1 followed by Champernowne, 0 by sparse squares
    check(outcomes == {normal}, "normality inference")


def controls():
    check(alternatives(True) == {(0, 0), (0, 1), (1, 0)}, "alternative")
    reject(lambda: alternatives(False), "zero regulator")
    # Any binary tail after seven leading zeroes keeps all three shifts in [0,1/2).
    check(2**3*Q(1, 128) < Q(1, 2), "prefix")
    for claim in (False, True):
        reject(lambda: inference(0, 7, claim), "normality inference")


def main():
    lines = [curve(0, -1, 37, 10, (4, 16264, 7911171596)),
             curve(1, 0, 43, 14, (197, 37029252553, 1076685351255906765843999)),
             product_37()]
    bordered()
    measure()
    controls()
    lines.extend(orders())
    lines.append("borders=0,1,2 controls rejected: zero regulator, missing exponent, both digit claims")
    stdout.buffer.write(("\n".join(lines)+"\n").encode("ascii"))


if __name__ == "__main__":
    main()
