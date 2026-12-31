"""Exact symbolic certificates at horizons five through eight."""
from math import isqrt


def require(ok):
    if not ok:
        raise ValueError("bad witness")


def example(d, n):
    # x=sqrt(2) or (1+sqrt(5))/2. The integral part of 12*x is immaterial.
    c = 12 if d == 2 else 6
    t = 2 if d == 2 else 1
    for q in range(1, 10001):
        r = d * (c*q**4)**2
        a = isqrt(r)+1
        if (32*n*a-1)**2 < (32*n)**2*r < (32*n*a)**2:
            break
    else:
        raise ValueError("fixture exhausted")
    # z=u^k=V_k+1/z for k odd, so V_k is a strict lower bound.
    m = 2*((n+1)//2)
    v = [2, t]
    for k in range(1, 501, 2):
        while len(v) <= k*m:
            v.append(t*v[-1]+v[-2])
        if v[k] > 32*n*3*(4*q)**n:
            break
    else:
        raise ValueError("index exhausted")
    b = q*(v[k]+v[k*m])
    # Check both the steering and all hits by direct integer comparisons.
    require((a-1)**2 < r < a*a)
    require(32*n*(a*a-r) < 2*a and d in (2, 5))
    hits = []
    for i in range(n):
        scale = 16*n
        power = b**i
        root = isqrt(d*(scale*power)**2)
        cell = root if d == 2 else (scale*power+root)//2
        if cell % scale in (0, scale-1):
            hits.append(i)
    require(set(range(1, n)) - {i for i in range(8, n, 4)} <= set(hits))
    require(4*len(hits) >= 3*n+1)
    expected = {(2, 5): (126,43,336), (2, 6): (126,51,397),
                (2, 7): (126,57,587), (2, 8): (126,65,669),
                (5, 5): (196,83,354), (5, 6): (196,97,412),
                (5, 7): (196,111,625), (5, 8): (196,125,702)}
    require((q, k, b.bit_length()) == expected[d, n])
    require(hits == list(range(1, n)))
    require(not ((32*n*a-1)**2 < (32*n)**2*(d*(c*(q-1)**4)**2) < (32*n*a)**2))
    print(d, n, q, a, k, m, b.bit_length(), hits)


for field in (2, 5):
    for horizon in range(5, 9):
        example(field, horizon)
