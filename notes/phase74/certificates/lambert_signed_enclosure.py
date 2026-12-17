"""Two lower masses give an enclosure. No floating point or sampled digits."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb, factorial

N, M, D, T = 14, 2**14, 144, 19


def check(ok, description):
    if not ok:
        raise ValueError(description)


def coefficients():
    limit = 2048
    squarefree = [True] * (limit + 1)
    for j in range(2, 46):
        for d in range(j*j, limit+1, j*j):
            squarefree[d] = False
    plus, minus, wrong = [[0] * (limit+1) for _ in range(3)]
    for d in range(1, limit+1):
        if squarefree[d]:
            for n in range(d, limit+1, d):
                if d % 2:
                    plus[n] += 1 if (n//d) % 2 else -1
                minus[n] += 1 if d % 2 else -2
                wrong[n] += 1 if d % 2 else -1
    check(plus == minus, "Lambert representations")
    for n in range(1, limit+1):
        m = n
        while m % 2 == 0:
            m //= 2
        z = 1 if n % 2 else -1
        p = 3
        while p <= m:
            if m % p == 0:
                z *= 2
                while m % p == 0:
                    m //= p
            p += 2
        check(plus[n] == z, "local factors")
    check(next(j for j in range(1, limit+1) if plus[j] != wrong[j]) == 2,
          "wrong even weight was accepted")
    check(plus[9] == 2 and not squarefree[9], "wrong squarefree variable")
    print("coefficients 1..2048 agree; -1 for -2 rejected at 2; exponent filter rejected at 9")


def exp_lower(k):
    check(T % 2 == 1 and k >= 1, "Taylor direction")
    return sum(F((-1)**j, factorial(j) * k**j) for j in range(T+1))


def marks(k):
    # weight of a given signed increment, divided by scale, omits exp(-1/k)
    scale = factorial(N) * (2*k)**N
    w = defaultdict(int)
    for n in range(N+1):
        unit, rem = divmod(scale, factorial(n) * (2*k)**n)
        check(rem == 0, "scale")
        for j in range(n+1):
            w[2*j - n] += unit * comb(n, j)
    check(all(w[s] == w[-s] for s in w), "sign symmetry")
    check(sum(w.values()) == sum(scale // (factorial(n)*k**n) for n in range(N+1)),
          "total mass")
    check(0 < exp_lower(k) * sum(w.values()) < scale, "lost mass")
    return scale, w


def move(lo, hi, s):
    return ((lo+s)//2, (hi+s)//2)


def pair(a, b, c):
    return (2*a+b+c) % 4


def controls():
    check(move(0, 0, -1) == (-1, -1) and int(F(-1, 2)) == 0,
          "truncation toward zero")
    # True suffix -1/4 has floor -1 and leading pair 11 at two zero columns.
    check(pair(0, 0, F(-1, 4)//1) == 3 != pair(0, 0, 0), "zero terminal carry")
    # Check the floor recurrence on signed dyadic tails with fractional parts.
    for a in range(-40, 41):
        x = F(a, 8)
        for s in range(-5, 6):
            check(move(x//1, x//1, s)[0] == (x+s)//2, "floor recurrence")
    check(pair(1, 0, 0) == 2 and pair(0, 1, 0) == 1, "column order")
    print("signed floors checked; truncation, zero tail and reversed column controls distinguished")


def bounds(count, mass, factor):
    return count*factor, 1 - (mass-count)*factor


def fmt(interval):
    lo, hi = interval
    n = 10**9

    def dec(x):
        return f"{x//n}.{x%n:09d}"

    return "[" + dec((n*lo)//1) + ", " + dec(-((-n*hi)//1)) + "]"


def row(k):
    scale, w = marks(k)
    states = {(-M, M-1): 1}
    for _ in range(D):
        nxt = defaultdict(int)
        for (lo, hi), weight in states.items():
            for s, v in w.items():
                nxt[move(lo, hi, s)] += weight*v
        states = nxt
    check(sum(states.values()) == sum(w.values())**D, "path conservation")
    resolved = {a: v for (a, b), v in states.items() if a == b}
    mass = sum(resolved.values())
    survival = 1 - F(1, 3*k*M*M)
    rate = exp_lower(k) / scale
    loss = 1 - mass * survival * rate**D
    # Direct two-column enclosure, without the parity simplification.
    totals = [0]*4
    for c, weight in resolved.items():
        for a, x in w.items():
            for b, y in w.items():
                totals[pair(a, b, c)] += weight*x*y
    check(sum(totals) == mass * sum(w.values())**2, "pair conservation")
    check(totals == totals[::-1], "pair reflection")
    direct = bounds(totals[0], sum(totals), survival * rate**(D+2))
    # Independent algebraic route from the same resolved tail, exact column parity.
    pos = sum(v for c, v in resolved.items() if c % 4 in (0, 3))
    r, s = bounds(pos, mass, survival * rate**D)
    check(r > F(1, 2), "positive cosine bias")
    e = exp_lower(k)
    upper = e + F(1, factorial(T+1)*k**(T+1))
    parity = ((1 + e**3 * (2*r-1))/4, (1 + upper**3 * (2*s-1))/4)
    l, h = direct
    check(max(parity[0], l) <= min(parity[1], h), "parity/direct disjoint")
    check(F(1, 4) < l <= h < F(1, 2), "pair bias")
    check(h-l < F(1, 10**7), "direct enclosure too wide")
    check(h < (1 + e**3)/4, "discarding all late carries should fail")
    print("k", k, "direct", fmt(direct), "parity", fmt(parity),
          "unresolved or omitted before pair <=", fmt((0, loss)).split(", ")[1][:-1])


if __name__ == "__main__":
    print("arrivals <=", N, "carry M", M, "depth", D, "Taylor degree", T)
    coefficients()
    controls()
    for k in range(1, 5):
        row(k)
    print("PASS")
