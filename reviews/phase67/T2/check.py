"""Exact finite cross-checks for T2. Python 3.11+, no third-party libraries."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil, factorial, floor, gcd

def check(ok, *case):
    if not ok:
        raise ArithmeticError(case)

def row(a, b, n):
    v = [a, b]
    for t in range(1, n):
        v.append((4*t+2)*v[t]+v[t-1])
    return v

Q, E = row(1, 1, 130), row(1, 3, 130)

def cut(q):
    t = 2
    while q > 6*t:
        t *= 3
    return t

def interval(k, m):
    a, b, c, h = 1, 0, 0, 1
    for t in range(k-1, k-m-1, -1):
        z = 4*t+2
        a, b, c, h = b, a+b*z, h, c+h*z
    q = Q[k]
    l, r = F(q*b, h), F(q*(a+b), c+h)
    check(a*h-b*c == (-1)**m and r-l == F((-1)**m*q, h*(c+h)))
    check(h*Q[k-m]+c*Q[k-m-1] == q)
    if m == k-1:
        check(r == Q[k-1])
    return min(l, r), max(l, r)

def enumeration(k, m, M):
    l, h = interval(k, m)
    r = Q[k-1]
    return range(r+M*(floor((l-r)/M)+1), r+M*ceil((h-r)/M), M)

def direct(k, m, r):
    x, y = Q[k], r
    for t in range(k-1, k-m-1, -1):
        x, y = y, x-(4*t+2)*y
    return 0 < y < x

def widths():
    n = 0
    for k in range(2, 101):
        for m in range(k):
            l, h = interval(k, m)
            if m == k-1:
                check(not direct(k, m, Q[k-1]))
                continue
            check(l < Q[k-1] < h)
            for M in [1, 6, 36, 6**(k//3)]:
                r = Q[k-1]
                count = ceil((h-r)/M)-floor((l-r)/M)-1
                check((count == 1) == (r-M <= l and r+M >= h))
                if h-l <= M:
                    check(count == 1)
                n += 1
                if k <= 6:
                    ref = [z for z in range(r % M or M, Q[k], M) if direct(k, m, z)]
                    check(ref == list(enumeration(k, m, M)), k, m, M)
        if k >= 4:
            check(len(enumeration(k, k//2, 1)) == 1)
    print("lattice cases", n, "including exact endpoint and strict-tail controls")
    print("first uniqueness depths for k=10,20,40,80 and M=1,6,36",
          [[next(m for m in range(k-1) if enumeration(k,m,M).stop-enumeration(k,m,M).start == M)
            for M in (1,6,36)] for k in (10,20,40,80)])

def e_bounds(n):
    h = factorial(n)
    y = sum(h//factorial(t) for t in range(n+1))
    return F(y, h), F(y*n+1, n*h)

def actual():
    lo, hi = e_bounds(200)
    hits = Counter()
    for k in range(41):
        q, p = Q[k], E[k]
        vals = [factorial(2*k-i)//(factorial(i)*factorial(k-i)) for i in range(k+1)]
        check(sum(vals) == p and sum((-1)**i*v for i,v in enumerate(vals)) == q)
        check(q*E[k+1]-p*Q[k+1] == 2*(-1)**k and gcd(q,6*p) == 1)
        check(all(0 < (-1)**k*(q*v-p) < F(2,Q[k+1]) for v in [lo,hi]))
        if k < 2:
            continue
        t = 2
        while 6*t < Q[k+1]:
            a = t*p % q
            check(a == 2*(-1)**(k+1)*t*pow(Q[k-1],-1,q) % q)
            trit = 3*a//q
            check(trit == floor(3*t*lo)%3 == floor(3*t*hi)%3)
            check(floor(3*t*lo) == floor(3*t*hi))
            check((trit == 1) == (q < 3*a < 2*q))
            hits[trit] += 1
            t *= 3
    print("initialized cuts k=2..40, trit counts", sorted(hits.items()))

def reconstruct(k, m, M, r, p):
    q, d = Q[k], 2*(-1)**(k+1)
    check(r*p % q == d % q)
    z, w = {k:q,k-1:r}, {k:p,k-1:(r*p-d)//q}
    for row0, ref in [(z,Q),(w,E)]:
        for t in range(k-1, k-m-1, -1):
            row0[t-1] = row0[t+1]-(4*t+2)*row0[t]
        for t in range(k, k+5):
            row0[t+1] = (4*t+2)*row0[t]+row0[t-1]
        for t in range(k-m-1,k+5):
            check(0 < row0[t] < row0[t+1] and (row0[t]-ref[t])%M == 0)
    for t in range(k-m-1,k+5):
        check(z[t]*w[t+1]-w[t]*z[t+1] == 2*(-1)**t)
    return sorted([F(w[t],z[t]) for t in [k+4,k+5]])

def joint(k, m, M, D, L, expect=None):
    q, d, T = Q[k], 2*(-1)**(k+1), cut(Q[k])
    seen = {}
    for r in enumeration(k,m,M):
        if gcd(r,q) != 1:
            continue
        a = d*pow(r,-1,q)%q
        p = a+q*((E[k]-a)*pow(q,-1,M)%M)
        if not 5*q < 2*p < 6*q:
            continue
        w, u = 2*p*3**D//q-5*3**D, T*p*3**L//q%3**L
        if (w,u) in seen:
            continue
        if not all(q < 4*(v*p%q) < 3*q for v in (2*3**D,T*3**L)):
            continue
        lo,hi = reconstruct(k,m,M,r,p)
        for v in (2*3**D,T*3**L):
            check(floor(v*lo) == floor(v*hi) == v*p//q)
        seen[w,u] = (r,p)
        if len(seen) == 3**(D+L):
            break
    if expect is not None:
        check(len(seen) == expect < 3**(D+L))
        print("small joint control", (k,m,M,D,L), "middle-half pairs",len(seen),"of",3**(D+L))
        return
    check(len(seen) == 3**(D+L), (k,m,M,D,L), len(seen))
    z = E[k]*2*3**D//q%3**D
    check(z == floor(e_bounds(20)[0]*2*3**D)%3**D)
    print("joint", (k,m,M,D,L), "pairs", len(seen), "true prefix", z,
          "late 0 and 1 followed by zeros", seen[z,0], seen[z,3**(L-1)])
    return seen[z,0]

def same_real(first):
    # Force both finite windows onto one common open interval of reals.
    lo,hi = reconstruct(8,1,6,*first)
    check(hi < e_bounds(50)[0] or e_bounds(50)[1] < lo)
    k = 30
    q = Q[k]
    start = floor((lo+hi)*q/2)
    start += (E[k]-start)%6
    for p in range(start,start+6*2_000_000,6):
        if gcd(p,q) != 1:
            continue
        r = -2*pow(p,-1,q)%q
        if (r-Q[k-1])%6 or not direct(k,1,r):
            continue
        lo2,hi2 = reconstruct(k,1,6,r,p)
        check(lo < lo2 < hi2 < hi)
        print("common interval: anchors 8 and 30, second (r,p)", (r,p))
        return
    raise ArithmeticError("no second finite window in search range")

def nonresonance():
    # Exact power cutoffs sigma=rho=1/5, including short exceptions.
    bad = []
    for k in range(2,16):
        q = Q[k]
        T = cut(q)
        v = 1
        while v**5 <= q:
            rem = (v*T)%q
            if min(rem, q-rem)**5 <= q:
                bad.append((k,v))
                break
            v += 1
    print("short resonances k=2..15 at exponents 1/5", bad)

def controls():
    # Identity (10) cannot use independently chosen translates.
    p = 101
    count = sum(any(x*y%p == 1 for y in [pow(x,-1,p),pow(x,-1,p)+1])
                for x in range(2,p))
    check(count == 99 and F((p-1)**2*2,p*p) < 2)
    # Positive numerator at anchor does not suffice for positive earlier numerator.
    for k in range(2,7):
        q = Q[k]
        for m in range(1,k-1):
            for r in enumeration(k,m,1):
                if gcd(r,q) != 1:
                    continue
                p = 2*(-1)**(k+1)*pow(r,-1,q)%q
                a,b = p,(r*p-2*(-1)**(k+1))//q
                for t in range(k-1,k-m-1,-1):
                    a,b = b,a-(4*t+2)*b
                if b <= 0:
                    print("unrestricted least-lift control (k,m,r,p,earliest)", (k,m,r,p,b))
                    return
    # A simpler control where the anchor predecessor itself is zero.
    check((1*2-2)//Q[3] == 0)
    print("least-lift control k=3 m=0 r=1 p=2 gives zero predecessor without mod 6")

def extra():
    for k in range(2,7):
        q, M, T = Q[k], 6, cut(Q[k])
        x = [r for r in enumeration(k,1 if k>=3 else 0,M) if gcd(r,q)==1]
        d = 2*(-1)**(k+1)
        ys = [d*T*pow(r,-1,q)%q for r in x]
        xu = {pow(M,-1,q)*r%q for r in x}
        ref = [a for a in range(1,q) if gcd(a,q)==1 and d*T*pow(a*M,-1,q)%q in xu]
        check(sorted(ys) == ref)
    # Independent check of dual lattice packing for both good and bad cut choices.
    ntest, rejected = 0,0
    for q in range(5,140,2):
        for T in range(1,15):
            for H,N,J in [(1,1,2),(2,1,3),(1,2,2)]:
                if any((h+n*T)%q == 0 for h in range(-2*J*H,2*J*H+1)
                       for n in range(-2*J*N,2*J*N+1) if h or n):
                    rejected += 1
                    continue
                for a in range(1,q+1):
                    if q%a:
                        continue
                    size = sum((h+n*T)%a == 0 for h,n in product(range(-H,H+1),range(-N,N+1)))
                    check(J*(size-1)+1 <= q//a)
                    ntest += 1
    check(ntest > 0 and rejected > 0)
    print("packing checks",ntest,"resonant boxes rejected",rejected)
    # Nonunit and wrong-sign negative controls.
    check(gcd(3,Q[4]) == 1)
    check(gcd(13,Q[4]) == 13 and (2*(-1)**5) % 13 != 0)
    check((Q[2-1]*E[2]-2*(-1)**2)%Q[2] != 0)
    print("wrong determinant sign, variable translates, endpoint and unit controls passed")

if __name__ == "__main__":
    widths()
    actual()
    joint(7,1,6,1,2,24)
    first = joint(8,1,6,1,2)
    joint(10,2,6,2,2)
    same_real(first)
    nonresonance()
    controls()
    extra()
