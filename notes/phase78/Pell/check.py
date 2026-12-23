"""Finite checks for the two multiplier choices. No asymptotic inference."""
from math import gcd, isqrt
from pathlib import Path
import sys


def require(test):
    if not test:
        raise ArithmeticError("failed exact check")


def prefix_lengths(p, q, u, t, r, j):
    # Include overlapping starts and complements, but never a pair with itself.
    P = p * q
    starts = []
    for x in (p * u, t, r):
        for _ in range(2 * j + 1):
            require(0 < x < P)
            starts.append(x)
            x = 3 * x % P
    signed = [(v, i) for i, x in enumerate(starts) for v in (x, P - x)]
    signed.sort()
    best = 0
    for (x, i), (y, h) in zip(signed, signed[1:]):
        if i == h:
            continue
        require(x != y)
        while x * 3**(best + 1) // P == y * 3**(best + 1) // P:
            best += 1
    return best


def surrogate(l, p, q, t, j, lift):
    P, e = p * q, (-1)**l
    # Locate U in one of 48 bins, then use the midpoint for the target.
    b = sum((3*t)**48 >= P**48 * 3**h for h in range(1, 48))
    target = (e * (2*b + 1 + 16)) % 96 + 96 * (l//2 % 2)
    for n in range(1, 100001):
        k = 1 + 6*n
        F, u = divmod(k*t*p, q)
        if abs(192*u - target*q) > 4*q or gcd(k*(2*k-1), q) != 1:
            continue
        H, r = divmod(2*p*u - e*t, P)
        if F % 6 != ((4*H) % 6 if lift else 0):
            continue
        if P <= 3*r < 2*P or (r-e*t) % q == 0:
            continue
        require(r == (t*(2*k*p*p-e)) % P and (r+e*t) % p == 0)
        require(gcd(u, q) == gcd(t, q) and gcd(r, P) == gcd(t, P))
        require((k*t*p-t*p) % 6 == (t*(2*k*p*p-e)-t*(p*p+2*q*q)) % 6 == 0)
        if not lift:
            require((u-t*p) % 6 == (2*p*u-e*t-t*(p*p+2*q*q)) % 6 == 0)
        v = (k*(t//3)*p) % q
        require(3*v == u + q*(F % 3))
        r1 = (2*p*v-e*(t//3)) % P
        require(3*r1 == r + P*((H+2*F) % 3))
        if lift:
            require(3*r1 == r)
        return n, P <= 3*r1 < 2*P, prefix_lengths(p, q, u, t, r, j)
    raise ArithmeticError(("no witness", l, lift))


def main():
    bounds = sys.argv[1:] or Path(__file__).with_name("rows.txt").read_text().split()
    lo, hi = map(int, bounds)
    p, q, t, j = 1, 0, 1, 0
    cuts = hits = half = 0
    results = [[], []]
    for l in range(1, hi+1):
        p, q = p+2*q, p+q
        P, A, e = p*q, p*p+2*q*q, (-1)**l
        while 3*t <= P:
            t *= 3
            j += 1
        if l == 1:
            require(t*A % P == 0 and isqrt(72) % 3 == 2)
            continue
        for d in range(j+1):
            s = 3**(j-d)
            u, r = s*p % q, s*A % P
            require((2*p*u-e*s) % P == r and (r-e*s) % q == (r+e*s) % p == 0)
            require(3*r not in (P, 2*P) and 3*r//P == isqrt(72*s*s) % 3)
            require(s*A//P == isqrt(8*s*s))
            cuts += 1
            hits += d == 0 and P < 3*r < 2*P
        if q % 2 == 0:
            v = (t*p + q//2) % q
            require(v != t*p % q and (2*p*v-e*t) % P == t*A % P)
            half += 1
        if l >= lo:
            for mode in (0, 1):
                results[mode].append(surrogate(l, p, q, t, j, mode))
    print(f"true rows 2..{hi}: cuts={cuts} row_hits={hits} half_turns={half}")
    for mode, rows in enumerate(results):
        count = sum(x[1] for x in rows)
        require(count == 0 if mode else count > 0)
        print(f"mode={mode} rows={lo}..{hi} max_n={max(x[0] for x in rows)} "
              f"hits_d0=0 hits_d1={count} max_prefix={max(x[2] for x in rows)}")


if __name__ == "__main__":
    main()
