#!/usr/bin/env python3
"""Phase 27 Track C (C1-C5): exact certificates for
notes/phase27/reciprocal-stoneham-and-algebras.md.

Standard library only.  Every assertion uses int / Fraction arithmetic only:
  [exact]  an exact identity, congruence or inequality between rationals;
  [encl]   an outward-rounded rational enclosure of a real constant.
There is NO floating-point arithmetic anywhere in this file.  All divisions go
through the single helper fq(), which divides two Fractions; decimals printed
in the log are rendered from exact Fractions by dec().  A final AST self-audit
(section AST) checks that the source contains no float literal, no call of
float(), no negative integer exponent, and no division outside fq().

Run:  python -B scripts/phase27_reciprocal_stoneham.py   (exit code 0 on success)
"""
from fractions import Fraction as Fr
from math import gcd, isqrt
from pathlib import Path
import ast
import sys
import time

COUNTS = {}
LABELS = {}


def check(cond, section, msg="", label="exact"):
    """Record one assertion of the given section; abort on failure."""
    COUNTS[section] = COUNTS.get(section, 0) + 1
    LABELS[section] = label
    if not cond:
        raise AssertionError(f"[{section}] failed: {msg}")


def fq(a, b):
    """The only division in this file: exact quotient of two rationals."""
    return Fr(a) / Fr(b)


def dec(x, nd=15):
    """Exact decimal rendering (truncated toward zero) of a rational number."""
    x = Fr(x)
    sign = "-" if x < 0 else ""
    x = abs(x)
    ip = x.numerator // x.denominator
    frac = (x - ip) * (10 ** nd)
    digs = frac.numerator // frac.denominator
    return f"{sign}{ip}.{digs:0{nd}d}"


def vp(n, p):
    """p-adic valuation of a nonzero integer."""
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i:: i] = bytearray(len(sieve[i * i:: i]))
    return [i for i in range(n + 1) if sieve[i]]


SMALL_PRIMES = primes_upto(100000)


def is_prime(n):
    """Deterministic Miller-Rabin for n < 3.3e24 (bases = first 13 primes)."""
    if n < 2:
        return False
    for q in SMALL_PRIMES[:13]:
        if n % q == 0:
            return n == q
    if n < 3317044064679887385961981:
        bases = SMALL_PRIMES[:13]
    else:
        bases = SMALL_PRIMES[:40]   # probabilistic beyond the deterministic range
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in bases:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_rho(n):
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d
        c += 1


