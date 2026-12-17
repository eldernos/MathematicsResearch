"""Regenerate graph_certificate.json (version 1). Integers only.

Usage: python3 -I -B graph_construct.py [output.json]
Writes the certificate read by graph_check.py. The output must be byte
identical to the shipped graph_certificate.json."""
import sys
import functools
import json
from math import comb, factorial
from pathlib import Path

DEN = 1 << 26


def cubic(z):
    return 4*z**3 - 3*z*DEN**2


def inverse_floor(lo, hi, sign, target):
    # Last z on this branch with sign*T(z/D) <= sign*target/D.
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if sign*cubic(mid) <= sign*target*DEN**2:
            lo = mid
        else:
            hi = mid - 1
    return lo


@functools.cache
def arc(k, s):
    if k == 0:
        return -DEN, DEN
    m = 3**(k-1)
    branch, j = divmod(s, m)
    a, b = arc(k-1, m-1-j if branch == 1 else j)
    left, right, sign = [(DEN//2, DEN, 1), (-DEN//2, DEN//2, -1),
                         (-DEN, -DEN//2, 1)][branch]
    if sign < 0:
        a, b = b, a
    l = inverse_floor(left, right, sign, a)
    r = inverse_floor(left, right, sign, b)
    return l, r + int(cubic(r) != b*DEN**2)


def add(*terms):
    out = [0]*max(len(p) for c,p in terms)
    for c, p in terms:
        for i, v in enumerate(p):
            out[i] += c*v
    return out


def mul(p,q):
    out = [0]*(len(p)+len(q)-1)
    for i, u in enumerate(p):
        for j, v in enumerate(q):
            out[i+j] += u*v
    return out


def cheb(p):
    ts = [[1],p]
    for i in range(2,7):
        ts.append(add((2,mul(p,ts[-1])), (-1,ts[-2])))
    return ts


def height(p):
    return add(*zip([36,11,2,5,4,2],cheb(p)[1:]))


X = [0,1]
T = [0,-3,0,4]
P = add((128,X),(-52,cheb(X)[2]),(-45,[1]),(1,height(T)),(-1,height(X)))


def base(w):
    # First and second length-three words, in ordinary base-three coding.
    f, g = w//27, w//9%27
    m = int(w//243 == 1)
    bad = int(f not in (2,8,24,18,13))
    return add((1,P),(225*m-7*bad,[1]),(18*int(f in (6,20)),X),
               (-18*int(g in (6,20)),T))


def bernstein(p,L,U):
    # Shift to a unit interval, then convert powers by binomial moments.
    n = len(p)-1
    r = [sum(p[k]*comb(k,i)*L**(k-i)*DEN**(n-k)
             for k in range(i,n+1))*(U-L)**i for i in range(n+1)]
    scale = [factorial(i)*factorial(n-i) for i in range(n+1)]
    values = [sum(r[i]*comb(j,i)*scale[i] for i in range(j+1)) for j in range(n+1)]
    return (10*min(values))//(DEN**n*factorial(n))


def divide_exact(p,q):
    rest = p.copy()
    result = [0]*(len(p)-len(q)+1)
    for i in reversed(range(len(result))):
        result[i], remainder = divmod(rest[i+len(q)-1], q[-1])
        if remainder:
            return None
        for j,x in enumerate(q):
            rest[i+j] -= result[i]*x
    return None if any(rest) else result


def cost(w):
    p = base(w)
    prices = []
    for r in (2*w, 2*w+1):
        L,U = arc(6,min(r,1457-r))
        v = bernstein(p,L,U)
        if v < 0:
            for q in ([-1,-2,4],X):
                reduced = divide_exact(p,mul(q,q))
                if reduced is not None and bernstein(reduced,L,U) >= 0:
                    v = 0
                    break
        prices.append(v)
    return min(prices)


def build():
    costs = [cost(w) for w in range(729)]
    h = [0]*243
    for _ in range(243):
        old = h.copy()
        for w, c in enumerate(costs):
            h[w%243] = min(h[w%243], h[w//3]+c)
        if old == h:
            break
    if any(h[w%243]-h[w//3] > c for w,c in enumerate(costs)):
        raise ValueError("infeasible prices")
    return dict(version=1, denominator=DEN, heights10=h,
                arcs=[[arc(k,s) for s in range(3**k)] for k in range(7)])


if __name__ == "__main__":
    data = build()
    Path(sys.argv[1] if len(sys.argv)>1 else "graph_certificate.json").write_text(json.dumps(data,sort_keys=True,separators=(",",":"))+"\n",
                                     encoding="ascii")
    print(json.dumps({"minimum":min(data["heights10"]),"maximum":max(data["heights10"]),
                      "arcs":sum(map(len,data["arcs"]))},sort_keys=True))
