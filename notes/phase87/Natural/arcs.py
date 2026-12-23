"""Exact B3 controls. No cached primes, decimal approximations or removable checks."""
from fractions import Fraction as F
from math import gcd, isqrt, prod


def check(ok):
    if not ok:
        raise ArithmeticError("B3 control failed")


def primes(limit):
    return [p for p in range(2, limit)
            if all(p % j for j in range(2, isqrt(p) + 1))]


def history(b, k):
    """Independently accumulate V and the initialized residues."""
    ps = primes(b ** (k - 1))
    d = prod(p for p in ps if b % p)
    v, s, x = F(0), 0, F(0)
    power = b
    for p in ps:
        while p >= power:
            power *= b
        a = F(power // b, p)
        v += a / b**s
        x = (power * (x + a)) % 1
        t = power
        while t > 1:
            t //= b
            s += 1
    check(x == v * b**s % 1 and x.denominator == d)
    return x, s, d


def block(b, k):
    B = b**k
    return [F(B // b, p) for p in primes(B) if p >= B // b]


def fold(B, terms, tail=F(0)):
    for a in reversed(terms):
        tail = a + tail / B
    return tail


def increments(B, terms, x):
    out = []
    for a in terms:
        y = B * (x + a) % 1
        out.append((y - x) % 1)
        x = y
    return out


def test_arcs(b, k):
    B = b**k
    terms = block(b, k)
    n = len(terms) - 2
    x, s, d = history(b, k)
    c = F(b - 1, b)
    g = [u - v for u, v in zip(terms, terms[1:])]
    delta = increments(B, terms, x)
    for u, v, gap in zip(delta, delta[1:], g):
        check((B * (u - gap) - v).denominator == 1)
    # A single phase forcing all shifts to zero, including the last pair.
    tail = F(1, b) + c * F(99, 100)
    t = [fold(B, terms[j:], tail) for j in range(len(terms) + 1)]
    z = increments(B, terms, -t[0])
    check(all(u == (a - v) % 1 for u, a, v in zip(z, t, t[1:])))
    check(sum(z[:n]) == t[0] - t[n] and t[n+1] < tail)
    check(z[n+1] > 1 - c)
    # Independent fractional-part kernel, testing both open endpoints,
    # a midpoint and all binary inverse itineraries through three tests.
    r = min(3, n)
    base = fold(B, g[:r])
    count = 0
    for sharp in (False, True):
        lo, hi = (-F(1, B), c) if sharp else (-F(2, B), F(2))
        for w in range(1 << (r - 1)):
            bits = [(w >> j) & 1 for j in range(r - 1)]
            shift = sum(F(bit, B**(j+1)) for j, bit in enumerate(bits))
            for endpoint in (lo, (lo+hi)/2, hi):
                y = (base + shift + endpoint / B**r - B*terms[0]) / (B-1)
                a = increments(B, terms[:r], y)
                check(all(lo < B*(u-v) < hi for u, v in zip(a, g)) ==
                      (lo < endpoint < hi and (not sharp or w == 0)))
                count += 1
    # Count sharp survivors on the whole incoming residue grid, without
    # assuming that every grid numerator comes from an earlier prime list.
    lo = fold(B, g[:n], -F(1, B))
    hi = fold(B, g[:n], c)
    e = gcd(d, B-1)
    left, right = (lo-B*terms[0])*d/e, (hi-B*terms[0])*d/e
    size = e * (-(-right // 1) - (left // 1) - 1)
    passed = all(-F(1, B) < B*(u-v) < c for u, v in zip(delta[:n], g))
    check(passed == (lo < delta[0] < hi))
    if d < 10000:
        check(size == sum(lo < (F((B-1)*j, d)+B*terms[0]) % 1 < hi
                          for j in range(d)))
    print(f"arc b={b} k={k} n={n} S={s} sharp_grid={size} actual={int(passed)}"
          f" travel_floor={sum(delta[:n]) // 1} last_pair_sign={1 if t[n] > t[n+1] else -1}"
          f" arm_probes={count}")


def simplest(lo, hi):
    """Strict open interval. Return a denominator certified by Farey parents."""
    check(0 < lo < hi)
    a, b, c, d = 0, 1, 1, 0
    u, v = lo.as_integer_ratio()
    w, z = hi.as_integer_ratio()
    while True:
        if (a+c)*v <= (b+d)*u:
            j = (b*u-a*v) // (c*v-d*u)
            a, b = a+j*c, b+j*d
        elif (a+c)*z >= (b+d)*w:
            j = (c*z-d*w) // (b*w-a*z)
            c, d = c+j*a, d+j*b
        else:
            check(b*c-a*d == 1 and a*v <= b*u and c*z >= d*w)
            check(lo < F(a+c, b+d) < hi)
            return b+d


def exponent(b, q):
    # Largest h with b^h - 1 < q.
    a, c = 0, q.bit_length()+1
    while a+1 < c:
        m = (a+c)//2
        if b**m <= q:
            a = m
        else:
            c = m
    check(b**a <= q < b**(a+1))
    return a


def periods(b, k, last):
    x, s, d = history(b, k)
    B, M, f = b**k, 1, F(0)
    for i in range(k, last + 1):
        A = block(b, i)
        f += fold(B, A) / M
        M *= B**len(A)
        B *= b
    lo, hi = f + F(1, b*M), f + F(1, M)
    q = simplest(d*lo, d*hi)
    r = simplest(x+lo, x+hi)
    print(f"period b={b} classes={k}-{last} S={s} grid_h={exponent(b,q)}"
          f" initialized_h={exponent(b,r)}")
    if last == k+1:
        # At the overlap the earlier interval is exactly the later one
        # truncated to its first class, modulo an integer translation.
        P = prod(a.denominator for a in block(b, k))
        R = P * (b**k)**len(block(b, k))
        u = block(b, last)
        W = (b**last)**len(u)
        for y in (F(1, b), F(1)):
            check((d*R*(f+y/M) - d*P*(fold(b**last, u)+y/W)) % 1 == 0)


if __name__ == "__main__":
    for a, c in [(F(1, 2), F(2, 3)), (F(1), F(3)), (F(5, 7), F(9, 8))]:
        q = simplest(a, c)
        check(all((a*j // 1)+1 >= c*j for j in range(1, q)))
    for base, length in [(2, 5), (2, 6), (10, 2), (10, 3)]:
        test_arcs(base, length)
    for case in [(2, 5, 6), (2, 9, 10), (10, 2, 2), (10, 2, 3),
                 (10, 3, 3), (10, 3, 4), (10, 4, 4)]:
        periods(*case)
