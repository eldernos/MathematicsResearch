"""Exact synchronized heads. All finite inputs are below."""
from fractions import Fraction as F
from math import gcd, lcm


def check(ok):
    if not ok:
        raise ValueError("control failed")


def term(q, i):
    return F(q-1, i*q**i)


def head(q, n):
    return sum(term(q, i) for i in range(1, n+1, q-1))


def valuation(n, prime):
    power = 0
    while n % prime == 0:
        n //= prime
        power += 1
    return power


def candidate(q, n, end, a):
    h = head(q, n)
    p, d = h.as_integer_ratio()
    # Independent unreduced initialization.
    indices = range(1, n+1, q-1)
    den = q**n * lcm(*indices)
    check(h == F(sum((q-1)*(den//(i*q**i)) for i in indices), den))
    step = q**(n//12)
    check(valuation(d, q) == n + valuation(n, q) and p % q != 0)
    w = head(q, end)-h
    f = term(q, end+q-1)
    lo, hi = w+f, w+f*(F(9,8) if q == 3 else 2)
    s = ((a-hi)*d-p)//step+1
    b = p+s*step
    while gcd(b, d) != 1 and b < (a-lo)*d:
        b += step
    check(lo < a-F(b, d) < hi and gcd(b, d) == 1)
    check(b != p and (b-p) % step == 0)
    return h+w, F(b,d)+w, lo-w, hi-w, b


def hits(x, y, m, k):
    def inside(t):
        return F(1,8) <= t % 1 <= F(7,8)
    return sum(inside(k*2**i*x) and inside(k*2**i*y) for i in range(m))


for m in (81, 243):
    t = (3**m).bit_length()
    j = min(range(1,t+1), key=lambda i: -i-(i & -i).bit_length()+1)
    r = m+2*(m//24)
    u = (3**r).bit_length()
    for a in (F(1), F(1,3)):
        x, X, l, h, b = candidate(2,j,u,a)
        y, Y, v, g, c = candidate(3,m,r,a)
        check(max(x+l,y+v) < min(x+h,y+g))
        check(max(X+l,Y+v) < a < min(X+h,Y+g))
        check(x-y != X-Y)
        check(x-term(2,u)+h < y+v)
        check(x+h < y+term(3,r)+v)
        check(a > x+h or a < x+l)
        for k in (1,3):
            check(k*2**(m-1)*max(h,g) < F(1,8))
            check(hits(X,Y,m,k) == (m if k*a % 1 else 0))
        print(m,t,j,u,r,a,hits(x,y,m,1),hits(x,y,m,3),hits(X,Y,m,1),hits(X,Y,m,3))
        print(b,c)

for x,y,t,carry,digit in [(F(1,2),F(1,2),0,1,0),(0,0,0,0,0),(F(3,4),F(3,4),F(1,2),1,1)]:
    check((x+y)%1 == t and (x+y)//1 == carry and 2*t//1 == digit)
