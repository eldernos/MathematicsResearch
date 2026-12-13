#!/usr/bin/env python3
"""Phase 64 Addendum A3: finite certificate for the Vojta shifted-norm audit.

Exact integer arithmetic only (no floats, no randomness).  Run as
    python -I -B scripts/phase64_add3_vojta_shifted_norm_opus.py
    python -I -B -O scripts/phase64_add3_vojta_shifted_norm_opus.py
Both runs must exit 0 with empty stderr and identical stdout.

Evidence label: Finite certificate.  Nothing printed here establishes any
limit; the printed exponents are finite measurements only.  Checks use an
explicit `need` function (never `assert`), so -O changes nothing.

What is checked exactly:
  G. Boundary geometry of D_div = {XYZ(dX^2 - Y^2 + cZ^2) = 0} in P^2:
     conic nondegenerate, misses the three vertices, meets each coordinate
     line in two distinct geometric points (nonzero discriminant), primitive
     content, degree 5, log-canonical degree -3 + 5 = 2; c = 0 fails (the
     conic degenerates into two lines through [0:0:1]).
  C. The per-place truncated count of Theorem A for [q:P:1] on the model
     P^2 over Z[1/(2bdc)]: the set of hit primes equals the primes of
     P(D+c) outside 2bdc, hence count <= log rad|P(D+c)|, each prime once.
  R. rad(P), rad|D+c|, rad|P(D+c)|, gcd(P, D+c) = gcd(P, dq^2 + c), and the
     largest s with s^2 | D+c, across b = 2, 3, 10 and d = 2, 3, 5, 6, 8, 12,
     plus golden-ratio shifted norms Y = 2*floor(q*phi) - q, 5q^2 - Y^2 = 4N.
"""

import math
import sys

# ---------------------------------------------------------------- checks

FAILURES = []


def need(cond, msg):
    if not cond:
        FAILURES.append(msg)
        raise SystemExit("CHECK FAILED: " + msg)


# ---------------------------------------------------------------- primality
# Deterministic Miller-Rabin: the first 13 prime bases are correct for every
# n < 3317044064679887385961981 (Sorenson-Webster 2015).  Every number tested
# below is checked against this bound.
MR_BOUND = 3317044064679887385961981
MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)


