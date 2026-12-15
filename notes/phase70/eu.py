"""Rigorous upper bound for E U, U = prod_p u(V_p), u(v) = odd part of f(v) = C(v+3,3),
V_p independent with Pr(V_p = v) = (1-1/p) p^-v.  Standard library only, exact integers/rationals.

Proof outline (all steps exact, upward rounding only):
  * u(V_p) >= 1, so the partial products increase to U; monotone convergence and independence
    give E U = prod_p E u(V_p).
  * p <= P0: E u(V_p) = (1-x) sum_v u(v) x^v, x = 1/p.  Sum v < V exactly; for v >= V use
    u(v) <= f(v) and f(v+1)/f(v) = (v+4)/(v+1) <= (V+4)/(V+1), so the tail is at most
    f(V) x^V / (1 - x (V+4)/(V+1)) whenever that ratio is < 1.
  * p > P0: u(0) = u(1) = 1, so E u(V_p) = 1 + (1-x) sum_{v>=2} (u(v)-1) x^v <= 1 + g x^2 with
    g = sum_{v>=2} f(v) x0^(v-2), x0 = 1/P0 (monotone in x).  sum_{p>P0} p^-2 < sum_{n>P0} n^-2 < 1/P0,
    and prod (1 + g/p^2) <= exp(g/P0) <= 1/(1 - g/P0).
"""
import sys
from math import comb
from fractions import Fraction as F

R = 1 << 256


def ensure(ok, msg):
    if not ok:
        raise ValueError(msg)


def u(v):
    x = comb(v + 3, 3)
    return x >> ((x & -x).bit_length() - 1)


def primes(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b'\0\0'
    for p in range(2, int(n ** .5) + 1):
        if s[p]:
            s[p * p::p] = bytes(len(range(p * p, n + 1, p)))
    return [p for p in range(n + 1) if s[p]]


def tail(V, x):
    ratio = x * F(V + 4, V + 1)
    ensure(ratio < 1, 'ratio')
    return comb(V + 3, 3) * x ** V / (1 - ratio)


def factor(p):
    x = F(1, p)
    V = 3
    while p ** V < 1 << 300:
        V += 1
    s = sum(u(v) * x ** v for v in range(V)) + tail(V, x)
    return (1 - x) * s


def eu_upper(P0=20000):
    ensure(all(u(v) <= comb(v + 3, 3) and u(v) % 2 == 1 for v in range(400)), 'u<=f, odd')
    ensure(u(0) == 1 and u(1) == 1, 'u(0)=u(1)=1')
    acc = R
    for p in primes(P0):
        q = factor(p)
        acc = -(-acc * q.numerator // (q.denominator))   # ceil(acc * q)
    x0 = F(1, P0)
    V = 40
    g = sum(comb(v + 3, 3) * x0 ** (v - 2) for v in range(2, V)) + tail(V, x0) / x0 ** 2
    y = g / P0
    ensure(y < 1, 'y')
    big = 1 / (1 - y)
    acc = -(-acc * big.numerator // big.denominator)
    return F(acc, R), g


if __name__ == '__main__':
    P0 = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    EU, g = eu_upper(P0)
    ensure(EU < 12, 'EU<12')
    print('P0', P0, 'g', float(g))
    print('E U <=', EU.numerator * 10 ** 12 // EU.denominator + 1, 'x 1e-12')
    # factor at p=2 alone, for reference
    print('E u(V_2) <=', float(factor(2)))
