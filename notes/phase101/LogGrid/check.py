"""Exact checks for the four specified prime grids. Python 3.11+."""
from fractions import Fraction as Q
from math import isqrt, lcm


def require(test):
    if not test:
        raise ValueError("fixture mismatch")


def residue(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


def nearest(a, q):
    # Enclose the unshifted log by its positive Taylor series.
    r, t = a, sum((Q(1, k << k) for k in range(1, a + 1)), Q())
    while True:
        lo = (q << a) * t + Q(1, 2)
        hi = lo + Q(q << a, (r + 1) << r)
        if int(lo) == int(hi):
            return -int(lo) % q
        r += 1
        t += Q(1, r << r)


def check_grid(m):
    primes = [p for p in range(m, 2*m)
              if all(p % t for t in range(2, isqrt(p)+1))]
    pairs = [(p*j, p, j) for p in primes for j in range(m//2, m)]
    f, den = [Q()], [1]
    for n in range(1, 2*m*m + 1):
        f.append(2*f[-1] + Q(1, n))
        den.append(lcm(den[-1], n))
    require(len(set(n for n, _, _ in pairs)) == len(pairs))
    require(all(m*m//2 <= n < 2*m*m for n, _, _ in pairs))
    require(sum((Q(1, n+1) for n, _, _ in pairs), Q()) < 1)
    for n, p, j in pairs:
        require(den[n]*f[n] == sum((den[n]//k) << (n-k) for k in range(1, n+1)))
        require(residue(p*f[n], p) == residue(f[j], p))
    starts, cost = [], Q()
    for a in (m*m//2, m*m):
        q = den[a]
        for p in primes:
            while q % p == 0:
                q //= p
        d = nearest(a, q)
        starts.append(Q(d, q))
        prev = None
        for n in range(a, 2*a):
            x = f[n] + (starts[-1] * (1 << (n-a)))
            require(den[n] % x.denominator == 0)
            if prev is not None:
                require(x == 2*prev + Q(1, n))
            prev = x
            require(abs(x-round(x)) <= Q(1 << (n-a), 2*q) + Q(1, n+1))
        for n, p, j in pairs:
            if a <= n < 2*a:
                x = f[n] + starts[-1] * (1 << (n-a))
                require(residue(p*x, p) == residue(f[j], p))
                cost += abs(x-round(x))
    broken = starts[0] * (1 << (m*m//2)) != starts[1]
    if m == 4:
        require(residue(f[3], 5) == 2 and residue(5*f[16], 5) == 4)
        require(den[3] % f[3].denominator == 0 and f[3].denominator % den[3] != 0)
        require(2*(f[8]+1) + Q(1, 9) != f[9])
        require(len({n for n, _, _ in pairs + pairs[:1]}) != len(pairs)+1)
    require(broken and cost < 2)
    print(m, len(pairs), "nonzero", [bool(x) for x in starts], "broken join", broken,
          "reset sum below 2", cost < 2)


for size in (4, 8, 16, 32):
    check_grid(size)
