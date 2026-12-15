"""Finite Pell checks. All predicates remain active with python -O."""
from collections import Counter
from math import gcd, isqrt


def require(test, *where):
    if not test:
        raise ArithmeticError(where)


def gap(z, m):
    return min(z % m, (-z) % m)


def read(p, q, t, eps):
    P = p * q
    A = p*p + 2*q*q
    a = t*p % q
    r = (2*p*a - eps*t) % P
    F, R = divmod(t*A, P)
    f = isqrt(8*t*t)
    d = isqrt(72*t*t) - 3*f
    require(R == r and (r-eps*t) % q == (r+eps*t) % p == 0, "CRT")
    if P > 1:
        require((3*r) % P and F == f and 3*r//P == d, "floor")
    else:
        require((F, f, r, d) == (3, 2, 0, 2), "initial")
    u, v = gap(a, q), gap(2*a, q)
    scale = 9*P <= 20*t <= 11*P
    rect = scale and 25*u <= q
    wide = 12*u*p + 3*abs(2*t-P) < P
    fold = 6*v*p + 3*abs(2*t-P) < P
    mid = P < 3*r < 2*P
    require(mid == (d == 1) and rect <= wide <= fold <= mid, "nest")
    return a, r, f, d, (scale, rect, wide, fold, mid)


def signed_arc(a, q, eps):
    z = (2*a if eps == 1 else q-2*a) % (2*q)
    if 0 < 3*z < q:
        return 1
    if 3*q < 3*z < 4*q:
        return 0
    return None


def check_grid(p, q, t, eps):
    P = p*q
    pp, qq = p//gcd(p, t), q//gcd(q, t)
    hits = 0
    for b in range(-12, 13):
        for c in range(-12, 13):
            r = (t*(b*p*p+c)) % P
            exact = c % pp == (eps*b+c) % qq == 0
            require((r == 0) == exact, "resonance")
            hits += int(exact)
    return hits


def fake(p, q, t, eps, ell):
    # Quantize u=log_3(3t/P) from below to a multiple of 1/12.
    P = p*q
    limit, base = (3*t)**12, P**12
    k = 0
    while base*3 <= limit:
        base *= 3
        k += 1
    target = (eps*(k+2)) % 12 + 12*((ell//2) % 2)
    # A finite version of the local control. Preserve the seed mod 30.
    h = gcd(q, t)
    step = 30*h
    s = t*p % step
    m = (target*q-24*s+12*step)//(24*step)
    for i in range(200):
        z = s + (m + (i+1)//2 * (-1)**i)*step
        if not 0 <= z < q:
            continue
        r = (2*p*z-eps*t) % P
        if gcd(r, P) != gcd(t, P) or gcd(z, q) != h:
            continue
        if 24*abs(24*z-target*q) >= 24*q:
            continue
        require((z-t*p) % 30 == 0 and (r+eps*t) % p == 0, "local")
        require(not P < 3*r < 2*P, "fake avoidance")
        return int((r-eps*t) % q != 0)
    raise ArithmeticError(("fake", ell))


T = 10**18


def scaled_pi():
    def atan_recip(n):
        return sum((-1)**i*(T//((2*i+1)*n**(2*i+1))) for i in range(30))
    return 16*atan_recip(5)-4*atan_recip(239)


PI = scaled_pi()


def cosine(z, m):
    # Distance to the real scaled cosine is less than 10000.
    x = 2*PI*gap(z, m)//m
    term = T
    result = T
    for i in range(1, 25):
        term = term*x*x//(T*T*(2*i-1)*(2*i))
        result += (-1)**i*term
    return result


def polynomial(z, m, coeffs):
    # Approximation to 8*T*W(z/m).
    return coeffs[0]*T + sum(2*coeffs[k]*cosine(k*z, m) for k in range(1, 7))


def collisions(p, q, a, t, r, j):
    P = p*q
    points = []
    for row in (p*a, t, r):
        for _ in range(2*j+1):
            require(0 < row < P, "nonterminal")
            points.extend((row, P-row))
            row = 3*row % P
    # Include even a comparison with one's own complement.
    points.sort()
    require(len(set(points)) == len(points), "exact collision", j)
    h = 0
    for x, y in zip(points, points[1:]):
        while x*3**(h+1)//P == y*3**(h+1)//P:
            h += 1
    return h


def main():
    p, q, t, j = 1, 0, 1, 0
    sums = Counter()
    labels = ("scale", "rect", "wide", "fold", "mid")
    first, prev, forced, prime = None, None, None, 0
    shifts = Counter()
    blocks = []
    weights = (1, 2, 2, 2, 2, 1)
    def autocorr(k):
        return sum(x*y for x, y in zip(weights, weights[abs(k):]))
    coeffs = [4*(autocorr(k-1)+autocorr(k+1))-7*autocorr(k) for k in range(7)]
    require(coeffs[0] == 2, "coefficient")
    err = 20000*sum(map(abs, coeffs))
    worst = (0, 0)
    for ell in range(1, 2001):
        oldp, oldq, oldt, oldj = p, q, t, j
        p, q = p+2*q, p+q
        P, eps = p*q, (-1)**ell
        A = p*p+2*q*q
        require(p*p-2*q*q == eps and A*A-8*P*P == 1, ell)
        require(gcd(A, P) == gcd(p, q) == 1 and p == q+oldq, ell)
        while 3*t <= P:
            t *= 3
            j += 1
        require(t <= P < 3*t and P > 3*oldp*oldq, ell)
        a, r, f, d, flags = read(p, q, t, eps)
        for key, flag in zip(labels, flags):
            sums[key] += int(flag)
        if flags[1] and first is None:
            first = (ell, j, p, q, a)
        if ell > 1:
            k = t//oldt
            require(k in (3, 9) and j-oldj in (1, 2), ell)
            require((a*oldq-k*prev[0]*q-eps*t) % (q*oldq) == 0, "update", ell)
            digits = (f % k % 3,) if k == 3 else (f % k//3, f % 3)
            require(digits[0] == prev[1] and f//k == prev[2], "block", ell)
            prime += digits.count(1)
            if k == 9:
                require(read(p, q, t//3, eps)[3] == digits[1], ell)
            arc = signed_arc(a, q, eps)
            if arc is not None:
                require(f % 2 == arc, "arc", ell)
                sums["force"+str(arc)] += 1
                if forced is not None and forced[0] != arc:
                    require(prime > forced[1], "parity change", ell)
                    sums["switch"] += 1
                forced = (arc, prime)
        if ell <= 96:
            sums["grid_zeros"] += check_grid(p, q, t, eps)
            for offset in range(j+1):
                z = read(p, q, t//3**offset, eps)
                shifts["all"] += 1
                shifts["mid"] += int(z[-1][-1])
        if 32 <= ell <= 192:
            sums["broken_q"] += fake(p, q, t, eps, ell)
        if ell in (2, 4, 8, 16, 32, 64, 128, 256, 512, 1024):
            blocks.append([ell, 0, 0, 0, 0, 0, 0])
        if blocks:
            blocks[-1][1] += int(flags[0] and 12*gap(2*a, q) < q)
            blocks[-1][2] += int(flags[-1])
            blocks[-1][3] += int(flags[1])
            if flags[0]:
                sums["scale_"+str(blocks[-1][0])] += 1
                blocks[-1][4] += polynomial(2*a, q, coeffs)
            phase = 12*a if eps == 1 else 6*q-12*a
            for idx, center in enumerate((1, 7)):
                blocks[-1][5+idx] += polynomial(phase-center*q, 12*q, coeffs)
        if 32 <= ell <= 192:
            worst = max(worst, (collisions(p, q, a, t, r, j), ell))
        prev = (a, d, f)
    mass = sum(x*x for x in weights)
    corr = sum(x*y for x, y in zip(weights, weights[1:]))
    require(8*corr-7*mass == 2 and sum(weights)**2 == 100, "minorant")
    print("ell=1..2000", *(k+"="+str(sums[k]) for k in labels))
    print("first rectangle (ell,j,p,q,a*q)", first)
    print("ell=1..96 all shifts", shifts["all"], "middle", shifts["mid"])
    print("ell=1..96 [-12,12]^2 lattice tests", 96*625, "zeros", sums["grid_zeros"])
    print("ell=2..2000 forced even,odd,changes", sums["force0"], sums["force1"], sums["switch"])
    print("digits 1 through j_2000", prime, "of", j)
    print("ell=32..192 controls", 161, "wrong q sign congruence", sums["broken_q"])
    print("minorant mass,corr,mean*8", mass, corr, 8*corr-7*mass)
    print("maximum matching length incl self-complements, last attaining row", worst)
    print("8W Fourier coefficients k=0..6", coeffs)
    print("L, scale+inner fold, middle, rectangle, floors of sums W(direct,odd,even)")
    print("interval [L,min(2L,2001))")
    for row in blocks:
        for i in (4, 5, 6):
            count = sums["scale_"+str(row[0])] if i == 4 else row[0]
            lo = (row[i]-count*err)//(8*T)
            hi = (row[i]+count*err)//(8*T)
            require(lo == hi,
                    "wide interval", row[0], i, row[i])
            row[i] = row[i]//(8*T)
        print(*row)


if __name__ == "__main__":
    main()