def is_prime(n):
    need(n < MR_BOUND, "primality input beyond deterministic MR bound")
    if n < 2:
        return False
    for p in MR_BASES:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR_BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def brent(n):
    """Deterministic Pollard-Brent: tries polynomial constants 1, 2, ..."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        x = ys = 2
        m = 128
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = math.gcd(q, n)
                k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1


SMALL_PRIMES = [p for p in range(2, 1000) if all(p % r for r in range(2, int(math.isqrt(p)) + 1))]
FCACHE = {}


def factor(n):
    """Exact factorization of a positive integer as {prime: exponent}."""
    need(n >= 1, "factor of nonpositive integer")
    if n in FCACHE:
        return dict(FCACHE[n])
    orig = n
    out = {}
    for p in SMALL_PRIMES:
        if p * p > n:
            break
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            out[m] = out.get(m, 0) + 1
            continue
        r = math.isqrt(m)
        if r * r == m:
            stack += [r, r]
            continue
        f = brent(m)
        need(1 < f < m, "nontrivial split")
        stack += [f, m // f]
    prod = 1
    for p, e in out.items():
        need(is_prime(p), "factor not prime")
        prod *= p ** e
    need(prod == orig, "factorization does not multiply back")
    FCACHE[orig] = dict(out)
    return out


def primes_of(*vals):
    """Union of prime supports of nonzero integers, factoring each separately."""
    out = set()
    for v in vals:
        need(v != 0, "prime support of zero")
        out |= set(factor(abs(v)))
    return out


def prod_set(ps):
    r = 1
    for p in ps:
        r *= p
    return r


def rad(n):
    n = abs(n)
    need(n >= 1, "radical of zero")
    r = 1
    for p in factor(n):
        r *= p
    return r


def sqpart(n):
    """Largest s with s^2 | n."""
    n = abs(n)
    s = 1
    for p, e in factor(n).items():
        s *= p ** (e // 2)
    return s


def milli_exp(R, q):
    """Largest integer t with q^t <= R^1000 (R >= 1, q >= 2): floor(1000 log R / log q)."""
    need(R >= 1 and q >= 2, "milli_exp domain")
    big = R ** 1000
    lo = 0
    hi = (1000 * R.bit_length()) // (q.bit_length() - 1) + 2 if q.bit_length() > 1 else 2
    while pow(q, hi) <= big:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if pow(q, mid) <= big:
            lo = mid
        else:
            hi = mid
    return lo


def fmt(t):
    sign = "-" if t < 0 else ""
    t = abs(t)
    return "%s%d.%03d" % (sign, t // 1000, t % 1000)


# ---------------------------------------------------------------- geometry


def conic_geometry(d, c):
    """Exact SNC checks for XYZ(dX^2 - Y^2 + cZ^2) over Q-bar, integer data."""
    a = (d, -1, c)  # diagonal coefficients of the conic
    nondeg = a[0] * a[1] * a[2] != 0
    vertices_off = all(x != 0 for x in a)  # value of conic at e_i is a_i
    # restriction to coordinate line {x_i = 0}: a_j u^2 + a_k v^2, binary form
    # with discriminant -4 a_j a_k; distinct roots iff a_j a_k != 0
    lines_ok = all(a[j] * a[k] != 0 for (j, k) in ((1, 2), (0, 2), (0, 1)))
    content = math.gcd(math.gcd(abs(a[0]), abs(a[1])), abs(a[2]))
    return nondeg, vertices_off, lines_ok, content


def check_geometry(dlist, clist):
    print("[G] boundary geometry in P^2_Q (exact)")
    for d in dlist:
        for c in clist:
            nd, vo, lo, ct = conic_geometry(d, c)
            need(nd and vo and lo and ct == 1, "SNC geometry d=%d c=%d" % (d, c))
        # c = 0 must fail: [0:0:1] lies on dX^2 - Y^2, four boundary lines meet there
        nd, vo, lo, ct = conic_geometry(d, 0)
        need((not nd) and (not vo) and (not lo), "c=0 degeneration d=%d" % d)
    deg_D = 1 + 1 + 1 + 2
    deg_K = -3
    need(deg_D == 5 and deg_K + deg_D == 2, "degree bookkeeping")
    print("    d in %s, c in %s: conic smooth, vertices avoided, two distinct" % (dlist, clist))
    print("    points on each coordinate line over Q-bar, content 1 (flat closure = V(F))")
    print("    deg D = 5, deg(K + D) = 2 = 2*deg(A), A = O(1); c = 0 degenerates (rejected)")


# ---------------------------------------------------------------- cuts


def sqrt_cut(d, q):
    P = math.isqrt(d * q * q)
    D = d * q * q - P * P
    need(D > 0 and D <= 2 * P, "0 < D <= 2P (nonsquare d)")
    return P, D


def golden_cut(q):
    s = math.isqrt(5 * q * q)
    p = (q + s) // 2  # = floor(q*phi), as phiPrefix in Phase59AbcRadicals.lean
    need(2 * p <= q + s and q + s + 1 <= 2 * p + 2, "floor(q*phi) brackets")
    Y = 2 * p - q
    N = q * q + p * q - p * p
    need(5 * q * q - Y * Y == 4 * N and N > 0, "5q^2 - Y^2 = 4N > 0")
    # |Y - sqrt5 q| <= 2 exactly: (Y)^2 <= 5q^2 < (Y + 2)^2 with Y >= 0
    need(Y >= 0 and Y * Y <= 5 * q * q < (Y + 2) * (Y + 2), "bounded error for golden Y")
    return Y, N


def hit_primes(q, Y, Zval, conic_val, S0):
    """Primes p not in S0 where [q:Y:1] reduces into V(XYZ*conic)."""
    out = set()
    for v in (q, Y, Zval, conic_val):
        if v == 0:
            return None  # point on D itself (excluded by Theorem A since D in Z)
        for p in factor(abs(v)):
            if p not in S0:
                out.add(p)
    return out


def golden_prefix_geometry(k):
    """Conic X^2 + XY - Y^2 + k Z^2 (4 x Gram determinant = -5k), exact SNC data."""
    det4 = -5 * k
    vertices = (1, -1, k)
    line_discs = (4 * k, -4 * k, 5)  # restrictions to X=0, Y=0, Z=0
    return det4 != 0 and all(v != 0 for v in vertices) and all(x != 0 for x in line_discs)


def run_family(label, b, nmax, cuts, cvals, S0base, gcd_coef=None):
    """cuts(n) -> (q, Y, conic_value_func(c)); reports exponent statistics."""
    rows = []
    for n in range(1, nmax + 1):
        q, Y, D = cuts(n)
        for c in cvals:
            Dc = D + c
            if Dc == 0:
                rows.append((n, c, None))
                continue
            S0 = set(factor(2 * b * abs(S0base) * abs(c)))
            H = hit_primes(q, Y, 1, Dc, S0)
            rPD = prod_set(primes_of(Y, Dc))
            count_int = 1
            for p in H:
                count_int *= p
            # truncated count (per place, once) equals rad of P(D+c) off S0
            off = 1
            for p in primes_of(Y, Dc):
                if p not in S0:
                    off *= p
            need(count_int == off and rPD % count_int == 0, "count = rad off S0")
            g = math.gcd(Y, Dc)
            gc = S0base if gcd_coef is None else gcd_coef
            need(g == math.gcd(Y, gc * q * q + c) or label == "golden",
                 "gcd(P, D+c) = gcd(P, dq^2+c)")
            rP, rD = rad(Y), rad(Dc)
            need(rPD * rad(g) == rP * rD, "rad(PM) rad(gcd) = rad P rad M")
            s = sqpart(Dc)
            need(s * s <= abs(Dc) and abs(Dc) % (s * s) == 0, "square part")
            need(s * rD <= abs(Dc), "s <= |D+c|/rad|D+c|")
            rows.append((n, c, (q, rP, rD, rPD, count_int, g, s)))
    return rows


def summarize(tag, rows, cvals, tail_from):
    for c in cvals:
        sel = [r for r in rows if r[1] == c]
        zeros = [r[0] for r in sel if r[2] is None]
        live = [r for r in sel if r[2] is not None and r[0] >= tail_from]
        mP = min(milli_exp(r[2][1], r[2][0]) for r in live)
        mD = min(milli_exp(r[2][2], r[2][0]) for r in live)
        mPD = min(milli_exp(r[2][3], r[2][0]) for r in live)
        mC = min(milli_exp(r[2][4], r[2][0]) for r in live)
        xS = max(milli_exp(r[2][6], r[2][0]) for r in live)
        shared = sum(1 for r in sel if r[2] is not None and rad(r[2][5]) > 1)
        xg = max(milli_exp(rad(r[2][5]), r[2][0]) for r in live)
        print("    %s c=%+d  n>=%d: min e(radP)=%s min e(rad|D+c|)=%s min e(rad|P(D+c)|)=%s"
              " min e(count)=%s | max e(s)=%s max e(rad gcd)=%s | shared-prime n: %d"
              " | D+c=0 at n=%s"
              % (tag, c, tail_from, fmt(mP), fmt(mD), fmt(mPD), fmt(mC), fmt(xS), fmt(xg),
                 shared, zeros if zeros else "none"))


def main():
    DLIST = (2, 3, 5, 6, 8, 12)
    CLIST = (4, -4, 1, -1, 3)
    BASES = ((2, 60), (3, 38), (10, 18))
    check_geometry(DLIST, CLIST + (20, -20))
    check_geometry((5,), (4, -4, 8, -8))  # golden conics 5X^2 - Y^2 + 4k Z^2

    print("[C,R] sqrt cuts q = b^n, P = floor(sqrt(d) q), D = dq^2 - P^2")
    print("    e(x) = floor(1000 log x / log q)/1000, exact; finite measurement only")
    for b, nmax in BASES:
        for d in DLIST:
            cuts = lambda n, b=b, d=d: (b ** n, sqrt_cut(d, b ** n)[0], sqrt_cut(d, b ** n)[1])
            rows = run_family("sqrt", b, nmax, cuts, CLIST, d)
            summarize("b=%-2d d=%-2d" % (b, d), rows, CLIST, nmax // 2)

    print("[C,R] golden: Y = 2 floor(q phi) - q, 5q^2 - Y^2 = 4N, shift N + k <-> c = 4k")
    for b, nmax in BASES:
        def gcuts(n, b=b):
            q = b ** n
            Y, N = golden_cut(q)
            return q, Y, 4 * N
        rows = run_family("golden", b, nmax, gcuts, (4, -4, 8, -8), 5)
        for r in rows:
            if r[2] is not None:
                q, Y = gcuts(r[0])[:2]
                need(math.gcd(Y, (gcuts(r[0])[2] + r[1])) == math.gcd(Y, 5 * q * q + r[1]),
                     "golden gcd identity")
        summarize("golden b=%-2d" % b, rows, (4, -4, 8, -8), nmax // 2)

    print("[C,R] golden prefix: p = floor(q phi), point [q:p:1], conic X^2+XY-Y^2+kZ^2,")
    print("    N = q^2 + pq - p^2; radP column = rad(p), rad|D+c| column = rad|N+k|")
    for k in (1, -1, 2, -2):
        need(golden_prefix_geometry(k), "golden prefix SNC k=%d" % k)
    need(not golden_prefix_geometry(0), "golden prefix k=0 degenerates")
    for b, nmax in BASES:
        def pcuts(n, b=b):
            q = b ** n
            Y, N = golden_cut(q)
            p = (Y + q) // 2
            need(2 * p == Y + q and N == q * q + p * q - p * p, "prefix recovery")
            return q, p, N
        rows = run_family("golden2", b, nmax, pcuts, (1, -1, 2, -2), 5, gcd_coef=1)
        summarize("phi-prefix b=%-2d" % b, rows, (1, -1, 2, -2), nmax // 2)

    print("[V] summary: %d failures; all integers below MR bound; no floats used" % len(FAILURES))
    need(not FAILURES, "failures")
    print("RESULT: PASS (finite certificate; establishes no limit)")


if __name__ == "__main__":
    main()
    sys.exit(0)