def factorize(n, out=None):
    if out is None:
        out = {}
    if n == 1:
        return out
    for q in SMALL_PRIMES[:2000]:
        if q * q > n:
            break
        while n % q == 0:
            out[q] = out.get(q, 0) + 1
            n //= q
    if n == 1:
        return out
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
        return out
    d = pollard_rho(n)
    factorize(d, out)
    factorize(n // d, out)
    return out


def mult_order(a, n):
    """Exact multiplicative order of a modulo n (gcd(a, n) = 1)."""
    fac = factorize(n)
    lam = 1
    for q, e in fac.items():
        m = q ** e
        o = (q - 1) * q ** (e - 1)
        ofac = factorize(q - 1)
        if e > 1:
            ofac[q] = ofac.get(q, 0) + e - 1
        for r in ofac:
            while o % r == 0 and pow(a, o // r, m) == 1:
                o //= r
        lam = lam * o // gcd(lam, o)
    return lam


# --------------------------------------------------------------------------
# Univariate polynomials over Q (coefficient lists, low -> high degree)
# --------------------------------------------------------------------------

def ptrim(P):
    P = [Fr(c) for c in P]
    while P and P[-1] == 0:
        P.pop()
    return P


def pdeg(P):
    return len(ptrim(P)) - 1


def padd(A, B):
    n = max(len(A), len(B))
    return ptrim([(A[i] if i < len(A) else 0) + (B[i] if i < len(B) else 0) for i in range(n)])


def pscale(A, c):
    return ptrim([c * a for a in A])


def pmul(A, B):
    if not A or not B:
        return []
    out = [Fr(0)] * (len(A) + len(B) - 1)
    for i, a in enumerate(A):
        if a:
            for j, b in enumerate(B):
                out[i + j] += a * b
    return ptrim(out)


def ppow(A, k):
    out = [Fr(1)]
    for _ in range(k):
        out = pmul(out, A)
    return out


def pderiv(A):
    return ptrim([i * A[i] for i in range(1, len(A))])


def peval(A, x):
    s = Fr(0)
    for c in reversed(A):
        s = s * x + c
    return s


def pdivmod(A, B):
    A, B = ptrim(A), ptrim(B)
    if not B:
        raise ZeroDivisionError
    Q = [Fr(0)] * max(len(A) - len(B) + 1, 1)
    R = list(A)
    while len(R) >= len(B) and R:
        k = len(R) - len(B)
        c = fq(R[-1], B[-1])
        Q[k] = c
        for i, b in enumerate(B):
            R[i + k] -= c * b
        R = ptrim(R)
    return ptrim(Q), R


def pgcd(A, B):
    A, B = ptrim(A), ptrim(B)
    while B:
        A, B = B, pdivmod(A, B)[1]
    return A


def sturm_count(P, lo, hi):
    """Number of distinct real roots of P in the closed interval [lo, hi]."""
    P = ptrim(P)
    if not P:
        raise ValueError("zero polynomial")
    if len(P) == 1:
        return 0
    g = pgcd(P, pderiv(P))
    P = pdivmod(P, g)[0]
    seq = [P, pderiv(P)]
    while pdeg(seq[-1]) > 0:
        r = pdivmod(seq[-2], seq[-1])[1]
        if not r:
            break
        seq.append(pscale(r, Fr(-1)))

    def var(x):
        vals = [peval(S, x) for S in seq]
        vals = [v for v in vals if v != 0]
        return sum(1 for i in range(len(vals) - 1) if (vals[i] > 0) != (vals[i + 1] > 0))

    n = var(lo) - var(hi)
    if peval(P, lo) == 0:
        n += 1
    return n


def det(M):
    """Exact determinant (Gaussian elimination over Q)."""
    M = [[Fr(x) for x in row] for row in M]
    n = len(M)
    d = Fr(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        if piv is None:
            return Fr(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = fq(M[r][c], M[c][c])
            if f:
                for k in range(c, n):
                    M[r][k] -= f * M[c][k]
    return d


def resultant(A, B, da, db):
    """Sylvester resultant of A, B with FORMAL degrees da, db (padding allowed)."""
    A = [Fr(c) for c in A] + [Fr(0)] * (da + 1 - len(A))
    B = [Fr(c) for c in B] + [Fr(0)] * (db + 1 - len(B))
    n = da + db
    if n == 0:
        return Fr(1)
    M = []
    for i in range(db):
        row = [Fr(0)] * n
        for k in range(da + 1):
            row[i + k] = A[da - k]
        M.append(row)
    for i in range(da):
        row = [Fr(0)] * n
        for k in range(db + 1):
            row[i + k] = B[db - k]
        M.append(row)
    return det(M)


def interpolate(xs, ys):
    """Lagrange interpolation over Q."""
    P = []
    for i, (xi, yi) in enumerate(zip(xs, ys)):
        L = [Fr(1)]
        den = Fr(1)
        for j, xj in enumerate(xs):
            if j != i:
                L = pmul(L, [-Fr(xj), Fr(1)])
                den *= (xi - xj)
        P = padd(P, pscale(L, fq(yi, den)))
    return P


# --------------------------------------------------------------------------
# Generic helpers for radix expansions and rational orbits
# --------------------------------------------------------------------------

def digits_of(x, b, n):
    """First n base-b digits of the fractional part of the rational x."""
    x = Fr(x)
    num = x.numerator % x.denominator
    den = x.denominator
    out = []
    for _ in range(n):
        num *= b
        d = num // den
        num -= d * den
        out.append(d)
    return out


def cert_digits(lo, hi, b, n):
    """Digits certified for every real in [lo, hi] (common prefix of both ends)."""
    a = digits_of(lo, b, n)
    c = digits_of(hi, b, n)
    if lo.numerator // lo.denominator != hi.numerator // hi.denominator:
        return []
    m = 0
    while m < n and a[m] == c[m]:
        m += 1
    return a[: max(m - 1, 0)]


def rational_orbit(x, b):
    """Purely periodic part of the orbit {b^n x} of a rational x (denominator coprime to b)."""
    x = Fr(x) - (Fr(x).numerator // Fr(x).denominator)
    seen = []
    y = x
    while True:
        seen.append(y)
        y = b * y
        y = y - (y.numerator // y.denominator)
        if y == x:
            return seen


def extreme_discrepancy(points):
    """Exact extreme discrepancy of a finite multiset in [0,1) (Niederreiter's formula)."""
    pts = sorted(points)
    n = len(pts)
    diffs = [fq(i + 1, n) - pts[i] for i in range(n)]
    return fq(1, n) + max(diffs) - min(diffs)


# ==========================================================================
# C3.  The reciprocal Stoneham coefficient theorem
# ==========================================================================

def d_list(c, N):
    """[(j, d_j)] for j >= 1 with d_j = (c^j - 1)/(c - 1) <= N."""
    out = []
    j = 1
    while True:
        d = (c ** j - 1) // (c - 1)
        if d > N:
            return out
        out.append((j, d))
        j += 1


def h_seq(c, N):
    """h_n = c^n g_n via the integer lacunary recursion h_n = -sum c^(d_j - j) h_(n - d_j)."""
    ds = d_list(c, N)
    h = [1]
    for n in range(1, N + 1):
        s = 0
        for j, d in ds:
            if d > n:
                break
            s += c ** (d - j) * h[n - d]
        h.append(-s)
    return h


def g_seq(c, N):
    h = h_seq(c, N)
    return [Fr(h[n], c ** n) for n in range(N + 1)]


def section_c3():
    t0 = time.perf_counter_ns()
    NP = 300
    # C3.1: A(cu) in Z[[u]], A(cu) = 1 + u (mod c); c^n g_n integer, = (-1)^n (mod c).
    for c in [2, 3, 5, 7, 11, 13, 4, 6, 9, 10, 12, 15]:
        for j, d in d_list(c, 10 ** 6):
            check(d >= j, "C3.1 d_j >= j", f"c={c} j={j}")
            if j >= 2:
                check(d - j >= 1, "C3.1 d_j - j >= 1 (j >= 2)", f"c={c} j={j}")
        h = h_seq(c, NP)
        for n in range(NP + 1):
            check((h[n] - (-1) ** n) % c == 0, "C3.1 c^n g_n = (-1)^n mod c", f"c={c} n={n}")
            g = Fr(h[n], c ** n)
            check(g.denominator == c ** n, "C3.1 reduced denominator of g_n is exactly c^n", f"c={c} n={n}")
    # A * G = 1 to degree N, checked by an explicit convolution (independent of the recursion order)
    for c in [2, 3, 5, 7, 4, 6, 10]:
        N = 160
        g = g_seq(c, N)
        Acoef = {0: Fr(1)}
        for j, d in d_list(c, N):
            Acoef[d] = Fr(1, c ** j)
        for n in range(N + 1):
            s = sum(a * g[n - k] for k, a in Acoef.items() if k <= n)
            check(s == (1 if n == 0 else 0), "C3.1 convolution A(u)G(u) = 1", f"c={c} n={n}")
    # C3.2: higher congruences.
    for p in [3, 5, 7, 11, 13]:
        h = h_seq(p, NP)
        m1, m2 = p ** (p - 1), p ** (2 * p - 2)
        for n in range(NP + 1):
            check((h[n] - (-1) ** n) % m1 == 0, "C3.2 h_n = (-1)^n mod p^(p-1)", f"p={p} n={n}")
            pred = (-1) ** n * (1 - p ** (p - 1) * max(n - p, 0))
            check((h[n] - pred) % m2 == 0, "C3.2 h_n = (-1)^n (1 - p^(p-1)(n-p)_+) mod p^(2p-2)",
                  f"p={p} n={n}")
        # the congruence is sharp: mod p^p it fails at n = p + 1
        check((h[p + 1] - (-1) ** (p + 1)) % (p ** p) != 0, "C3.2 sharpness at n = p + 1", f"p={p}")
    h2 = h_seq(2, NP)
    for n in range(2, NP + 1):
        check(h2[n] % 4 == 1, "C3.2 p = 2: h_n = 1 mod 4 for n >= 2", f"n={n}")
    # eventual periodicity of h mod p^k (a linear recurrence over Z/p^k); periods found on n <= 900
    periods = {}
    for p, kmax in [(3, 4), (5, 3), (2, 5)]:
        h = h_seq(p, 900)
        for k in range(1, kmax + 1):
            m = p ** k
            r = [x % m for x in h]
            best = None
            for per in range(1, 300):
                if all(r[n] == r[n + per] for n in range(450, 900 - per)):
                    best = per
                    break
            check(best is not None, "C3.2 eventual period of h mod p^k found on [450, 900]", f"p={p} k={k}")
            periods[(p, k)] = best
    # C3.3: l^1 bound sum |g_n| <= (p-1)/(p-2) for p >= 3 (and for composite c >= 3).
    for c in [3, 4, 5, 6, 7, 9, 10, 11, 13]:
        h = h_seq(c, NP)
        bound = Fr(c - 1, c - 2)
        s = Fr(0)
        for n in range(NP + 1):
            s += Fr(abs(h[n]), c ** n)
            check(s <= bound, "C3.3 partial sums sum_{n<=N} |g_n| <= (c-1)/(c-2)", f"c={c} N={n}")
            check(h[n] != 0, "C3.3 g_n != 0, hence |g_n| >= c^(-n)", f"c={c} n={n}")
    # p = 2: Cauchy bound on |u| = 1/2: min |A| >= 1 - sum_j 2^(-(2^j + j - 1)) > 7177/10000.
    s = sum(Fr(1, 2 ** (2 ** j + j - 1)) for j in range(1, 5)) + Fr(2, 2 ** 36)
    m2 = 1 - s
    check(m2 > Fr(7177, 10000), "C3.3 p = 2: min_{|u|=1/2} |A(u)| > 7177/10000", "")
    for n in range(NP + 1):
        check(abs(h2[n]) * 7177 <= 10000 * 4 ** n, "C3.3 p = 2: |h_n| <= 4^n / (7177/10000)", f"n={n}")
    # A(-1) = 0 for p = 2: every d_j = 2^j - 1 is odd and sum_{j>=1} 2^(-j) = 1.
    for J in range(1, 60):
        check(sum(Fr(1, 2 ** j) for j in range(1, J + 1)) == 1 - Fr(1, 2 ** J), "C3.3 p = 2: A(-1) partial sums", "")
        check((2 ** J - 1) % 2 == 1, "C3.3 p = 2: d_j odd", "")
    # C3.4: y = G(b^-(p-1)) = 1/(1 + b alpha(b, p)), prefix tail bounds, denominators, periods.
    cases = [(3, 2), (3, 4), (3, 5), (3, 10), (5, 2), (5, 3), (7, 2), (2, 3), (2, 5), (2, 7)]
    ytab = {}
    for p, b in cases:
        N = 40
        g = g_seq(p, N + 5)
        hh = h_seq(p, N + 5)
        u = Fr(1, b ** (p - 1))
        K = 4
        lo = sum(Fr(1, p ** k * b ** (p ** k)) for k in range(1, K + 1))
        hi = lo + Fr(2, p ** (K + 1) * b ** (p ** (K + 1)))
        ylo, yhi = fq(1, 1 + b * hi), fq(1, 1 + b * lo)
        # truncated identity b F_J(1/b) = A_J(u) = 1 + b alpha_J(b, p)
        for J in range(1, 5):
            lhs = b * sum(Fr(1, p ** j * b ** (p ** j)) for j in range(0, J + 1))
            rhs = 1 + sum(Fr(1, p ** j) * u ** ((p ** j - 1) // (p - 1)) for j in range(1, J + 1))
            check(lhs == rhs, "C3.4 b F(1/b) = A(b^-(p-1)) = 1 + b alpha(b,p) (truncations)", f"p={p} b={b} J={J}")
            check(lhs == 1 + b * sum(Fr(1, p ** j * b ** (p ** j)) for j in range(1, J + 1)),
                  "C3.4 b F(1/b) = A(b^-(p-1)) = 1 + b alpha(b,p) (truncations)", f"p={p} b={b} J={J}")
        S = Fr(0)
        for n in range(N + 1):
            S += g[n] * u ** n
            if p >= 3:
                tail = Fr(1, p - 2) * u ** (n + 1)
            else:
                tail = fq(Fr(10000, 7177) * (2 * u) ** (n + 1), 1 - 2 * u)
            check(ylo - tail <= S <= yhi + tail, "C3.4 |y - S_N| <= tail bound", f"p={p} b={b} N={n}", "encl")
            # exact shifted prefix denominator
            J = S * p ** n * b ** ((p - 1) * n)
            check(J.denominator == 1, "C3.4 p^N b^((p-1)N) S_N is an integer", f"p={p} b={b} N={n}")
            Jn = J.numerator
            check((Jn - (-1) ** n) % p == 0, "C3.4 J_N = (-1)^N mod p", f"p={p} b={b} N={n}")
            check(fq(Jn, p ** n).denominator == p ** n, "C3.4 shifted prefix has denominator exactly p^N",
                  f"p={p} b={b} N={n}")
            check((Jn - hh[n]) % (b ** (p - 1)) == 0, "C3.4 J_N = h_N mod b^(p-1)", f"p={p} b={b} N={n}")
        ytab[(p, b)] = (ylo, yhi)
    # exact orders: LTE law ord_{p^N}(b) = t p^max(0, N - s) (odd p), and the p = 2 law.
    for p in [3, 5, 7, 11]:
        for b in [2, 3, 4, 5, 6, 7, 8, 10, 12, 19, 26]:
            if b % p == 0:
                continue
            t = mult_order(b, p)
            s_ = vp(b ** t - 1, p)
            for N in range(1, 13):
                o = mult_order(b, p ** N)
                check(o == t * p ** max(0, N - s_), "C3.4 LTE order law ord_{p^N}(b) = t p^max(0,N-s)",
                      f"p={p} b={b} N={N}")
    for b in [3, 5, 7, 9, 11, 13, 15, 17, 31, 33]:
        for N in range(2, 22):
            o = mult_order(b, 2 ** N)
            if b % 4 == 1:
                pred = 2 ** max(0, N - vp(b - 1, 2))
            else:
                pred = 2 ** (1 + max(0, N - 1 - vp(b + 1, 2)))
            check(o == pred, "C3.4 p = 2 order law ord_{2^N}(b)", f"b={b} N={N}")
    # dense-insertion barrier table: window (p - 1) + O(1) digits vs period ord_{p^N}(b)
    bar = []
    for p, b in [(3, 2), (5, 2), (3, 10)]:
        for N in [5, 10, 20, 40]:
            o = mult_order(b, p ** N)
            check(o > (p - 1) + 10, "C3.4 period exceeds the O(1) window", f"p={p} b={b} N={N}")
            bar.append((p, b, N, o))
    # [finite] sizes of the coefficients (no assertion): max |g_n| on (100, 300] and bit lengths of h_n
    sizes = []
    for p in [2, 3, 5, 7]:
        h = h_seq(p, NP)
        mx = max(Fr(abs(h[n]), p ** n) for n in range(101, NP + 1))
        sizes.append((p, mx, [(n, abs(h[n]).bit_length(), (p ** n).bit_length()) for n in (100, 200, 300)]))
    return {"periods": periods, "ytab": ytab, "bar": bar, "sizes": sizes, "t": time.perf_counter_ns() - t0}


# ==========================================================================
# C4.  The normalized reciprocal transform C_{p,b}
# ==========================================================================

def c_seq(c, R):
    g = g_seq(c, R)
    cc = [None]
    for r in range(1, R + 1):
        s = Fr(0)
        for n in range(1, r + 1):
            if r % n == 0 and (r // n) % c != 0:
                s += g[n]
        cc.append(-s)
    return g, cc


def section_c4():
    t0 = time.perf_counter_ns()
    # n = m c^j with c not dividing m is a bijection (any c >= 2)
    for c in [2, 3, 5, 7, 4, 6, 10]:
        X = 3000
        seen = []
        for m in range(1, X + 1):
            if m % c == 0:
                continue
            j = 0
            while m * c ** j <= X:
                seen.append(m * c ** j)
                j += 1
        check(sorted(seen) == list(range(1, X + 1)), "C4.1 n = m c^j bijection", f"c={c}")
    # ln 2 = sum_{p not | m} L_m at b = 2 (exact identity of finite truncations)
    for p in [3, 5, 7]:
        X = 400
        lhs = sum(Fr(1, n * 2 ** n) for n in range(1, X + 1))
        rhs = Fr(0)
        for m in range(1, X + 1):
            if m % p:
                j = 0
                while m * p ** j <= X:
                    rhs += Fr(1, m * p ** j * 2 ** (m * p ** j))
                    j += 1
        check(lhs == rhs, "C4.1 ln 2 truncations = grouped L_m truncations", f"p={p}")
    # m b^m L_m = A(z^m), z = b^-(p-1)  (truncations)
    for p, b in [(3, 2), (5, 2), (3, 10), (2, 3)]:
        z = Fr(1, b ** (p - 1))
        for m in range(1, 8):
            if m % p == 0:
                continue
            for J in range(0, 4):
                lhs = m * b ** m * sum(Fr(1, m * p ** j * b ** (m * p ** j)) for j in range(J + 1))
                rhs = sum(Fr(1, p ** j) * z ** (m * ((p ** j - 1) // (p - 1))) for j in range(J + 1))
                check(lhs == rhs, "C4.1 m b^m L_m = A(z^m) (truncations)", f"p={p} b={b} m={m} J={J}")
    # exact p-adic denominators of the Lambert coefficients
    R = 300
    cdata = {}
    for c in [3, 5, 7, 2, 4, 9, 15]:
        g, cc = c_seq(c, R)
        cdata[c] = (g, cc)
        for r in range(1, R + 1):
            x = cc[r] * c ** r
            check(x.denominator == 1, "C4.2 c^r c_r is an integer", f"c={c} r={r}")
            check((x.numerator - (-1) ** (r + 1)) % c == 0, "C4.2 c^r c_r = (-1)^(r+1) mod c", f"c={c} r={r}")
            check(cc[r].denominator == c ** r, "C4.2 reduced denominator of c_r is exactly c^r", f"c={c} r={r}")
            if c >= 3:
                check(abs(cc[r]) <= Fr(1, c - 2), "C4.2 |c_r| <= 1/(c-2)", f"c={c} r={r}")
    # formal Lambert identity: sum_{p not | m} (1 - G(w^m)) = sum_r c_r w^r up to degree 80
    for p in [3, 5, 2]:
        Rr = 80
        g, cc = cdata[p]
        coef = [Fr(0)] * (Rr + 1)
        for m in range(1, Rr + 1):
            if m % p == 0:
                continue
            for n in range(1, Rr // m + 1):
                coef[m * n] -= g[n]
        for r in range(1, Rr + 1):
            check(coef[r] == cc[r], "C4.3 formal Lambert rearrangement", f"p={p} r={r}")
    # enclosures of C_{p,b} by two independent routes
    ctab = {}
    for p, b in [(3, 2), (5, 2), (3, 4), (3, 10), (5, 3), (2, 3), (2, 5)]:
        z = Fr(1, b ** (p - 1))
        g, cc = cdata[p] if p in cdata else c_seq(p, R)
        # route A: Lambert series
        RA = 250
        SA = sum(cc[r] * z ** r for r in range(1, RA + 1))
        if p >= 3:
            tA = Fr(1, p - 2) * fq(z ** (RA + 1), 1 - z)
        else:
            x = 2 * z
            tA = Fr(10000, 7177) * fq((RA + 1) * x ** (RA + 1), (1 - x) ** 2)
        # route B: direct sum over m of (1 - G(z^m))
        M0 = 80
        SB = Fr(0)
        errB = Fr(0)
        for m in range(1, M0 + 1):
            if m % p == 0:
                continue
            w = z ** m
            NB = RA // m + 3
            SB += 1 - sum(g[n] * w ** n for n in range(NB + 1))
            if p >= 3:
                errB += Fr(1, p - 2) * w ** (NB + 1)
            else:
                errB += Fr(10000, 7177) * fq((2 * w) ** (NB + 1), 1 - 2 * w)
        if p >= 3:
            errB += Fr(1, p - 2) * fq(z ** (M0 + 1), 1 - z)
        else:
            errB += Fr(10000, 7177) * fq(2 * z ** (M0 + 1), (1 - 2 * z) * (1 - z))
        check(SA - tA <= SB + errB and SB - errB <= SA + tA, "C4.3 two independent enclosures of C_{p,b} overlap",
              f"p={p} b={b}", "encl")
        lo, hi = max(SA - tA, SB - errB), min(SA + tA, SB + errB)
        check(lo < hi and hi - lo < Fr(1, 10 ** 30), "C4.3 enclosure width < 10^-30", f"p={p} b={b}", "encl")
        check(lo > 0, "C4.3 C_{p,b} > 0", f"p={p} b={b}", "encl")
        ctab[(p, b)] = (lo, hi)
        # shifted Lambert prefixes: integer numerators = (-1)^(R+1) mod p
        S = Fr(0)
        for r in range(1, 61):
            S += cc[r] * z ** r
            Jr = S * p ** r * b ** ((p - 1) * r)
            check(Jr.denominator == 1, "C4.4 p^R b^((p-1)R) S'_R is an integer", f"p={p} b={b} R={r}")
            check((Jr.numerator - (-1) ** (r + 1)) % p == 0, "C4.4 J'_R = (-1)^(R+1) mod p", f"p={p} b={b} R={r}")
    return {"ctab": ctab, "t": time.perf_counter_ns() - t0}


# ==========================================================================
# C1.  Taxonomy of reciprocal operations; coefficient-inversion duality
# ==========================================================================

def section_c1():
    t0 = time.perf_counter_ns()
    # coefficient-inverted ln(b/(b-1)): sum n b^-n = b/(b-1)^2, exact partial-sum formula
    for b in [2, 3, 5, 10]:
        x = Fr(1, b)
        S = Fr(0)
        for N in range(1, 121):
            S += N * x ** N
            closed = fq(x * (1 - (N + 1) * x ** N + N * x ** (N + 1)), (1 - x) ** 2)
            check(S == closed, "C1.1 sum_{n<=N} n b^-n closed form", f"b={b} N={N}")
        check(fq(x, (1 - x) ** 2) == Fr(b, (b - 1) ** 2), "C1.1 limit b/(b-1)^2", f"b={b}")
    # summand reciprocation of ln 2 diverges: sum_{n<=N} n 2^n >= 2^N
    for N in range(1, 200):
        check(sum(n * 2 ** n for n in range(1, N + 1)) >= 2 ** N, "C1.1 sum n 2^n diverges", f"N={N}")
    # exact discrepancies of the rational values of coefficient-inverted series
    rat = [(Fr(2), 2, Fr(1)), (Fr(3, 4), 3, Fr(1, 2)), (Fr(1, 3), 2, Fr(2, 3)), (Fr(5, 16), 5, None),
           (Fr(10, 81), 10, None)]
    dvals = []
    for x, b, expect in rat:
        orb = [Fr(0)] if Fr(x).denominator == 1 else rational_orbit(x, b)
        D = extreme_discrepancy(orb)
        if expect is not None:
            check(D == expect, "C1.1 exact D_infty of rational coefficient-inverted values", f"x={x} b={b}")
        check(0 < D <= 1, "C1.1 0 < D_infty <= 1", f"x={x} b={b}")
        dvals.append((x, b, D))
    # mass / support hypotheses of GF-01 / GF-13 for the inverted families (finite ranges)
    for p in [2, 3, 5, 7]:
        for m in [1, 2, 4]:
            if m % p == 0:
                continue
            for X in [10 ** 3, 10 ** 5, 10 ** 7]:
                supp = [m * p ** j for j in range(0, 80) if m * p ** j <= X]
                A = sum(supp)
                check(A * (p - 1) <= p * X, "C1.2 Stoneham inverted: A(X) <= p X/(p-1)", f"p={p} m={m} X={X}")
                check(len(supp) <= X.bit_length() + 1, "C1.2 Stoneham inverted: S(X) = O(log X)", f"p={p}")
    for P in [[2], [3], [2, 3], [3, 5], [2, 5, 7]]:
        for X in [10 ** 3, 10 ** 5]:
            sm = [1]
            for q in P:
                new = []
                for v in sm:
                    w = v
                    while w <= X:
                        new.append(w)
                        w *= q
                sm = sorted(set(new))
            SX = len(sm)
            A1 = sum(sm)
            check(A1 <= X * SX, "C1.2 M(P) inverted: A(X) <= X S(X)", f"P={P} X={X}")
            check(SX <= (X.bit_length() + 1) ** len(P), "C1.2 M(P) inverted: S(X) <= (log2 X + 1)^|P|", f"P={P}")
    # self-dual 0/1 background: q coprime to p means no p^j lies in qN
    bg = []
    for p, q, b in [(3, 2, 2), (5, 2, 2), (3, 4, 2), (5, 3, 2), (3, 2, 5), (7, 3, 10)]:
        check(gcd(p, q) == 1 and all((p ** j) % q != 0 for j in range(60)), "C1.3 supports disjoint", f"p={p} q={q}")
        r = Fr(1, b ** q - 1)
        D = extreme_discrepancy(rational_orbit(r, b))
        check(0 < D < 1, "C1.3 intermediate exact D_infty of 1/(b^q - 1)", f"b={b} q={q}")
        bg.append((p, q, b, D))
    return {"dvals": dvals, "bg": bg, "t": time.perf_counter_ns() - t0}


# ==========================================================================
# C2.  Rational functions of Stoneham numbers; priority 1/alpha(2,3)
# ==========================================================================

def stoneham_PQ(b, c, K):
    Q = c ** K * b ** (c ** K)
    P = sum(c ** (K - k) * b ** (c ** K - c ** k) for k in range(1, K + 1))
    return P, Q


def section_c2():
    t0 = time.perf_counter_ns()
    # reduced prefixes, recurrence and congruence P_K = 1 mod c b^((c-1)c^(K-1))
    for b in [2, 3, 4, 5, 6, 10]:
        for c in [2, 3, 4, 5, 6, 9]:
            Kmax = 5 if c <= 3 else 4
            prev = None
            for K in range(1, Kmax + 1):
                P, Q = stoneham_PQ(b, c, K)
                check(gcd(P, Q) == 1, "C2.1 Stoneham prefix reduced", f"b={b} c={c} K={K}")
                check(P % b == 1 % b and P % c == 1 % c, "C2.1 P_K = 1 mod b and mod c", f"b={b} c={c} K={K}")
                if prev is not None:
                    check(P == c * b ** (c ** K - c ** (K - 1)) * prev + 1, "C2.1 P_K = c b^(c^K - c^(K-1)) P_(K-1) + 1",
                          f"b={b} c={c} K={K}")
                    check((P - 1) % (c * b ** ((c - 1) * c ** (K - 1))) == 0, "C2.1 P_K = 1 mod c b^((c-1)c^(K-1))",
                          f"b={b} c={c} K={K}")
                    check(gcd(P, prev) == 1, "C2.1 consecutive P_K coprime", f"b={b} c={c} K={K}")
                prev = P
    # tail bracket c^-(K+1) b^-c^(K+1) < tau_K < 2 c^-(K+1) b^-c^(K+1)
    for b in [2, 3, 10]:
        for c in [2, 3, 5]:
            for K in range(1, 4):
                first = Fr(1, c ** (K + 1) * b ** (c ** (K + 1)))
                tau = sum(Fr(1, c ** k * b ** (c ** k)) for k in range(K + 1, K + 4))
                check(first < tau < 2 * first, "C2.1 tail bracket for tau_K", f"b={b} c={c} K={K}")
    # factorizations of the reciprocal-prefix denominators of 1/alpha(2,3)
    known = {2: [193], 3: [11, 47, 173, 1697], 4: [5, 23, 79990111, 891713556810277]}
    orders = {}
    for K, fac in known.items():
        P, Q = stoneham_PQ(2, 3, K)
        prod = 1
        for q in fac:
            check(is_prime(q), "C2.2 listed factor of P_K is prime (deterministic MR)", f"K={K} q={q}")
            prod *= q
        check(prod == P, "C2.2 complete factorization of P_K", f"K={K}")
        check(gcd(P, 6) == 1, "C2.2 P_K coprime to 6", f"K={K}")
        o = mult_order(2, P)
        check(pow(2, o, P) == 1, "C2.2 2^ord = 1 mod P_K", f"K={K}")
        for q in factorize(o):
            check(pow(2, o // q, P) != 1, "C2.2 order is exact", f"K={K} q={q}")
        check(o > 3 ** (K + 1), "C2.2 ord_{P_K}(2) exceeds the window 3^(K+1)", f"K={K}")
        orders[K] = o
    # window certificate ord_{P_K}(2) > 3^(K+1) for K = 2..7 by direct iteration
    for K in range(2, 8):
        P, Q = stoneham_PQ(2, 3, K)
        x = 1
        ok = True
        for d in range(1, 3 ** (K + 1) + 1):
            x = 2 * x % P
            if x == 1:
                ok = False
                break
        check(ok, "C2.2 no 2^d = 1 mod P_K with d <= 3^(K+1)", f"K={K}")
        check(P.bit_length() <= 3 ** K + 2 * K, "C2.2 log2 P_K <= 3^K + 2K", f"K={K}")
        check(P.bit_length() >= 3 ** K - 3, "C2.2 log2 P_K >= 3^K - 3", f"K={K}")
    # recurring primes: K -> (P_K mod l, 3^K mod ord_l(4)) is eventually periodic (exact)
    rec, never = [], []
    PK23 = {KK: stoneham_PQ(2, 3, KK)[0] for KK in range(2, 8)}
    for l in SMALL_PRIMES:
        if l < 5:
            continue
        if l > 1000:
            break
        m = 1
        x = 4 % l
        while x != 1:
            x = x * 4 % l
            m += 1
        state = (1 % l, 3 % m)
        seen = {}
        seq = []
        K = 1
        while state not in seen:
            seen[state] = K
            seq.append(state)
            Pk, t3 = state
            state = ((3 * pow(4, t3, l) * Pk + 1) % l, (3 * t3) % m)
            K += 1
        start = seen[state]
        zeros = [i + 1 for i, st in enumerate(seq) if st[0] == 0 and i + 1 >= start]
        (rec if zeros else never).append(l)
        if not zeros:
            # seq lists the state of every K >= 1 (pre-period plus one full period), so this certifies
            # that l divides NO P_K at all, not merely only finitely many
            check(all(st[0] != 0 for st in seq), "C2.2 never-dividing prime: P_K != 0 mod l for every K >= 1",
                  f"l={l}")
        if l < 200:
            for KK in range(2, 8):
                P = PK23[KK]
                idx = KK - 1
                if idx < len(seq):
                    pred = seq[idx][0]
                else:
                    per = len(seq) - (start - 1)
                    pred = seq[(start - 1) + (idx - (start - 1)) % per][0]
                check(P % l == pred, "C2.2 recurring-prime automaton matches P_K mod l", f"l={l} K={KK}")
    check(len(rec) + len(never) == len([l for l in SMALL_PRIMES if 5 <= l <= 1000]), "C2.2 classification complete", "")
    # 1/alpha(2,3): exact digit certificates and the explicit run bound (Theorem C2.3, base 2)
    K = 8
    lo_a = sum(Fr(1, 3 ** k * 2 ** (3 ** k)) for k in range(1, K + 1))
    hi_a = lo_a + Fr(2, 3 ** (K + 1) * 2 ** (3 ** (K + 1)))
    runstat = {}
    for b, n in [(2, 5000), (3, 3000), (4, 2400), (6, 1800), (9, 1500), (10, 1400)]:
        ds = cert_digits(fq(1, hi_a), fq(1, lo_a), b, n + 20)
        ds = ds[:n]
        check(len(ds) == n, "C2.3 digits of 1/alpha(2,3) certified by enclosure", f"b={b}", "encl")
        i = 0
        worst = Fr(0)
        trans = 0
        while i < n:
            j = i
            while j + 1 < n and ds[j + 1] == ds[i]:
                j += 1
            N, L = i, j - i + 1     # run d_{N+1..N+L}
            if b == 2 and j + 1 < n:
                Mn = max(Fr(9), Fr(3, 2) * (N + 7))
                # exact form: L <= M_N + log_2 M_N  <=>  4^(L - M_N) <= M_N^2, where e2 = 2(L - M_N) is an
                # integer (M_N lies in Z/2); for e2 <= 0 the inequality holds because M_N >= 9
                e2 = 2 * L - 2 * Mn
                check(e2.denominator == 1 and (e2 <= 0 or 2 ** e2.numerator * Mn.denominator ** 2 <= Mn.numerator ** 2),
                      "C2.3 explicit run bound L <= M_N + log2 M_N (base 2, exact)", f"N={N} L={L}")
            if N >= 100 and j + 1 < n:
                worst = max(worst, Fr(L, N))
            i = j + 1
        for t in range(n - 1):
            if ds[t] != ds[t + 1]:
                trans += 1
        runstat[b] = (worst, trans, n)
    # Prefix dichotomy: alpha(2,3) in base 6 has prefix-explained runs after 3^K (6-adic prefixes)
    ds6 = cert_digits(lo_a, hi_a, 6, 1500)
    for K in [4, 5, 6]:
        N = 3 ** K
        L = 0
        while N + L < len(ds6) and ds6[N + L] == 0:
            L += 1
        check(L >= (3 ** K) // 7, "C2.3 alpha(2,3) base 6: zero run of length >= 3^K/7 after 3^K", f"K={K} L={L}")
    # isolated approximants: among convergents of alpha(2,3) with 2^10 <= q <= 2^900,
    # |alpha - p/q| < q^(-12/5) holds exactly at the prefixes K = 2..6.  The enclosure is built from the
    # prefix K7 = 7.  Its lower end lo7 = P_7/Q_7 is rational, so its continued fraction terminates at
    # Q_7 (about 2198 bits); the certified common prefix is asserted to pass 2^900, so the whole window
    # [2^10, 2^900] is covered.  (A K = 6 enclosure stops at 735 bits and silently misses K = 6.)
    K7 = 7
    lo7 = sum(Fr(1, 3 ** k * 2 ** (3 ** k)) for k in range(1, K7 + 1))
    hi7 = lo7 + Fr(2, 3 ** (K7 + 1) * 2 ** (3 ** (K7 + 1)))

    def cf(x, n):
        out = []
        for _ in range(n):
            a = x.numerator // x.denominator
            out.append(a)
            x = x - a
            if x == 0:
                break
            x = fq(1, x)
        return out
    A1, A2 = cf(lo7, 1000), cf(hi7, 1000)
    mm = 0
    while mm < min(len(A1), len(A2)) and A1[mm] == A2[mm]:
        mm += 1
    ds = A1[: mm - 1]
    p0, q0, p1, q1 = 1, 0, ds[0], 1
    convs = [(p1, q1)]
    for a in ds[1:]:
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
        convs.append((p1, q1))
    check(convs[-1][1] > 2 ** 900, "C2.4 certified convergents extend beyond 2^900 (window not truncated)",
          f"last q bits={convs[-1][1].bit_length()}", "encl")
    prefixes = {stoneham_PQ(2, 3, k) for k in range(1, K7 + 1)}
    window = [(p, q) for p, q in convs if 2 ** 10 <= q <= 2 ** 900]
    check(len(window) == 139, "C2.4 exactly 139 certified convergents with 2^10 <= q <= 2^900",
          f"{len(window)}", "encl")
    good = []
    good_pairs = set()
    for p, q in window:
        e_lo = max(abs(lo7 - Fr(p, q)) - (hi7 - lo7), Fr(0))
        e_hi = abs(lo7 - Fr(p, q)) + (hi7 - lo7)
        very = e_hi ** 5 * q ** 12 < 1
        notvery = e_lo ** 5 * q ** 12 >= 1
        check(very or notvery, "C2.4 exponent-12/5 test decided by the enclosure", f"q bits={q.bit_length()}", "encl")
        if very:
            good.append(q.bit_length())
            good_pairs.add((p, q))
            check((p, q) in prefixes, "C2.4 every convergent with exponent > 12/5 is a Stoneham prefix",
                  f"q bits={q.bit_length()}", "encl")
    check(good == [13, 32, 88, 251, 739] and good_pairs == {stoneham_PQ(2, 3, k) for k in range(2, 7)},
          "C2.4 the passing convergents are exactly the prefixes K = 2..6", f"{good}", "encl")
    # degree barrier for R(alpha): mu(R(alpha)) <= max(c/d, 1 + c d/(c - d)) for 1 <= d < c
    for c in [3, 4, 5, 7]:
        check(max(Fr(c), 1 + fq(c, c - 1)) == c, "C2.5 mu(alpha(b,c)) = c (c >= 3)", f"c={c}")
        for dg in range(1, c):
            ub = max(fq(c, dg), 1 + fq(c * dg, c - dg))
            check(ub >= 2, "C2.5 degree-d bound max(c/d, 1 + cd/(c-d)) >= 2", f"c={c} d={dg}")
    check(max(Fr(2), 1 + fq(2, 1)) == 3, "C2.5 c = 2: bound 3", "")
    # Roth-free proof of C2.1(d): a vanishing order m >= 2 of R(X) - R(alpha) at alpha needs R'(alpha) = 0, so
    # deg(alpha) <= 2d - 2 while Liouville gives deg(alpha) >= c; for such (c, d) and 2 <= m <= d, the
    # exponent max(mc/d, 1 + cd/(mc - d)) from Lemma C2.1 stays below max(c/d, 1 + cd/(c - d)).
    for c in range(3, 13):
        for dg in range(1, c):
            ub = max(fq(c, dg), 1 + fq(c * dg, c - dg))
            if 2 * dg - 2 < c:
                continue
            check(fq(c * dg, c - dg) > c - 1, "C2.5 2d - 2 >= c implies c < 1 + cd/(c-d)", f"c={c} d={dg}")
            for m in range(2, dg + 1):
                ub_m = max(fq(m * c, dg), 1 + fq(c * dg, m * c - dg))
                check(m * c > dg and fq(m * c, dg) <= c and ub_m <= ub,
                      "C2.5 vanishing order m >= 2: max(mc/d, 1 + cd/(mc-d)) <= max(c/d, 1 + cd/(c-d))",
                      f"c={c} d={dg} m={m}")
    # transitions constants: (2c-1)/(c-1) = 5/2 for c = 3 versus mu = 3
    check(fq(2 * 3 - 1, 3 - 1) == Fr(5, 2) and Fr(5, 2) < 3, "C2.3 ratio 5/2 < 3", "")
    # Moebius functional-equation chain reproduces the prefixes: Phi_k = M_k(Phi_{k+1})
    for p, b in [(3, 2), (5, 2), (3, 10)]:
        for K in range(1, 5):
            # matrix product M_0 ... M_{K-1}, M_k = [[p b^(p^k), 0], [p, b^(p^k)]]
            Mt = [[1, 0], [0, 1]]
            for k in range(K):
                e = b ** (p ** k)
                Mk = [[p * e, 0], [p, e]]
                Mt = [[Mt[0][0] * Mk[0][0] + Mt[0][1] * Mk[1][0], Mt[0][0] * Mk[0][1] + Mt[0][1] * Mk[1][1]],
                      [Mt[1][0] * Mk[0][0] + Mt[1][1] * Mk[1][0], Mt[1][0] * Mk[0][1] + Mt[1][1] * Mk[1][1]]]
            approx = fq(Mt[0][0], Mt[1][0])          # value at Phi_K = infinity
            FK = sum(Fr(1, p ** j * b ** (p ** j)) for j in range(0, K))
            check(approx == fq(1, FK), "C2.6 Mahler-Moebius chain = reciprocal prefix 1/F_K(1/b)", f"p={p} b={b} K={K}")
    # infinite-polynomial expansion 1/alpha = 24 sum (-24 tau_1)^j: ratio 24 tau_1 < 1/191
    tau1_hi = hi_a - Fr(1, 24)
    tau1_lo = lo_a - Fr(1, 24)
    check(24 * tau1_hi < Fr(1, 191) and 24 * tau1_lo > Fr(1, 193), "C2.6 1/193 < 24 tau_1 < 1/191", "", "encl")
    # dense reciprocal Stoneham expansion: 1/alpha(b,p) = p b^p G(b^(-p(p-1))), i.e. 1/alpha(2,3) = 24 sum h_n/192^n
    for p, b in [(3, 2), (5, 2), (3, 5), (7, 2), (2, 3)]:
        for K in range(2, 6):
            lhs = sum(Fr(1, p ** k * b ** (p ** k)) for k in range(1, K + 1))
            rhs = fq(1 + b ** p * sum(Fr(1, p ** j * b ** (p ** (j + 1))) for j in range(1, K)), p * b ** p)
            check(lhs == rhs, "C2.7 alpha(b,p) = (1 + b^p alpha(b^p,p))/(p b^p) (truncations)", f"p={p} b={b} K={K}")
        if p ** 2 * b > 400:
            continue
        g = g_seq(p, 60)
        hh = h_seq(p, 60)
        w = Fr(1, b ** (p * (p - 1)))
        lo = sum(Fr(1, p ** k * b ** (p ** k)) for k in range(1, 6))
        hi = lo + Fr(2, p ** 6 * b ** (p ** 6))
        S = Fr(0)
        for n in range(61):
            S += g[n] * w ** n
            if p >= 3:
                tail = p * b ** p * Fr(1, p - 2) * w ** (n + 1)
            else:
                tail = p * b ** p * fq(Fr(10000, 7177) * (2 * w) ** (n + 1), 1 - 2 * w)
            val = p * b ** p * S
            check(fq(1, hi) - tail <= val <= fq(1, lo) + tail, "C2.7 1/alpha(b,p) = p b^p sum g_n b^(-p(p-1)n) enclosure",
                  f"p={p} b={b} N={n}", "encl")
            if n >= 1:
                shifted = val * b ** (p * (p - 1) * n)
                check(shifted.denominator == p ** (n - 1), "C2.7 shifted dense prefix of 1/alpha has denominator p^(N-1)",
                      f"p={p} b={b} N={n}")
            if p == 3 and b == 2:
                check(val == 24 * sum(Fr(hh[k], 192 ** k) for k in range(n + 1)), "C2.7 1/alpha(2,3) = 24 sum h_n 192^(-n)",
                      f"N={n}")
    # the hypotheses N >= 1 and p not dividing b in Theorem C3.4(2) are needed: in general the shifted dense
    # prefix b^p J'_N / p^(N-1) has denominator exactly p^max(0, N - 1 - p v_p(b)); for N = 0 it is an integer
    for p, b in [(3, 2), (3, 3), (3, 6), (5, 5)]:
        g = g_seq(p, 8)
        w = Fr(1, b ** (p * (p - 1)))
        S = Fr(0)
        for n in range(9):
            S += g[n] * w ** n
            shifted = p * b ** p * S * b ** (p * (p - 1) * n)
            check(shifted.denominator == p ** max(0, n - 1 - p * vp(b, p)),
                  "C2.7 shifted dense prefix denominator p^max(0, N-1-p v_p(b)) (C3.4(2) needs N >= 1, p not | b)",
                  f"p={p} b={b} N={n}")
    return {"orders": orders, "rec": rec, "never": never, "runstat": runstat, "good": good,
            "nconv": (len(convs), convs[-1][1].bit_length(), len(window)), "t": time.perf_counter_ns() - t0}


# ==========================================================================
# C5.  Transformation algebras; rational/algebraic extension of GF-54
# ==========================================================================

def cf_matrix(word):
    """(p_n, p_{n-1}, q_n, q_{n-1}) of [0; a_1, ..., a_n]; T_a(t) = (p_n + p_{n-1} t)/(q_n + q_{n-1} t)."""
    pm1, qm1 = 1, 0      # p_{-1}, q_{-1}
    p0, q0 = 0, 1        # p_0, q_0
    for a in word:
        pm1, qm1, p0, q0 = p0, q0, a * p0 + pm1, a * q0 + qm1
    return p0, pm1, q0, qm1


def compose_rational(Pn, Qd, word):
    """R o T_a as (numerator, denominator) polynomials in t, R = Pn/Qd."""
    pn, pn1, qn, qn1 = cf_matrix(word)
    D = max(pdeg(Pn), pdeg(Qd))
    num_lin, den_lin = [Fr(pn), Fr(pn1)], [Fr(qn), Fr(qn1)]

    def sub(F):
        out = []
        for i, cf_ in enumerate(F):
            if cf_:
                out = padd(out, pscale(pmul(ppow(num_lin, i), ppow(den_lin, D - i)), cf_))
        return out
    return sub(Pn), sub(Qd)


def gf46_eta(s, rho, kappa):
    """GF-46 (2.5) midpoint parameters (r >= 2 branch) and the exponent with kappa = 1/deg."""
    alpha = fq(1, 2) * (fq(2 * (1 - s), 1 - rho) + s - fq(1, 2))
    beta = fq(1 + 2 * s - 6 * alpha, 8)
    theta = fq(1, 2) * min(fq(2, 3) * (s - 2 * alpha - 2 * beta), (1 - rho) * alpha - 2 * (1 - s))
    ineq = [2 * alpha + 4 * beta > 1, 2 * alpha + 2 * beta + fq(3, 2) * theta < s,
            1 - s - fq(1 - rho, 2) * alpha + fq(1, 2) * theta < 0, 4 * alpha + 2 * beta > 1, 2 * alpha > theta,
            theta > 0]
    m_lin = 2 * alpha + 4 * beta - 1
    m_A = s - 2 * alpha - 2 * beta - fq(3, 2) * theta
    m_B = fq(1 - rho, 2) * alpha - (1 - s) - fq(1, 2) * theta
    eta = min(m_lin, 2 * alpha * s, s * theta * kappa, fq(m_A, 2), fq(m_B, 4))
    return all(ineq), eta, (alpha, beta, theta)


def section_c5():
    t0 = time.perf_counter_ns()
    # (a) poles of R in Q(X) can lie in F_1: X^2 + X - 1 at F_n/F_(n+1) equals (-1)^(n+1)/F_(n+1)^2
    F = [0, 1]
    for _ in range(205):
        F.append(F[-1] + F[-2])
    Qp = [Fr(-1), Fr(1), Fr(1)]
    for n in range(1, 200):
        val = peval(Qp, Fr(F[n], F[n + 1]))
        check(val == Fr((-1) ** (n + 1), F[n + 1] ** 2), "C5.1 Cassini: pole (sqrt5-1)/2 lies in F_1", f"n={n}")
        p0, pm1, q0, qm1 = cf_matrix([1] * n)
        check(Fr(p0, q0) == Fr(F[n], F[n + 1]), "C5.1 convergents of [0;1,1,...] are F_n/F_(n+1)", f"n={n}")
    # (b) cylinder Moebius maps: even words give det +1 and increasing T_a; pole detection by Sturm
    Pn, Qd = [Fr(1)], Qp     # R = 1/(X^2 + X - 1)
    words = []
    for L in [2, 4]:
        def gen(prefix):
            if len(prefix) == L:
                words.append(tuple(prefix))
                return
            for a in range(1, 5):
                gen(prefix + [a])
        gen([])
    for w in words:
        pn, pn1, qn, qn1 = cf_matrix(w)
        check(pn1 * qn - pn * qn1 == 1, "C5.2 det M_a = p_(n-1) q_n - p_n q_(n-1) = +1 for even length", f"{w}")
        num, den = compose_rational(Pn, Qd, w)
        has_pole = sturm_count(den, Fr(0), Fr(1)) > 0
        check(has_pole == all(a == 1 for a in w), "C5.2 closed cylinder meets the pole iff all digits are 1", f"{w}")
        if not has_pole:
            # admissibility data of g = R o T_a: N = num' den - num den' is a nonzero polynomial
            Nn = padd(pmul(pderiv(num), den), pscale(pmul(num, pderiv(den)), Fr(-1)))
            check(len(Nn) > 0, "C5.2 N = P'Q - PQ' nonzero (R nonconstant)", f"{w}")
            bound = max(pdeg(Nn), 2 * pdeg(den))
            for k in range(1, 7):
                for sgn in [1, -1]:
                    dlt = Fr(sgn, 10 ** k)
                    E = padd(Nn, pscale(pmul(den, den), -dlt))
                    check(len(E) > 0 and sturm_count(E, Fr(0), Fr(1)) <= bound,
                          "C5.2 #{g' = +-delta} on [0,1] <= max(deg N, 2 deg Q)", f"{w} k={k}")
    # random-ish rational functions on [0,1] with poles off [0,1]: same data checks
    samples = [([Fr(1), Fr(0), Fr(3)], [Fr(2), Fr(1)]), ([Fr(0), Fr(1), Fr(0), Fr(-1)], [Fr(5), Fr(0), Fr(1)]),
               ([Fr(1, 2), Fr(-3), Fr(1)], [Fr(3), Fr(-1), Fr(1, 3)]), ([Fr(7)], [Fr(1), Fr(1), Fr(1), Fr(1)])]
    for Pn_, Qd_ in samples:
        check(sturm_count(Qd_, Fr(0), Fr(1)) == 0, "C5.2 sample denominators pole-free on [0,1]", "")
        Nn = padd(pmul(pderiv(Pn_), Qd_), pscale(pmul(Pn_, pderiv(Qd_)), Fr(-1)))
        bound = max(pdeg(Nn), 2 * pdeg(Qd_))
        for k in range(1, 9):
            for sgn in [1, -1]:
                E = padd(Nn, pscale(pmul(Qd_, Qd_), -Fr(sgn, 10 ** k)))
                check(sturm_count(E, Fr(0), Fr(1)) <= bound, "C5.2 #{R' = +-delta} bounded uniformly in delta", "")
    # affine R: N = const * Q^2 (the only case with N - delta Q^2 = 0 identically)
    for a_, b_ in [(Fr(2), Fr(3)), (Fr(-5, 7), Fr(1, 2))]:
        Pn_ = [b_, a_]
        Qd_ = [Fr(1)]
        Nn = padd(pmul(pderiv(Pn_), Qd_), pscale(pmul(Pn_, pderiv(Qd_)), Fr(-1)))
        check(Nn == [a_], "C5.2 affine R has R' constant", "")
    # (c) algebraic branches: discriminant and Lojasiewicz polynomial rho = Res_Y(G, G_X) by interpolation
    # G(X, Y) = Y^3 + X Y^2 - 3 Y + X^2 - X - 1/2 ;  G stored as list over Y-degree of X-polynomials
    G = [[Fr(-1, 2), Fr(-1), Fr(1)], [Fr(-3)], [Fr(0), Fr(1)], [Fr(1)]]
    dY = 3
    GX = [pderiv(cf_) for cf_ in G]
    GY = [pscale(G[j + 1], Fr(j + 1)) for j in range(dY)]
    degX = max(pdeg(cf_) for cf_ in G)
    eX = max(j for j in range(len(GX)) if GX[j])

    def at(H, t):
        return [peval(cf_, t) for cf_ in H]
    nb = (dY + dY) * degX + 1
    xs = [Fr(i, 7) for i in range(nb + 3)]
    disc = interpolate(xs[:nb], [resultant(at(G, t), at(GY, t), dY, dY - 1) for t in xs[:nb]])
    for t in xs[nb:]:
        check(peval(disc, t) == resultant(at(G, t), at(GY, t), dY, dY - 1), "C5.3 Res_Y(G, G_Y) interpolation verified", "")
    check(sturm_count(disc, Fr(0), Fr(1)) == 0, "C5.3 discriminant has no zero on [0,1]", "")
    nr = (dY + eX) * degX + 1
    rho = interpolate(xs[:nr], [resultant(at(G, t), at(GX, t), dY, eX) for t in xs[:nr]])
    for t in xs[nr:]:
        check(peval(rho, t) == resultant(at(G, t), at(GX, t), dY, eX), "C5.3 Res_Y(G, G_X) interpolation verified", "")
    check(len(rho) > 0, "C5.3 rho = Res_Y(G, G_X) is a nonzero polynomial", "")
    crit = sturm_count(rho, Fr(0), Fr(1))
    # components: Res_Y(G, G_X + Z G_Y) for Z = +-delta has at most (dY + dY) degX roots in [0,1]
    Dbound = (dY + max(eX, dY - 1)) * degX
    for k in range(1, 7):
        for sgn in [1, -1]:
            Z = Fr(sgn, 10 ** k)
            # range(dY + 1): G_X has Y-degree dY when the leading coefficient a_d(X) is nonconstant
            H = [padd(GX[j] if j < len(GX) else [], pscale(GY[j], Z) if j < len(GY) else []) for j in range(dY + 1)]
            eH = max(j for j in range(len(H)) if H[j])
            nz = (dY + eH) * degX + 1
            rz = interpolate(xs[:nz], [resultant(at(G, t), at(H, t), dY, eH) for t in xs[:nz]])
            check(len(rz) > 0 and sturm_count(rz, Fr(0), Fr(1)) <= Dbound,
                  "C5.3 #{g' = +-delta} <= Bezout bound for the algebraic branch", f"k={k}")
    # (d) GF-46 (2.5) with kappa = 1/D: all five inequalities and eta > 0 for the GF-46/GF-54 regimes
    etas = {}
    for s, rho_k in [(Fr(19, 20), Fr(3, 4)), (Fr(18, 19), Fr(3, 4)), (Fr(46, 51), Fr(1, 2)), (Fr(10, 11), Fr(1, 2))]:
        for D in range(1, 61):
            ok, eta, par = gf46_eta(s, rho_k, Fr(1, D))
            check(ok, "C5.4 (2.5) strict inequalities at the midpoint parameters", f"s={s} rho={rho_k}")
            check(eta > 0, "C5.4 eta(s, rho, 1/D) > 0", f"s={s} D={D}")
            if D in (1, 2, 6):
                etas[(s, rho_k, D)] = eta
    ok, eta, par = gf46_eta(Fr(18, 19), Fr(3, 4), Fr(1))
    check(par[0] == Fr(33, 76) and par[1] == Fr(11, 304), "C5.4 GF-54 midpoint (alpha, beta) at s = 18/19", "")
    ok, eta, par = gf46_eta(Fr(46, 51), Fr(1, 2), Fr(1))
    check(par[0] == Fr(27, 68) and par[1] == Fr(43, 816), "C5.4 GF-54 midpoint (alpha, beta) at s = 46/51", "")
    # (e) closure-matrix witnesses: x = 1/3 + z (z = sum 2^-k!) is simply normal in base 2 on a long
    # certified prefix; 3x - 1 = 3z has digit 0 with density -> 1 (finite illustration of the exact proof)
    fact = [1]
    for k in range(1, 8):
        fact.append(fact[-1] * k)
    z = sum(Fr(1, 2 ** f) for f in fact[1:8])
    xw = Fr(1, 3) + z
    ds = digits_of(xw, 2, 4000)
    ones = sum(ds[720:4000])
    check(abs(2 * ones - (4000 - 720)) <= 4, "C5.5 x = 1/3 + z: balanced digits between factorial insertions", "")
    ds3 = digits_of(3 * z, 2, 4000)
    check(sum(ds3[730:4000]) <= 4, "C5.5 3z: digit 1 absent between insertions", "")
    return {"crit": crit, "etas": etas, "rho": rho, "disc_deg": pdeg(disc), "t": time.perf_counter_ns() - t0}


# ==========================================================================
# AST self-audit: no floats, no negative integer powers, all divisions inside fq()
# ==========================================================================

def section_ast():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    parents = {}
    for node in ast.walk(tree):
        for ch in ast.iter_child_nodes(node):
            parents[ch] = node
    floats = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    check(not floats, "AST no float literals", str(len(floats)))
    fcalls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
              and n.func.id in ("float", "round", "complex")]
    check(not fcalls, "AST no float()/round()/complex() calls", str(len(fcalls)))
    negpow = [n for n in ast.walk(tree) if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Pow)
              and isinstance(n.right, ast.UnaryOp) and isinstance(n.right.op, ast.USub)]
    check(not negpow, "AST no negative integer exponents", str(len(negpow)))
    divs = [n for n in ast.walk(tree) if isinstance(n, (ast.BinOp, ast.AugAssign)) and isinstance(n.op, ast.Div)]
    for n in divs:
        p = parents.get(n)
        while p is not None and not (isinstance(p, ast.FunctionDef) and p.name == "fq"):
            p = parents.get(p)
        check(p is not None, "AST every true division lies inside fq()", f"line {n.lineno}")
    check(len(divs) == 1, "AST exactly one true division (inside fq)", str(len(divs)))
    imports = [n for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module == "math"]
    for n in imports:
        for a in n.names:
            check(a.name in ("gcd", "isqrt"), "AST math imports limited to gcd, isqrt", a.name)
    mathattr = [n for n in ast.walk(tree) if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name)
                and n.value.id == "math"]
    check(not mathattr, "AST no math.* attribute use", str(len(mathattr)))


def main():
    T0 = time.perf_counter_ns()
    r1 = section_c1()
    r3 = section_c3()
    r4 = section_c4()
    r2 = section_c2()
    r5 = section_c5()
    section_ast()
    print("Phase 27 Track C certificates (all exact int/Fraction; zero floats)\n")
    print("C3 eventual periods of h_n mod p^k (n in [450, 900]):",
          ", ".join(f"p={p},k={k}: {v}" for (p, k), v in sorted(r3["periods"].items())))
    for p, mx, bl in r3["sizes"]:
        print(f"  [finite] p={p}: max_(100<n<=300) |g_n| = {dec(mx, 8)}; (n, bitlen h_n, bitlen p^n) = {bl}")
    for (p, b), (lo, hi) in sorted(r3["ytab"].items()):
        print(f"  y(p={p}, b={b}) = 1/(1 + b alpha(b,p)) in [{dec(lo, 18)}, {dec(hi, 18)}]")
    print("C3 dense-insertion barrier (p, b, N, ord_{p^N}(b)):",
          "; ".join(f"({p},{b},{N}): {o}" for p, b, N, o in r3["bar"][:6]))
    for (p, b), (lo, hi) in sorted(r4["ctab"].items()):
        print(f"C4 C_(p={p}, b={b}) in [{dec(lo, 30)}, {dec(hi, 30)}]")
    print("C1 exact D_infty of coefficient-inverted rational values:",
          "; ".join(f"x={x} b={b}: {D}" for x, b, D in r1["dvals"]))
    print("C1 self-dual background D_infty(1/(b^q - 1)):", "; ".join(f"b={b},q={q}: {D}" for p, q, b, D in r1["bg"]))
    print("C2 ord_{P_K}(2):", "; ".join(f"K={K}: {o} ({o.bit_length()} bits)" for K, o in r2["orders"].items()))
    print(f"C2 primes 5 <= l <= 1000 dividing P_K for infinitely many K: {len(r2['rec'])}; never: {len(r2['never'])}"
          f" (never-list starts {r2['never'][:12]})")
    for b, (worst, trans, n) in sorted(r2["runstat"].items()):
        print(f"  [finite] 1/alpha(2,3) base {b}: {n} certified digits, max run ratio L/N over N >= 100 = {worst}, transitions = {trans}")
    nc, lastbits, nwin = r2["nconv"]
    print(f"C2 isolated-approximant test: {nc} certified convergents of alpha(2,3) (last q has {lastbits} bits);"
          f" {nwin} with 2^10 <= q <= 2^900; those passing exponent 12/5 have denominators of bit length", r2["good"])
    print(f"C5 algebraic example: deg disc = {r5['disc_deg']}, critical points of the branch data in [0,1] = {r5['crit']}")
    for (s, rho_k, D), eta in sorted(r5["etas"].items(), key=lambda t: (str(t[0][0]), t[0][2])):
        print(f"  eta(s={s}, rho={rho_k}, kappa=1/{D}) = {eta}")
    print("\nCertificate counts:")
    total = 0
    for k in COUNTS:
        print(f"  [{LABELS[k]}] {k}: {COUNTS[k]}")
        total += COUNTS[k]
    groups = {}
    for k, v in COUNTS.items():
        g = k.split()[0]
        groups[g] = groups.get(g, 0) + v
    print("\nGroup totals:", ", ".join(f"{g}: {v}" for g, v in groups.items()))
    print(f"TOTAL exact/encl assertions: {total}")
    print("runtime (ms): C1", r1["t"] // 10 ** 6, "C3", r3["t"] // 10 ** 6, "C4", r4["t"] // 10 ** 6,
          "C2", r2["t"] // 10 ** 6, "C5", r5["t"] // 10 ** 6)
    print("elapsed (ms):", (time.perf_counter_ns() - T0) // 10 ** 6)
    return 0


if __name__ == "__main__":
    sys.exit(main())
