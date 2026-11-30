#!/usr/bin/env python3
"""
Phase 28 Track E — Algebraic Irrationals, Pell-Ostrowski Dynamics, and Signed Complexity (E1–E5).

Strict evidence separation:
  - Sections E1–E5: pure exact int / fractions.Fraction / exact quadratic & biquadratic
    field arithmetic ([exact]) with ZERO floating-point operations or literals inside any
    audited verification function (AST self-audited).
  - Final section ([finite] / [float]): clearly isolated finite measurements and decimal
    readouts that bear on no asymptotic limit.

Standard library only. Run on Windows with:
    python -B scripts/phase28_algebraic_pell.py
"""

import ast
from collections import deque
from fractions import Fraction
import math
from pathlib import Path

CHECKS = 0
EXACT_CHECKS = 0


def check(cond, msg):
    global CHECKS, EXACT_CHECKS
    if not cond:
        raise AssertionError(f"FAILED [exact]: {msg}")
    CHECKS += 1
    EXACT_CHECKS += 1


# ===========================================================================
# Exact int / Fraction / Quadratic & Biquadratic Field Primitives (ZERO floats)
# ===========================================================================

def fdiv(a, b):
    """Exact Fraction division without using `/` operator."""
    a = Fraction(a)
    b = Fraction(b)
    assert b != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def vp_int(n, p):
    assert n != 0
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def factor_int_exact(n):
    """Deterministic trial-division factorization of positive integer n."""
    assert n >= 1
    facs = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            facs[d] = facs.get(d, 0) + 1
            n //= d
        d = 3 if d == 2 else d + 2
    if n > 1:
        facs[n] = facs.get(n, 0) + 1
    return facs


def mult_order(a, m):
    """Exact multiplicative order of a modulo m (gcd(a, m) == 1)."""
    if m == 1:
        return 1
    assert math.gcd(a, m) == 1
    facs = factor_int_exact(m)
    phi = m
    for p in facs:
        phi = (phi // p) * (p - 1)
    d = phi
    for p in factor_int_exact(phi):
        while d % p == 0 and pow(a, d // p, m) == 1:
            d //= p
    return d


def naf_digits(n):
    """Canonical Reitwiesner NAF of integer n from LSB."""
    sign = 1
    if n < 0:
        sign = -1
        n = -n
    digs = []
    while n > 0:
        if n & 1:
            d = 2 - (n & 3)
            n -= d
            digs.append(sign * d)
        else:
            digs.append(0)
        n >>= 1
    return digs


def naf_weight(n):
    return sum(1 for d in naf_digits(n) if d != 0)


def orbit_density_I2(u, Q, T=None):
    """Exact doubling-orbit visit density c(u/Q) to I_2 = [1/3, 2/3) for odd Q >= 3."""
    g = math.gcd(u, Q)
    u //= g
    Q //= g
    assert Q >= 1 and (Q & 1) == 1
    if Q == 1:
        return Fraction(0)
    if T is None:
        T = mult_order(2, Q)
    cur = u % Q
    hits = 0
    for _ in range(T):
        if Q <= 3 * cur < 2 * Q:
            hits += 1
        cur = (2 * cur) % Q
    return Fraction(hits, T)


# Quadratic field Q(sqrt(D)) arithmetic: pair (Fraction(u), Fraction(v)) = u + v*sqrt(D)
def qadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def qsub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def qmul(x, y, D):
    return (x[0] * y[0] + D * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def qnorm(x, D):
    return x[0] * x[0] - D * x[1] * x[1]


def qinv(x, D):
    n = qnorm(x, D)
    assert n != 0
    return (fdiv(x[0], n), fdiv(-x[1], n))


def qpow(x, k, D):
    res = (Fraction(1), Fraction(0))
    base = x
    while k > 0:
        if k & 1:
            res = qmul(res, base, D)
        base = qmul(base, base, D)
        k >>= 1
    return res


def quad_cmp_zero(u, v, D):
    """Exact sign (-1, 0, +1) of u + v*sqrt(D) for Fractions u, v and nonsquare D > 0."""
    u = Fraction(u)
    v = Fraction(v)
    if u == 0 and v == 0:
        return 0
    if u >= 0 and v >= 0:
        return 1
    if u <= 0 and v <= 0:
        return -1
    lhs = u * u
    rhs = D * v * v
    if u > 0:
        return 1 if lhs > rhs else -1
    return -1 if lhs > rhs else 1


def quad_gt(x, y, D):
    return quad_cmp_zero(x[0] - y[0], x[1] - y[1], D) > 0


def quad_lt(x, y, D):
    return quad_cmp_zero(x[0] - y[0], x[1] - y[1], D) < 0


def quad_floor_mul(M, D):
    """Exact floor(M * sqrt(D)) for integer M >= 0."""
    return math.isqrt(D * M * M)


def quad_fract_mul(M, D):
    """Exact {M * sqrt(D)} as (u, v) in Q(sqrt(D))."""
    return (Fraction(-quad_floor_mul(M, D)), Fraction(M))


def det_frac(mat):
    """Exact Gaussian elimination determinant of a matrix of Fractions (no `/` operator)."""
    n = len(mat)
    A = [[Fraction(mat[i][j]) for j in range(n)] for i in range(n)]
    det = Fraction(1)
    for k in range(n):
        piv = None
        for r in range(k, n):
            if A[r][k] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            det = -det
        det *= A[k][k]
        for i in range(k + 1, n):
            fac = fdiv(A[i][k], A[k][k])
            for j in range(k, n):
                A[i][j] -= fac * A[k][j]
    return det


def det_quad(mat, D):
    """Exact determinant of a matrix over Q(sqrt(D))."""
    n = len(mat)
    A = [[mat[i][j] for j in range(n)] for i in range(n)]
    det = (Fraction(1), Fraction(0))
    for k in range(n):
        piv = None
        for r in range(k, n):
            if A[r][k][0] != 0 or A[r][k][1] != 0:
                piv = r
                break
        if piv is None:
            return (Fraction(0), Fraction(0))
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            det = (-det[0], -det[1])
        det = qmul(det, A[k][k], D)
        inv_piv = qinv(A[k][k], D)
        for i in range(k + 1, n):
            fac = qmul(A[i][k], inv_piv, D)
            for j in range(k, n):
                A[i][j] = qsub(A[i][j], qmul(fac, A[k][j], D))
    return det


# Biquadratic field Q(sqrt(2), sqrt(3)): 4-tuple (a, b, c, d) = a + b*s2 + c*s3 + d*s6
def badd(x, y):
    return (x[0] + y[0], x[1] + y[1], x[2] + y[2], x[3] + y[3])


def bsub(x, y):
    return (x[0] - y[0], x[1] - y[1], x[2] - y[2], x[3] - y[3])


def bmul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (
        a * e + 2 * b * f + 3 * c * g + 6 * d * h,
        a * f + b * e + 3 * c * h + 3 * d * g,
        a * g + c * e + 2 * b * h + 2 * d * f,
        a * h + d * e + b * g + c * f,
    )


def bnorm(x):
    c1 = (x[0], -x[1], x[2], -x[3])
    c2 = (x[0], x[1], -x[2], -x[3])
    c3 = (x[0], -x[1], -x[2], x[3])
    prod = bmul(x, bmul(c1, bmul(c2, c3)))
    assert prod[1] == 0 and prod[2] == 0 and prod[3] == 0
    return prod[0]


def binv(x):
    c1 = (x[0], -x[1], x[2], -x[3])
    c2 = (x[0], x[1], -x[2], -x[3])
    c3 = (x[0], -x[1], -x[2], x[3])
    adj = bmul(c1, bmul(c2, c3))
    n = bmul(x, adj)
    assert n[1] == 0 and n[2] == 0 and n[3] == 0 and n[0] != 0
    return (fdiv(adj[0], n[0]), fdiv(adj[1], n[0]), fdiv(adj[2], n[0]), fdiv(adj[3], n[0]))


def det_biquad(mat):
    n = len(mat)
    A = [[mat[i][j] for j in range(n)] for i in range(n)]
    det = (Fraction(1), Fraction(0), Fraction(0), Fraction(0))
    for k in range(n):
        piv = None
        for r in range(k, n):
            if any(v != 0 for v in A[r][k]):
                piv = r
                break
        if piv is None:
            return (Fraction(0), Fraction(0), Fraction(0), Fraction(0))
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            det = (-det[0], -det[1], -det[2], -det[3])
        det = bmul(det, A[k][k])
        inv_piv = binv(A[k][k])
        for i in range(k + 1, n):
            fac = bmul(A[i][k], inv_piv)
            for j in range(k, n):
                A[i][j] = bsub(A[i][j], bmul(fac, A[k][j]))
    return det


def cheb_T(n, x):
    x = Fraction(x)
    if n == 0:
        return Fraction(1)
    if n == 1:
        return x
    a, b = Fraction(1), x
    for _ in range(2, n + 1):
        a, b = b, 2 * x * b - a
    return b


def cheb_U(n, x):
    x = Fraction(x)
    if n == 0:
        return Fraction(1)
    if n == 1:
        return 2 * x
    a, b = Fraction(1), 2 * x
    for _ in range(2, n + 1):
        a, b = b, 2 * x * b - a
    return b


def sigma1_exact_from_bits(bits, non_dyadic=True):
    """Exact minimal signed-binary weight sigma_1(x; N) via 2-state carry DP (GF-44 / C4.3).
    For non-dyadic x, boundary carries c_0, c_N in {0, 1} are both free:
    s_m = d_m + c_m - 2 c_{m-1} in {-1, 0, 1}."""
    assert non_dyadic
    v0, v1 = 0, 0
    for d in bits:
        if d == 0:
            v0, v1 = v0, min(v0, v1) + 1
        else:
            v0, v1 = min(v0, v1) + 1, v1
    return min(v0, v1)


def transitions_from_bits(bits):
    """Exact adjacent binary digit transition count chi_N(x) = #{1 <= m < N : d_m != d_{m+1}}."""
    return sum(1 for i in range(len(bits) - 1) if bits[i] != bits[i + 1])


def bits_of_rat_sqrt(num, den, D, N):
    """Exact first N fractional binary digits of (num / den) * sqrt(D) (num >= 0, den >= 1)."""
    # floor(2^N * num * sqrt(D) / den) = isqrt(4^N * num^2 * D) // den
    A_N = math.isqrt((num * num * D) << (2 * N)) // den
    # Extract fractional bits from MSB (position 1) to LSB (position N)
    return [(A_N >> (N - 1 - i)) & 1 for i in range(N)]


def bits_of_affine_sqrt(a_num, a_den, c_num, c_den, D, N):
    """Exact first N fractional binary digits of a_num/a_den + (c_num/c_den)*sqrt(D) (c_num > 0)."""
    # Scale by L = lcm(a_den, c_den): 2^N * x = (2^N * A_s + isqrt(4^N * C_s^2 * D)) // L
    L = math.lcm(a_den, c_den)
    A_s = a_num * (L // a_den)
    C_s = c_num * (L // c_den)
    assert C_s > 0
    # floor((2^N * A_s + 2^N * C_s * sqrt(D)) / L): since C_s*sqrt(D) is irrational,
    # floor(2^N * A_s + isqrt(4^N * C_s^2 * D)) == floor(2^N * A_s + 2^N * C_s * sqrt(D))
    tot = (A_s << N) + math.isqrt((C_s * C_s * D) << (2 * N))
    A_N = tot // L
    return [(A_N >> (N - 1 - i)) & 1 for i in range(N)]


# ===========================================================================
# E1: Supremum of Periodic Orbit Density c(2 a^2 / q^2) & Wieferich Dichotomy
# ===========================================================================

def verify_e1():
    stats = {}

    # 1. Exact M-grid reduction identity for ALL odd 3 <= q <= 119 and coprime a <= 15
    for q in range(3, 120, 2):
        Q = q * q
        T0 = mult_order(2, q)
        T = mult_order(2, Q)
        check(T % T0 == 0, f"E1: T0 | T at q={q}")
        M = T // T0
        check(q % M == 0, f"E1: M | q at q={q}")
        chi3 = 0 if (M % 3 == 0) else (1 if (M % 3 == 1) else -1)
        for a in range(1, min(q, 16)):
            if math.gcd(a, q) != 1:
                continue
            u = 2 * a * a
            c_full = orbit_density_I2(u, Q, T)
            c_red = orbit_density_I2(M * u, Q)
            lhs = c_full - Fraction(1, 3)
            rhs = Fraction(chi3, M) * (c_red - Fraction(1, 3))
            check(lhs == rhs, f"E1: M-grid reduction q={q}, a={a}: {lhs} != {rhs}")
            if M > 1:
                check(c_full < Fraction(2, 5), f"E1: M > 1 => c < 2/5 at q={q}, a={a}")
            if M % 3 == 0:
                check(c_full == Fraction(1, 3), f"E1: 3 | M => c == 1/3 at q={q}, a={a}")

    # 2. Exact Mersenne / Fermat family q = 2^m +/- 1 (2 <= m <= 8): M(q) == q identically!
    for m in range(2, 9):
        for q in ((1 << m) - 1, (1 << m) + 1):
            if q < 3:
                continue
            T0 = mult_order(2, q)
            T = mult_order(2, q * q)
            M = T // T0
            check(M == q, f"E1: M(2^{m}+/-1={q}) == q (got {M})")
            if q <= 65:
                c_val = orbit_density_I2(2, q * q, T)
                check(abs(c_val - Fraction(1, 3)) <= Fraction(1, 3 * q),
                      f"E1: |c(2/{q}^2) - 1/3| <= 1/(3q)")

    # 3. Exact top-prime LTE valuation formula v_P(M(q)) = max(0, 2e - w_P) - max(0, e - w_P)
    test_qs = list(range(3, 180, 2)) + [
        1093, 3511, 1093 * 1093, 7 * 1093, 3 * 7 * 13 * 1093, 9 * 5 * 13 * 3511
    ]
    for q in test_qs:
        facs = factor_int_exact(q)
        P = max(facs.keys())
        e = facs[P]
        # Compute w_P = v_P(2^(P-1) - 1) via modular arithmetic (no huge power!)
        w_P = 0
        pk = P
        while pow(2, P - 1, pk) == 1:
            w_P += 1
            pk *= P
        T0 = mult_order(2, q)
        T = mult_order(2, q * q)
        M = T // T0
        pred_vP = max(0, 2 * e - w_P) - max(0, e - w_P)
        check(vp_int(M, P) == pred_vP, f"E1: v_P(M({q})) == {pred_vP}")
        if w_P == 1:
            check(M % (P ** e) == 0, f"E1: non-Wieferich top prime => P^e | M at q={q}")

    # 4. Exact non-Wieferich maximum proof components + exhaustive sweep 3 <= q <= 151
    check(Fraction(6, 17) < Fraction(5, 14), "E1: 6/17 < 5/14 (84 < 85)")
    # Exact exhaustive orbit scan over ALL coprime QR orbits for q in {5, 7, 11, 21, 55} and all odd q <= 151
    non_w_best = (Fraction(0), 0, 0)
    non_w_winners = set()
    for q in range(3, 152, 2):
        Q = q * q
        T = mult_order(2, Q)
        seen = bytearray(Q)
        q_max = Fraction(0)
        q_min = Fraction(1)
        q_best_a = 0
        for a in range(1, Q // 2 + 1):
            if math.gcd(a, q) != 1:
                continue
            u = (2 * a * a) % Q
            if seen[u]:
                continue
            cur = u
            hits = 0
            for _ in range(T):
                seen[cur] = 1
                if Q <= 3 * cur < 2 * Q:
                    hits += 1
                cur = (2 * cur) % Q
            f = Fraction(hits, T)
            if f > q_max:
                q_max = f
                q_best_a = a
            if f < q_min:
                q_min = f
        check(q_max <= Fraction(5, 14), f"E1: non-Wieferich q={q} has max <= 5/14")
        if q_max == Fraction(5, 14):
            non_w_winners.add(q)
        if q_max > non_w_best[0]:
            non_w_best = (q_max, q, q_best_a)
        if q == 5:
            check(q_max == Fraction(3, 10) and q_min == Fraction(3, 10), "E1: q=5 exact 3/10")
        elif q == 7:
            check(q_max == Fraction(1, 3) and q_min == Fraction(1, 3), "E1: q=7 exact 1/3")
        elif q == 11:
            check(q_max == Fraction(18, 55) and q_min == Fraction(18, 55), "E1: q=11 exact 18/55")
        elif q == 21:
            check(q_max == Fraction(5, 14) and q_best_a == 5, "E1: q=21 exact 5/14 at a=5")
            check(orbit_density_I2(50, 63) == Fraction(1, 2), "E1: c(50/63) = 1/2")
        elif q == 55:
            check(q_max == Fraction(15, 44) and q_min == Fraction(71, 220), "E1: q=55 exact 15/44")
    check(non_w_winners == {21}, f"E1: unique non-Wieferich winner <= 151 is q=21 (got {non_w_winners})")
    stats["non_w_max"] = non_w_best

    # 5. Exact Wieferich primes 1093 and 3511: w_p == 2, exhaustive orbit maxima!
    for p, T_exp in ((1093, 364), (3511, 1755)):
        check(pow(2, p - 1, p * p) == 1 and pow(2, p - 1, p * p * p) != 1,
              f"E1: w_{p} == 2 exact")
        check(mult_order(2, p) == T_exp and mult_order(2, p * p) == T_exp,
              f"E1: ord_{p}(2) == ord_{p}^2(2) == {T_exp}")

    # Exhaustive scan of ALL 3279 coprime orbits of 1093^2 (note (2/1093) = -1, so every orbit contains 2*a^2!)
    Q1093 = 1093 * 1093
    seen = bytearray(Q1093)
    orbs_1093 = 0
    best_1093 = (0, 0)
    worst_1093 = (364, 0)
    for u in range(1, Q1093):
        if u % 1093 == 0 or seen[u]:
            continue
        orbs_1093 += 1
        cur = u
        hits = 0
        for _ in range(364):
            seen[cur] = 1
            if Q1093 <= 3 * cur < 2 * Q1093:
                hits += 1
            cur = (2 * cur) % Q1093
        if hits > best_1093[0]:
            best_1093 = (hits, u)
        if hits < worst_1093[0]:
            worst_1093 = (hits, u)
    check(orbs_1093 == 3279, f"E1: 1093^2 has 3279 coprime orbits (got {orbs_1093})")
    check(Fraction(best_1093[0], 364) == Fraction(71, 182), "E1: exact max for q=1093 is 71/182")
    check(Fraction(worst_1093[0], 364) == Fraction(45, 182), "E1: exact min for q=1093 is 45/182")
    # Find smallest positive a >= 1 hitting the winning orbit, AND best over 1 <= a < 1093!
    win_orb = set()
    cur = best_1093[1]
    for _ in range(364):
        win_orb.add(cur)
        cur = (2 * cur) % Q1093
    min_a_1093 = next(a for a in range(1, Q1093) if a % 1093 != 0 and (2 * a * a) % Q1093 in win_orb)
    check(min_a_1093 == 10413, f"E1: smallest a >= 1 for q=1093 champion is 10413 (got {min_a_1093})")
    check(2 * min_a_1093 * min_a_1093 == 181 * Q1093 + 629669, "E1: 2*10413^2 = 181*1093^2 + 629669")
    check(orbit_density_I2(2 * min_a_1093 * min_a_1093, Q1093, 364) == Fraction(71, 182),
          "E1: direct c(2*10413^2 / 1093^2) == 71/182")
    best_small_a_1093 = (Fraction(0), 0)
    for a in range(1, 1093):
        f = orbit_density_I2(2 * a * a, Q1093, 364)
        if f > best_small_a_1093[0]:
            best_small_a_1093 = (f, a)
    stats["1093_max"] = (Fraction(71, 182), min_a_1093)
    stats["1093_small_a_max"] = best_small_a_1093

    # Exhaustive scan of ALL 3511 QR orbits of 3511^2!
    # Verify (2/3511) == +1 and <2> has index 2 in (Z/3511Z)^x, so 2*(1 + k*3511) (0 <= k < 3511)
    # are EXACTLY all 3511 distinct QR orbits of 3511^2!
    Q3511 = 3511 * 3511
    check(pow(2, 1755, 3511) == 1 and 3510 == 2 * 1755, "E1: <2> == QR mod 3511")
    best_3511 = (0, 0)
    worst_3511 = (1755, 0)
    for k in range(3511):
        cur = (2 * (1 + k * 3511)) % Q3511
        hits = 0
        for _ in range(1755):
            if Q3511 <= 3 * cur < 2 * Q3511:
                hits += 1
            cur = (2 * cur) % Q3511
        if hits > best_3511[0]:
            best_3511 = (hits, k)
        if hits < worst_3511[0]:
            worst_3511 = (hits, k)
    check(Fraction(best_3511[0], 1755) == Fraction(209, 585), "E1: exact max for q=3511 is 209/585")
    check(Fraction(worst_3511[0], 1755) == Fraction(14, 45), "E1: exact min for q=3511 is 14/45")
    # Certify explicit minimal positive a hitting the winning 209/585 orbit of 3511^2
    win_3511 = set()
    cur = (2 * (1 + best_3511[1] * 3511)) % Q3511
    for _ in range(1755):
        win_3511.add(cur)
        cur = (2 * cur) % Q3511
    a_3511 = next(a for a in range(1, Q3511) if a % 3511 != 0 and (2 * a * a) % Q3511 in win_3511)
    check(orbit_density_I2(2 * a_3511 * a_3511, Q3511, 1755) == Fraction(209, 585),
          "E1: direct c(2*a_3511^2 / 3511^2) == 209/585")
    stats["3511_max"] = (Fraction(209, 585), a_3511)

    # Exact count of all M(q) == 1 divisors in the {1093, 3511} Wieferich universe
    m1_count = 0
    for e3 in range(3):
        for e5 in range(2):
            for e7 in range(2):
                for e13 in range(2):
                    for e1093 in range(2):
                        for e3511 in range(2):
                            q = (3 ** e3) * (5 ** e5) * (7 ** e7) * (13 ** e13) * (1093 ** e1093) * (3511 ** e3511)
                            if q == 1:
                                continue
                            if mult_order(2, q) == mult_order(2, q * q):
                                m1_count += 1
    check(m1_count == 43, f"E1: exact count of M(q)=1 integers in {{1093,3511}} universe == 43 (got {m1_count})")

    # 6. Base-4 {1, 2}-word exact characterization of c(u/Q) == 1/2 for all odd 3 <= Q <= 127
    def is_base4_12(w, L):
        for _ in range(L):
            if (w & 3) not in (1, 2):
                return False
            w >>= 2
        return w == 0

    half_witnesses = 0
    for Q in range(3, 128, 2):
        T = mult_order(2, Q)
        for u in range(1, Q):
            if math.gcd(u, Q) != 1:
                continue
            is_half = (orbit_density_I2(u, Q, T) == Fraction(1, 2))
            if T % 2 == 1:
                check(not is_half, f"E1: odd period T={T} cannot give c=1/2 at {u}/{Q}")
            else:
                L = T // 2
                scale = ((1 << T) - 1) // Q
                w1 = u * scale
                w2 = ((2 * u) % Q) * scale
                b4_ok = is_base4_12(w1, L) or is_base4_12(w2, L)
                check(is_half == b4_ok, f"E1: base-4 {{1,2}} iff c=1/2 at {u}/{Q}")
                if is_half:
                    half_witnesses += 1
    check(half_witnesses > 0, f"E1: base-4 {{1,2}} checked ({half_witnesses} c=1/2 witnesses)")
    # Minor 2 normalization check: unreduced u = 88 mod Q = 63 must first normalize to u0 = 25 in [1, Q)
    u_raw, Q_norm = 88, 63
    u_red = u_raw % Q_norm
    check(u_red == 25 and orbit_density_I2(u_raw, Q_norm) == Fraction(1, 2), "E1 Minor 2: c(88/63) = 1/2")
    check(not is_base4_12(u_raw, 3) and not is_base4_12((2 * u_raw) % Q_norm, 3) and is_base4_12(u_red, 3),
          "E1 Minor 2: raw u=88 and 2u mod 63=50 fail 3-digit base-4 test; normalized u0=25=121_4 passes")

    # 7. Prop E1.4: coprime-D ALL-unit exceptional bounds, exact valuation/orbit families, champions & counterexamples
    # (a) Exhaustive ALL-unit-orbit check at exceptional denominators q in {5, 7, 11, 21, 55} (locks Prop E1.4(1))
    exc_unit_max = {
        5: Fraction(3, 10),
        7: Fraction(1, 3),
        11: Fraction(18, 55),
        21: Fraction(5, 14),
        55: Fraction(15, 44),
    }
    for q_exc, max_exp in exc_unit_max.items():
        Q_exc = q_exc * q_exc
        T_exc = mult_order(2, Q_exc)
        seen_u = bytearray(Q_exc)
        u_max = Fraction(0)
        for u in range(1, Q_exc):
            if math.gcd(u, q_exc) != 1 or seen_u[u]:
                continue
            cur = u
            hits = 0
            for _ in range(T_exc):
                seen_u[cur] = 1
                if Q_exc <= 3 * cur < 2 * Q_exc:
                    hits += 1
                cur = (2 * cur) % Q_exc
            f = Fraction(hits, T_exc)
            if f > u_max:
                u_max = f
        check(u_max == max_exp and u_max <= Fraction(5, 14),
              f"E1 Prop E1.4(1): all-unit max at q={q_exc} is {max_exp} (got {u_max})")

    # (b) Exact single-orbit certification for v_3(D)=1 (Q=3) and v_5(D)=1 (Q=5)
    for u in (1, 2):
        check(orbit_density_I2(u, 3) == Fraction(1, 2), f"E1 Prop E1.4: c({u}/3) == 1/2")
    for u in (1, 2, 3, 4):
        check(orbit_density_I2(u, 5) == Fraction(1, 2), f"E1 Prop E1.4: c({u}/5) == 1/2")

    # (c) Exact complete classification for v_7(D)=1, 3 nmid D (D = 7m, gcd(m, 21)=1, q=21, Q=63)
    half_63 = {u for u in range(1, 63) if math.gcd(u, 63) == 1 and orbit_density_I2(u, 63) == Fraction(1, 2)}
    check(half_63 == {11, 13, 19, 22, 25, 26, 37, 38, 41, 44, 50, 52},
          f"E1 Prop E1.4: exact 12 half-density units mod 63")
    pm_pow2_63 = {1, 2, 4, 8, 16, 31, 32, 47, 55, 59, 61, 62}
    allowed_a_21 = (1, 2, 4, 5, 8, 10, 11)
    for m_cls in range(1, 63):
        if math.gcd(m_cls, 63) != 1:
            continue
        fixed_a5_ok = ((25 * m_cls) % 63) in half_63
        check(fixed_a5_ok == (m_cls in pm_pow2_63),
              f"E1 Prop E1.4: fixed a=5 works for m={m_cls} mod 63 iff m in +/-<2>")
        exists_a = any(((m_cls * a * a) % 63) in half_63 for a in allowed_a_21)
        check(exists_a, f"E1 Prop E1.4: some a in {allowed_a_21} gives c(m*a^2/63)=1/2 for m={m_cls}")

    # (d) Verified individual general-D champions
    general_D_cases = [
        (3, 3, 1, 3, Fraction(1, 2)),
        (5, 5, 1, 5, Fraction(1, 2)),
        (6, 3, 1, 3, Fraction(1, 2)),
        (7, 21, 5, 63, Fraction(1, 2)),
        (10, 5, 1, 5, Fraction(1, 2)),
        (11, 55, 7, 275, Fraction(9, 20)),
        (13, 39, 5, 117, Fraction(5, 12)),
        (14, 21, 5, 63, Fraction(1, 2)),
        (15, 3, 1, 3, Fraction(1, 2)),
        (19, 57, 5, 171, Fraction(4, 9)),
    ]
    for D, q, a, red_den, c_exp in general_D_cases:
        check(math.gcd(a, q) == 1, f"E1 general D={D}: gcd({a},{q})=1")
        r = Fraction(D * a * a, q * q)
        check(r.denominator == red_den, f"E1 general D={D}: red_den={r.denominator} != {red_den}")
        check(orbit_density_I2(r.numerator, r.denominator) == c_exp,
              f"E1 general D={D}: c({r}) == {c_exp}")

    # (e) Explicit scope-locking checks for reviewer counterexamples (D = 21, 35, 27, 50) and exact repairs
    counterexample_D_cases = [
        (21, 21, 5, Fraction(25, 21), Fraction(1, 3)),    # 3 | D cancels extra factor of 3
        (35, 21, 5, Fraction(125, 63), Fraction(1, 6)),   # m=5 not in +/-<2> mod 63 => fixed a=5 fails
        (27, 3, 1, Fraction(3, 1), Fraction(0)),          # v_3(27)=3 => integer, non-dyadicity lost
        (50, 5, 1, Fraction(2, 1), Fraction(0)),          # v_5(50)=2 => integer, non-dyadicity lost
        # Repaired witnesses under exact conditions:
        (21, 3, 1, Fraction(7, 3), Fraction(1, 2)),       # v_3(21)=1 => q=3, a=1 gives c=1/2
        (35, 21, 11, Fraction(605, 63), Fraction(1, 2)),  # v_7(35)=1, 3 nmid 35 => adapted a=11 gives c=1/2
        (35, 5, 1, Fraction(7, 5), Fraction(1, 2)),       # v_5(35)=1 => q=5, a=1 gives c=1/2
        (27, 9, 1, Fraction(1, 3), Fraction(1, 2)),       # v_3(27)=3 odd => q=9, a=1 gives c=1/2
    ]
    for D, q, a, r_exp, c_exp in counterexample_D_cases:
        check(math.gcd(a, q) == 1, f"E1 Prop E1.4 counterexample/repair D={D}: gcd({a},{q})=1")
        r = Fraction(D * a * a, q * q)
        check(r == r_exp, f"E1 Prop E1.4 counterexample/repair D={D}: r={r} != {r_exp}")
        check(orbit_density_I2(r.numerator, r.denominator) == c_exp,
              f"E1 Prop E1.4 counterexample/repair D={D}: c({r}) == {c_exp}")

    return stats


# ===========================================================================
# E2: q-Torsion Grid Obstruction, Simultaneous Inert Forcing & Countermodels
# ===========================================================================

def verify_e2():
    stats = {}

    # 1. Exact q-torsion cycle decomposition & 1/2 * omega([1/6, 5/6)) == c(O_i) for all odd 3 <= q <= 55
    for q in range(3, 56, 2):
        # Verify 1/6, 5/6 not in Gamma_q (since q is odd, 6 does not divide q => 6j != q, 5q)
        for j in range(q):
            check(6 * j != q and 6 * j != 5 * q, f"E2: 1/6, 5/6 not in Gamma_{q}")
        seen = [False] * q
        seen[0] = True
        for j in range(1, q):
            if seen[j]:
                continue
            orb = []
            cur = j
            while not seen[cur]:
                seen[cur] = True
                orb.append(cur)
                cur = (2 * cur) % q
            hits_I2 = sum(1 for x in orb if q <= 3 * x < 2 * q)
            hits_J2 = sum(1 for x in orb if q <= 6 * x < 5 * q)
            check(hits_J2 == 2 * hits_I2, f"E2: J2 == 2*I2 on cycle of {j}/{q}")
            check(hits_I2 >= 1 and 2 * hits_I2 <= len(orb), f"E2: 1/T <= c <= 1/2 on {j}/{q}")

    # 2. Simultaneous inert-prime forcing for z_j = (sqrt(2) - j)/q vs split-prime failure!
    # Minimal polynomial of z_j = (sqrt(2) - j)/q: q^2 z^2 + 2 j q z + (j^2 - 2) = 0
    # Dividing by q gives q z^2 + 2 j z = (2 - j^2)/q.
    for q in (3, 5, 11, 13, 19):  # inert primes: q % 8 in (3, 5)
        check(q % 8 in (3, 5), f"E2: {q} inert in Q(sqrt(2))")
        min_c = Fraction(1)
        for j in range(q):
            rem = (2 - j * j) % q
            check(rem != 0, f"E2: inert q={q} never divides 2 - {j}^2")
            c_j = orbit_density_I2(2, q * q) if j == 0 else orbit_density_I2(rem, q)
            if c_j < min_c:
                min_c = c_j
        if q == 3:
            check(min_c == Fraction(1, 3), "E2: q=3 min_c across j=0,1,2 is 1/3 (j=0: 2/9 gives c=1/3, j=1,2: c=1/2)")
            check(orbit_density_I2(1, 3) == Fraction(1, 2) and orbit_density_I2(2, 3) == Fraction(1, 2),
                  "E2: q=3 j=1,2 give c=1/2 with w_pm(3)=2 -> const 1/sqrt(2)")
    for q, j_bad in ((7, 3), (17, 6), (23, 5)):  # split primes: (2/q) = +1
        check(q % 8 in (1, 7), f"E2: {q} split in Q(sqrt(2))")
        check((2 - j_bad * j_bad) % q == 0, f"E2: split q={q} divides 2 - {j_bad}^2 (forcing fails!)")

    # 3. Exact Countermodels A, B, C, D at N = 512 (exact integer arithmetic!)
    N = 512
    # Helper: exact bits of Fraction(num, den) for non-dyadic or rational (assuming 0 <= num < den)
    def bits_of_frac_int(num, den, N_bits):
        # Compute floor(2^N * num / den)
        A = (num << N_bits) // den
        return [(A >> (N_bits - 1 - i)) & 1 for i in range(N_bits)]

    # Countermodel A: Lambda = sum_{k>=1} 2^{-2^k}; x = 1 + 3*Lambda (fract = 3*Lambda), y = x/3 = 1/3 + Lambda
    lam_num = sum(1 << (N - (1 << k)) for k in range(1, 10) if (1 << k) <= N)
    # Scale by 2^N: x_A_fract = 3 * lam_num / 2^N (plus tail < 3 * 2^{-512} < 2^{-509}; use M=500 safe bits!)
    M_safe = 500
    xA_bits = [((3 * lam_num) >> (N - 1 - i)) & 1 for i in range(M_safe)]
    # y_A = 1/3 + Lambda: floor(2^M * (1/3 + Lambda)) = ((1<<M) + 3*(lam_num >> (N-M))) // 3
    yA_int = ((1 << M_safe) + 3 * (lam_num >> (N - M_safe))) // 3
    yA_bits = [(yA_int >> (M_safe - 1 - i)) & 1 for i in range(M_safe)]
    sig_xA = sigma1_exact_from_bits(xA_bits)
    sig_yA = sigma1_exact_from_bits(yA_bits)
    check(sig_xA <= 16 and sig_yA >= 230, f"E2 Countermodel A: sig(xA)={sig_xA}, sig(xA/3)={sig_yA}")
    stats["cmA"] = (M_safe, sig_xA, sig_yA)

    # Countermodel B: y_B = sum_{k>=1} 2^{-k^2} (already NAF!), x_B = 3*y_B
    yB_bits = [1 if (math.isqrt(i) * math.isqrt(i) == i) else 0 for i in range(1, M_safe + 1)]
    yB_int = 0
    for b in yB_bits:
        yB_int = (yB_int << 1) | b
    xB_int = 3 * yB_int
    xB_bits = [(xB_int >> (M_safe - 1 - i)) & 1 for i in range(M_safe)]
    sig_yB = sigma1_exact_from_bits(yB_bits)
    sig_xB = sigma1_exact_from_bits(xB_bits)
    # Minor 1: exact N=1 exception (sigma_1(y_B; 1) = 0) and exact identity sigma_1(y_B; N) = floor(sqrt(N)) for 2 <= N <= 500
    check(sigma1_exact_from_bits(yB_bits[:1]) == 0, "E2 Countermodel B Minor 1: sigma_1(y_B; 1) == 0")
    v0_b, v1_b = 0, 0
    for idx_b, d_b in enumerate(yB_bits, start=1):
        if d_b == 0:
            v0_b, v1_b = v0_b, min(v0_b, v1_b) + 1
        else:
            v0_b, v1_b = min(v0_b, v1_b) + 1, v1_b
        cur_sig = min(v0_b, v1_b)
        if idx_b == 1:
            check(cur_sig == 0, "E2 Countermodel B incremental DP at N=1 gives 0")
        else:
            check(cur_sig == math.isqrt(idx_b),
                  f"E2 Countermodel B: sigma_1(y_B; {idx_b}) == isqrt({idx_b}) (got {cur_sig})")
    check(sig_yB == math.isqrt(M_safe), f"E2 Countermodel B: sig(yB) == isqrt({M_safe}) == {math.isqrt(M_safe)} (got {sig_yB})")
    check(sig_xB <= 2 * math.isqrt(M_safe), f"E2 Countermodel B: sig(3*yB) = {sig_xB}")
    stats["cmB"] = (M_safe, sig_xB, sig_yB)

    # Countermodel C: S_k = 2^{k+1} (even!), x_C = sum_{m>=0} (2^{-S_{2m+1}} - 2^{-S_{2m+2}})
    # Specifically S_0 = 2, S_1 = 4, S_2 = 8, S_3 = 16, S_4 = 32, S_5 = 64, S_6 = 128, S_7 = 256, S_8 = 512, S_9 = 1024!
    # Compute exact rational prefix up to S_9 = 1024, then extract first M_safe = 500 bits of x_C and y_C - j/3 (j=0,1,2)!
    N_C = 1024
    # x_C = sum_{m=0}^4 (2^{-S_{2m+1}} - 2^{-S_{2m+2}}) with S_1=4, S_2=8, S_3=16, S_4=32, S_5=64, S_6=128, S_7=256, S_8=512
    # Add tiny irrational-like tail bit at 2^{-1024} (or keep exact non-dyadic y_C = x_C / 3 + 2^{-1024}/3)
    xC_num = 0
    for m in range(4):
        s_odd = 1 << (2 * m + 2)   # 4, 16, 64, 256
        s_even = 1 << (2 * m + 3)  # 8, 32, 128, 512
        xC_num += (1 << (N_C - s_odd)) - (1 << (N_C - s_even))
    xC_num += 1  # tiny perturbation at 2^{-1024} so xC, yC are well inside (0,1)
    # xC_bits on first M_safe = 500 bits:
    xC_bits = [(xC_num >> (N_C - 1 - i)) & 1 for i in range(M_safe)]
    sig_xC = sigma1_exact_from_bits(xC_bits)
    check(sig_xC <= 9, f"E2 Countermodel C: sig(xC; {M_safe}) <= 9 (got {sig_xC})")
    # Check ALL THREE translates y_C - j/3 (mod 1) for j in {0, 1, 2}!
    yC_sigs = []
    for j in range(3):
        # yC - j/3 mod 1 = (xC_num - j * 2^N_C) / (3 * 2^N_C) mod 1
        den_C = 3 << N_C
        num_j = (xC_num - (j << N_C)) % den_C
        bits_j = bits_of_frac_int(num_j, den_C, M_safe)
        yC_sigs.append(sigma1_exact_from_bits(bits_j))
    check(min(yC_sigs) >= 70, f"E2 Countermodel C: ALL 3 translates have high sigma_1: {yC_sigs}")
    stats["cmC"] = (M_safe, sig_xC, yC_sigs)

    # Major 2 exact sorted-orbit discrepancy gap enclosure for x_C at N = 2^L (L = 8..13):
    # Each exact bit d_k (k >= 1) of x_C is 1 iff k >= 5 and (k - 1).bit_length() is odd.
    # For precision B = N//2 + 32, each u_n = {2^n x_C} lies strictly in (W_n/2^B, (W_n+1)/2^B),
    # enclosing N*(1 - D_N(x_C; 2)) within +/- N / 2^B using pure integer arithmetic.
    cmC_gap_brackets = {}
    expected_xC_gaps = [
        (8, 40, 41),
        (9, 51, 52),
        (10, 64, 65),
        (11, 79, 80),
        (12, 95, 96),
        (13, 112, 113),
    ]
    for L_gap, exp_lo, exp_hi in expected_xC_gaps:
        N_g = 1 << L_gap
        B_g = (N_g >> 1) + 32
        bits_g = [0] + [1 if (k >= 5 and ((k - 1).bit_length() & 1) == 1) else 0
                        for k in range(1, N_g + B_g + 1)]
        if N_g == 512:
            check(bits_g[1:M_safe + 1] == xC_bits,
                  "E2 Countermodel C: exact bit rule matches xC_bits prefix")
        mask_g = (1 << B_g) - 1
        w_cur = 0
        for j_g in range(1, B_g + 1):
            w_cur = (w_cur << 1) | bits_g[j_g]
        pts_g = [w_cur]
        for n_g in range(1, N_g):
            w_cur = ((w_cur << 1) & mask_g) | bits_g[n_g + B_g]
            pts_g.append(w_cur)
        pts_g.sort()
        scale_g = 1 << B_g
        sup_g = 0
        inf_g = 0
        for i_g, t_g in enumerate(pts_g):
            hi_g = (i_g + 1) * scale_g - N_g * t_g
            lo_g = i_g * scale_g - N_g * t_g
            if hi_g > sup_g:
                sup_g = hi_g
            if lo_g < inf_g:
                inf_g = lo_g
        gap_num = N_g * scale_g - (sup_g - inf_g)
        check(exp_lo * scale_g < gap_num - N_g and gap_num + N_g < exp_hi * scale_g,
              f"E2 Countermodel C Major 2: {exp_lo} < N(1-D_N) < {exp_hi} at N={N_g}")
        # Verify proved explicit upper bound N*(1 - D_N) <= (L - 1)^2 + 2 and explicit lower bound
        ub_g = (L_gap - 1) * (L_gap - 1) + 2
        h_g = L_gap >> 1
        ceil_log2_h = (h_g - 1).bit_length()
        lb_g = min(N_g // 10, N_g >> (h_g + 1), h_g * (L_gap - ceil_log2_h))
        check(lb_g * scale_g <= gap_num - N_g and gap_num + N_g <= ub_g * scale_g,
              f"E2 Countermodel C Major 2: proved bounds {lb_g} <= N(1-D_N) <= {ub_g} at N={N_g}")
        cmC_gap_brackets[N_g] = (exp_lo, exp_hi)
    stats["cmC_gap"] = cmC_gap_brackets

    # Countermodel D: joint Q = 15 = lcm(3, 5), ord_15(2) = 4; S_k = 4 * 2^k (8, 16, 32, 64, 128, 256, 512)
    xD_num = 0
    for m in range(3):
        s_odd = 4 << (2 * m + 1)   # 8, 32, 128
        s_even = 4 << (2 * m + 2)  # 16, 64, 256
        xD_num += (1 << (N_C - s_odd)) - (1 << (N_C - s_even))
    xD_num += (1 << (N_C - 512)) + 1
    xD_bits = [(xD_num >> (N_C - 1 - i)) & 1 for i in range(M_safe)]
    sig_xD = sigma1_exact_from_bits(xD_bits)
    check(sig_xD <= 8, f"E2 Countermodel D: sig(xD; {M_safe}) <= 8 (got {sig_xD})")
    yD_q3_sigs = []
    for j in range(3):
        den_3 = 3 << N_C
        num_j = (xD_num - (j << N_C)) % den_3
        yD_q3_sigs.append(sigma1_exact_from_bits(bits_of_frac_int(num_j, den_3, M_safe)))
    yD_q5_sigs = []
    for j in range(5):
        den_5 = 5 << N_C
        num_j = (xD_num - (j << N_C)) % den_5
        yD_q5_sigs.append(sigma1_exact_from_bits(bits_of_frac_int(num_j, den_5, M_safe)))
    check(min(yD_q3_sigs) >= 50 and min(yD_q5_sigs) >= 50,
          f"E2 Countermodel D: ALL q=3 ({yD_q3_sigs}) and q=5 ({yD_q5_sigs}) translates high!")
    stats["cmD"] = (M_safe, sig_xD, min(yD_q3_sigs), min(yD_q5_sigs))

    # 4. Exact verification of Theorem E2.4: sigma_1(x; N) / B_q - 1 <= sigma_1^pw(Gamma_q; y, N) <= sigma_1(x; N)
    # Compute exact sigma_1^pw by DP over partitions 0 = a_0 < a_1 < ... < a_m = N_dp for N_dp = 48!
    def exact_sigma1_pw(y_frac_fn, q_mod, N_dp):
        # y_frac_fn(a, L, j) returns first L fractional bits of {2^a y} - j/q (mod 1)
        # DP[n] = min over partitions of [0, n) of (m - 1) + sum sigma_1(...)
        INF = 10 ** 9
        dp = [INF] * (N_dp + 1)
        dp[0] = -1  # first block adds +1 -> 0 switches!
        for a in range(N_dp):
            if dp[a] >= INF:
                continue
            # Precompute carry states incrementally for each j in 0..q-1 starting at a
            for j in range(q_mod):
                bits_all = y_frac_fn(a, N_dp - a, j)
                v0, v1 = 0, 0
                for idx, d in enumerate(bits_all):
                    if d == 0:
                        v0, v1 = v0, min(v0, v1) + 1
                    else:
                        v0, v1 = min(v0, v1) + 1, v1
                    cost = dp[a] + 1 + min(v0, v1)
                    if cost < dp[a + idx + 1]:
                        dp[a + idx + 1] = cost
        return dp[N_dp]

    N_dp = 48
    for q_mod in (3, 5):
        h_q = (q_mod - 1).bit_length()
        B_q = max(naf_weight(q_mod), 2 + (h_q + 1) // 2)
        if q_mod == 3:
            check(B_q == 3, f"E2: B_3 == 3 (got {B_q})")
        if q_mod == 5:
            check(B_q == 4, f"E2: B_5 == 4 (got {B_q})")

        # Test on x = sqrt(2), y = sqrt(2)/q_mod
        x_bits = bits_of_rat_sqrt(1, 1, 2, N_dp)
        sig_x = sigma1_exact_from_bits(x_bits)

        def y_sqrt2_fn(a, L, j, qm=q_mod):
            # {2^a sqrt(2) / qm} - j/qm = ((2^a / qm)*sqrt(2) - j/qm) mod 1
            return bits_of_affine_sqrt(-j, qm, 1 << a, qm, 2, L)

        sig_pw = exact_sigma1_pw(y_sqrt2_fn, q_mod, N_dp)
        check(sig_x <= B_q * (sig_pw + 1) and sig_pw <= sig_x,
              f"E2 Thm E2.4 on sqrt(2), q={q_mod}: sig_x={sig_x}, sig_pw={sig_pw}, B_q={B_q}")

        # Test on Countermodel C (for q_mod = 3)
        if q_mod == 3:
            sig_xC_48 = sigma1_exact_from_bits(xC_bits[:N_dp])

            def y_cmC_fn(a, L, j):
                den_C = 3 << N_C
                num_aj = ((xC_num << a) - (j << N_C)) % den_C
                return bits_of_frac_int(num_aj, den_C, L)

            sig_pw_C = exact_sigma1_pw(y_cmC_fn, 3, N_dp)
            check(sig_xC_48 <= B_q * (sig_pw_C + 1) and sig_pw_C <= sig_xC_48,
                  f"E2 Thm E2.4 on Countermodel C: sig_x={sig_xC_48}, sig_pw={sig_pw_C}")
            stats["e22_sqrt2_q3"] = (N_dp, sig_x, sig_pw, B_q)
            stats["e22_cmC_q3"] = (N_dp, sig_xC_48, sig_pw_C)

    return stats


# ===========================================================================
# E3: Pell-Ostrowski, Zeckendorf, and Period-2 sqrt(3) Doubling Dynamics
# ===========================================================================

def verify_e3():
    stats = {}
    C7 = {(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 0), (0, 1), (1, -1)}

    # --- 1. Pell-Ostrowski (sqrt(2)): exact 12-state transducer + (9, 6) bimachine ---
    start = (0, 0, 0, 0)
    edges = {}
    q = deque([start])
    seen = {start}
    while q:
        st = q.popleft()
        u, v, pc2, pd2 = st
        edges[st] = []
        for c in (0,) if pc2 else (0, 1, 2):
            for d in (0,) if pd2 else (0, 1, 2):
                u2 = 2 * u + v + 2 * c - d
                v2 = u
                if (u2, v2) in C7:
                    nxt = (u2, v2, 1 if c == 2 else 0, 1 if d == 2 else 0)
                    edges[st].append((c, d, nxt))
                    if nxt not in seen:
                        seen.add(nxt)
                        q.append(nxt)
    final_edges = {}
    for st in seen:
        u, v, pc2, pd2 = st
        fe = []
        for c1 in (0,) if pc2 else (0, 1):
            for d1 in (0,) if pd2 else (0, 1):
                if 2 * u + v + 2 * c1 - d1 == 0:
                    fe.append((c1, d1))
        if fe:
            final_edges[st] = fe
    rev = {st: [] for st in seen}
    for st, el in edges.items():
        for c, d, nxt in el:
            rev[nxt].append(st)
    coreach = set(final_edges.keys())
    q = deque(coreach)
    while q:
        st = q.popleft()
        for prev in rev[st]:
            if prev not in coreach:
                coreach.add(prev)
                q.append(prev)
    interior_edge_count = sum(1 for st in coreach for (c, d, nxt) in edges[st] if nxt in coreach)
    check(len(coreach) == 12, f"E3 Pell: 12 trimmed states (got {len(coreach)})")
    check(interior_edge_count == 25, f"E3 Pell: 25 interior edges (got {interior_edge_count})")
    check(len(final_edges) == 8, f"E3 Pell: 8 final-accepting states (got {len(final_edges)})")
    check({(u, v) for (u, v, _, _) in coreach} == C7, "E3 Pell: exact 7 carry pairs C7")

    # Bimachine DFA construction (A_L MSB->LSB, A_R LSB->MSB)
    L_start = frozenset([start])
    L_seen = {L_start}
    q = deque([L_start])
    while q:
        S = q.popleft()
        for c in (0, 1, 2):
            S2 = frozenset(nxt for st in S for (cc, d, nxt) in edges[st] if cc == c and nxt in coreach)
            if S2 and S2 not in L_seen:
                L_seen.add(S2)
                q.append(S2)
    R_starts = set()
    for c1 in (0, 1):
        R1 = frozenset(st for st, fe in final_edges.items() if any(cc == c1 for cc, dd in fe))
        if R1:
            R_starts.add(R1)
    R_seen = set(R_starts)
    q = deque(R_starts)
    while q:
        R = q.popleft()
        for c in (0, 1, 2):
            R2 = frozenset(st for st in coreach if any(cc == c and nxt in R for (cc, d, nxt) in edges[st]))
            if R2 and R2 not in R_seen:
                R_seen.add(R2)
                q.append(R2)
    check(len(L_seen) == 9 and len(R_seen) == 6, f"E3 Pell bimachine: (9, 6) states (got {len(L_seen)}, {len(R_seen)})")
    active_triples = 0
    for S in L_seen:
        for c in (0, 1, 2):
            for R in R_seen:
                ds = {d for st in S for (cc, d, nxt) in edges[st] if cc == c and nxt in R}
                if ds:
                    check(len(ds) == 1, f"E3 Pell bimachine determinism at c={c}")
                    active_triples += 1
    check(active_triples == 98, f"E3 Pell bimachine: 98 active triples (got {active_triples})")
    # Also check determinism at final position j=1 from (S_L, c1):
    for S in L_seen:
        for c1 in (0, 1):
            d1s = {d1 for st in S if st in final_edges for (cc, d1) in final_edges[st] if cc == c1}
            if d1s:
                check(len(d1s) == 1, f"E3 Pell bimachine final j=1 determinism at c1={c1}")

    # Pell numbers & encoding
    P = [0, 1]
    H = [1, 3]
    for _ in range(300):
        P.append(2 * P[-1] + P[-2])
        H.append(2 * H[-1] + H[-2])

    def pell_encode(M):
        if M == 0:
            return [0]
        L = 1
        while P[L + 1] <= M:
            L += 1
        c = [0] * L
        rem = M
        for j in range(L, 0, -1):
            dig = rem // P[j]
            c[j - 1] = dig
            rem -= dig * P[j]
        assert rem == 0
        return c

    # Verify transducer acceptance on ALL 1 <= M <= 3000 AND 2^n (0 <= n <= 200)
    def run_pell_transducer_accepts(c_vec, d_vec):
        L = max(len(c_vec), len(d_vec))
        cv = c_vec + [0] * (L - len(c_vec))
        dv = d_vec + [0] * (L - len(d_vec))
        st = start
        for j in range(L, 1, -1):
            cj, dj = cv[j - 1], dv[j - 1]
            nxts = [nxt for (cc, dd, nxt) in edges[st] if cc == cj and dd == dj and nxt in coreach]
            if not nxts:
                return False
            st = nxts[0]
        return (cv[0], dv[0]) in final_edges.get(st, [])

    # Verify transducer uniqueness (exact graph simulation) on 1 <= M <= 300!
    for M in range(1, 301):
        c = pell_encode(M)
        d = pell_encode(2 * M)
        L = max(len(c), len(d))
        cv = c + [0] * (L - len(c))
        # Find ALL accepted outputs d_cand of length L on input cv
        cur_paths = [(start, [])]
        for j in range(L, 1, -1):
            cj = cv[j - 1]
            nxt_paths = []
            for st, acc in cur_paths:
                for (cc, dd, nxt) in edges[st]:
                    if cc == cj and nxt in coreach:
                        nxt_paths.append((nxt, acc + [dd]))
            cur_paths = nxt_paths
        sols = []
        for st, acc in cur_paths:
            for (c1, d1) in final_edges.get(st, []):
                if c1 == cv[0]:
                    sols.append(list(reversed(acc + [d1])))
        check(len(sols) == 1 and sols[0] == d + [0] * (L - len(d)),
              f"E3 Pell transducer unique output at M={M}")

    # Verify acceptance + k_Pell(M) -> k_Pell(2M) evolution law + Audit 3 k=1 interval on 1 <= M <= 3000!
    lo_k1 = (Fraction(3), Fraction(-2))   # 3 - 2*sqrt(2)
    hi_k1 = (Fraction(2), Fraction(-1))   # 2 - sqrt(2)
    k1_targets = set()
    max_dwell_pell = 0
    for M in range(1, 3001):
        c = pell_encode(M)
        d = pell_encode(2 * M)
        check(run_pell_transducer_accepts(c, d), f"E3 Pell transducer accepts M={M}")
        k1 = next(i for i, x in enumerate(c) if x) + 1
        k2 = next(i for i, x in enumerate(d) if x) + 1
        ck = c[k1 - 1]
        if k1 == 1:
            k1_targets.add(k2)
        elif k1 == 2:
            if ck == 2:
                check(k2 == 1, f"E3 Pell: k=2, c_2=2 => k'=1 at M={M}")
            else:
                check(k2 in (1, 2), f"E3 Pell: k=2, c_2=1 => k' in {{1,2}} at M={M}")
        else:
            if ck == 2:
                check(k2 == k1 - 2, f"E3 Pell: k={k1}, c_k=2 => k'={k1-2} at M={M}")
            else:
                check(k2 in (k1 - 2, k1), f"E3 Pell: k={k1}, c_k=1 => k' in {{{k1-2},{k1}}} at M={M}")
        # Audit 3 exact interval equivalence: k_Pell(M) == 1 iff 3 - 2*sqrt(2) < {M*sqrt(2)} < 2 - sqrt(2)
        fr = quad_fract_mul(M, 2)
        in_int = quad_gt(fr, lo_k1, 2) and quad_lt(fr, hi_k1, 2)
        check((k1 == 1) == in_int, f"E3 Audit 3 interval equivalence at M={M}")
        # Dwell check for k1 >= 2
        if k1 >= 2:
            run = 1
            curM = 2 * M
            while next(i for i, x in enumerate(pell_encode(curM)) if x) + 1 == k1:
                run += 1
                curM *= 2
            check(run <= 3, f"E3 Pell: max dwell <= 3 at M={M} (got {run})")
            if run > max_dwell_pell:
                max_dwell_pell = run
    check(max_dwell_pell == 3, f"E3 Pell: max dwell == 3 attained (got {max_dwell_pell})")

    # Verify constructive unbounded upward jumps from k=1 to arbitrary even 2m and odd 2m+1!
    for m in range(1, 10):
        # Even jump 1 -> 2m: M = P_{2m} // 2
        check(P[2 * m] % 2 == 0, f"E3 Pell: P_{2*m} even")
        M_ev = P[2 * m] // 2
        c_ev = pell_encode(M_ev)
        check(c_ev[0] == 1, f"E3 Pell: k_Pell(P_{2*m}/2) == 1")
        k_2ev = next(i for i, x in enumerate(pell_encode(2 * M_ev)) if x) + 1
        check(k_2ev == 2 * m, f"E3 Pell: jump 1 -> {2*m}")
        # Odd jump 1 -> 2m+1: M = P_{2m+1} + P_{2m+2} // 2 = P_1 + P_3 + ... + P_{2m-1} + 2*P_{2m+1}
        check(P[2 * m + 2] % 2 == 0, f"E3 Pell: P_{2*m+2} even")
        M_od = P[2 * m + 1] + (P[2 * m + 2] // 2)
        check(M_od == sum(P[2 * i - 1] for i in range(1, m + 1)) + 2 * P[2 * m + 1],
              f"E3 Pell: M_od explicit sum m={m}")
        check(pell_encode(M_od)[0] == 1, f"E3 Pell: k_Pell(P_{2*m+1}+P_{2*m+2}/2) == 1")
        k_2od = next(i for i, x in enumerate(pell_encode(2 * M_od)) if x) + 1
        check(k_2od == 2 * m + 1, f"E3 Pell: jump 1 -> {2*m+1}")
    # Highlight m=2: M_od = P_1 + P_3 + 2*P_5 = 64 = 2^6 => 2^7 = 128 = 2*P_5 + P_6 jumps k_Pell from 1 to 5!
    check(P[1] + P[3] + 2 * P[5] == 64 and 2 * P[5] + P[6] == 128, "E3 Pell: 2^6=64 -> 2^7=128 jump 1 -> 5")

    # Verify both non-sequentiality witnesses (MSB->LSB and LSB->MSB) for m = 2..12!
    for m in range(2, 13):
        # MSB->LSB non-sequentiality: M_A = sum_{i=1}^m P_{2i}, M_B = M_A + P_{2m}
        M_A = sum(P[2 * i] for i in range(1, m + 1))
        M_B = M_A + P[2 * m]
        cA, cB = pell_encode(M_A), pell_encode(M_B)
        check(cA[:2 * m - 1] == cB[:2 * m - 1], f"E3 non-seq LSB agree m={m}")
        check(pell_encode(2 * M_A)[0] == 0 and pell_encode(2 * M_B)[0] == 1,
              f"E3 non-seq d_1 differs (0 vs 1) m={m}")
        # LSB->MSB non-sequentiality: N_A = sum_{i=2}^m P_{2i-1}, N_B = P_1 + N_A
        N_A = sum(P[2 * i - 1] for i in range(2, m + 1))
        N_B = 1 + N_A
        cNA, cNB = pell_encode(N_A), pell_encode(N_B)
        check(cNA[1:] == cNB[1:], f"E3 non-seq MSB agree m={m}")
        dNA, dNB = pell_encode(2 * N_A), pell_encode(2 * N_B)
        check(len(dNA) == 2 * m - 1 and len(dNB) == 2 * m and dNB[2 * m - 1] == 1,
              f"E3 non-seq top digit differs m={m}")

    # Verify Audit 3 one-step k_Pell=1 transition hit + transducer + parity on 2^n (0 <= n <= 250)
    k1_same = 0
    k1_next = 0
    for n in range(251):
        M = 1 << n
        c = pell_encode(M)
        d = pell_encode(2 * M)
        check(run_pell_transducer_accepts(c, d), f"E3 Pell transducer at 2^{n}")
        k_cur = next(i for i, x in enumerate(c) if x) + 1
        k_nxt = next(i for i, x in enumerate(d) if x) + 1
        if n >= 1:
            bit_true = quad_floor_mul(M, 2) & 1
            bit_pred = (sum(c) + (1 if k_cur % 2 == 0 else 0)) & 1
            check(bit_true == bit_pred, f"E3 Pell parity at 2^{n}")
        fr = quad_fract_mul(M, 2)
        if quad_gt(fr, (Fraction(1, 4), Fraction(0)), 2) and quad_lt(fr, (Fraction(3, 4), Fraction(0)), 2):
            check(k_cur <= 2, f"E3 Pell same-shift cutoff <= 2 at n={n}")
            check(k_cur == 1 or k_nxt == 1, f"E3 Audit 3 one-step k_Pell=1 at n={n}")
            if k_cur == 1:
                k1_same += 1
            else:
                k1_next += 1
    check(k1_same > 0 and k1_next > 0, f"E3 Audit 3 both branches hit ({k1_same}, {k1_next})")
    # Exact quadratic inequality for dwell <= 3: 4 < delta^2 < 8 and 4*delta^{-3} < delta^{-1} < 8*delta^{-3}
    delta2 = (Fraction(3), Fraction(2))  # (1+sqrt(2))^2 = 3 + 2*sqrt(2)
    check(quad_gt(delta2, (Fraction(4), Fraction(0)), 2) and quad_lt(delta2, (Fraction(8), Fraction(0)), 2),
          "E3 Pell: 4 < delta^2 < 8")
    inv_d1 = (Fraction(-1), Fraction(1))  # sqrt(2) - 1
    inv_d3 = qpow(inv_d1, 3, 2)           # 5*sqrt(2) - 7
    check(quad_lt((4 * inv_d3[0], 4 * inv_d3[1]), inv_d1, 2)
          and quad_gt((8 * inv_d3[0], 8 * inv_d3[1]), inv_d1, 2),
          "E3 Pell: 4*delta^-3 < delta^-1 < 8*delta^-3")

    # --- 2. Zeckendorf (phi): 7-carry / 12-state / 18-edge transducer + bimachine + sharper k_Zeck=2 ---
    z_start = (0, 0, 0, 0)
    z_edges = {}
    q = deque([z_start])
    z_seen = {z_start}
    while q:
        st = q.popleft()
        u, v, pc1, pd1 = st
        z_edges[st] = []
        for c in (0,) if pc1 else (0, 1):
            for d in (0,) if pd1 else (0, 1):
                u2 = u + v + 2 * c - d
                v2 = u
                if (u2, v2) in C7:
                    nxt = (u2, v2, c, d)
                    z_edges[st].append((c, d, nxt))
                    if nxt not in z_seen:
                        z_seen.add(nxt)
                        q.append(nxt)
    z_acc = {st for st in z_seen if st[0] + st[1] == 0}
    z_rev = {st: [] for st in z_seen}
    for st, el in z_edges.items():
        for c, d, nxt in el:
            z_rev[nxt].append(st)
    z_coreach = set(z_acc)
    q = deque(z_coreach)
    while q:
        st = q.popleft()
        for prev in z_rev[st]:
            if prev not in z_coreach:
                z_coreach.add(prev)
                q.append(prev)
    z_edge_cnt = sum(1 for st in z_coreach for (c, d, nxt) in z_edges[st] if nxt in z_coreach)
    check(len(z_coreach) == 12 and z_edge_cnt == 18 and len(z_acc & z_coreach) == 5,
          f"E3 Zeckendorf: (12 states, 18 edges, 5 acc) got ({len(z_coreach)}, {z_edge_cnt}, {len(z_acc & z_coreach)})")
    check({(u, v) for (u, v, _, _) in z_coreach} == C7, "E3 Zeckendorf: exact 7 carry pairs C7")
    # Bimachine for Zeckendorf
    zL_start = frozenset([z_start])
    zL_seen = {zL_start}
    q = deque([zL_start])
    while q:
        S = q.popleft()
        for c in (0, 1):
            S2 = frozenset(nxt for st in S for (cc, d, nxt) in z_edges[st] if cc == c and nxt in z_coreach)
            if S2 and S2 not in zL_seen:
                zL_seen.add(S2)
                q.append(S2)
    zR_start = frozenset(z_acc & z_coreach)
    zR_seen = {zR_start}
    q = deque([zR_start])
    while q:
        R = q.popleft()
        for c in (0, 1):
            R2 = frozenset(st for st in z_coreach if any(cc == c and nxt in R for (cc, d, nxt) in z_edges[st]))
            if R2 and R2 not in zR_seen:
                zR_seen.add(R2)
                q.append(R2)
    z_triples = 0
    for S in zL_seen:
        for c in (0, 1):
            for R in zR_seen:
                ds = {d for st in S for (cc, d, nxt) in z_edges[st] if cc == c and nxt in R}
                if ds:
                    check(len(ds) == 1, "E3 Zeckendorf bimachine determinism")
                    z_triples += 1
    stats["zeck_bimachine"] = (len(zL_seen), len(zR_seen), z_triples)

    F = [0, 1]
    for _ in range(320):
        F.append(F[-1] + F[-2])

    def zeck_encode(M):
        if M == 0:
            return [0]
        L = 2
        while F[L + 1] <= M:
            L += 1
        c = [0] * (L - 1)
        rem = M
        for j in range(L, 1, -1):
            if rem >= F[j]:
                c[j - 2] = 1
                rem -= F[j]
        assert rem == 0
        return c

    # Exact phi = (1 + sqrt(5))/2; phi^{-2} = (3 - sqrt(5))/2; 2*phi^{-2} = 3 - sqrt(5)
    lo_phi = (Fraction(3, 2), Fraction(-1, 2))
    hi_phi = (Fraction(3), Fraction(-1))
    for M in range(1, 2001):
        c = zeck_encode(M)
        d = zeck_encode(2 * M)
        L = max(len(c), len(d))
        cv = c + [0] * (L - len(c))
        dv = d + [0] * (L - len(d))
        st = z_start
        for idx in range(L - 1, -1, -1):
            nxts = [nxt for (cc, dd, nxt) in z_edges[st] if cc == cv[idx] and dd == dv[idx] and nxt in z_coreach]
            check(len(nxts) == 1, f"E3 Zeckendorf step M={M}")
            st = nxts[0]
        check(st in z_acc, f"E3 Zeckendorf accept M={M}")
        k1 = next(i for i, x in enumerate(c) if x) + 2
        k2 = next(i for i, x in enumerate(d) if x) + 2
        if k1 == 3:
            check(k2 in (2, 3), f"E3 Zeckendorf k=3 -> {{2,3}} M={M}")
        elif k1 >= 4:
            check(k2 in (k1 - 2, k1), f"E3 Zeckendorf k>=4 -> {{k-2,k}} M={M}")
        # Exact {M*phi} = (M/2 - floor(M*phi)) + (M/2)*sqrt(5)
        fl_phi = (M + math.isqrt(5 * M * M)) // 2
        fr_phi = (Fraction(M, 2) - fl_phi, Fraction(M, 2))
        in_k2 = quad_gt(fr_phi, lo_phi, 5) and quad_lt(fr_phi, hi_phi, 5)
        check((k1 == 2) == in_k2, f"E3 phi sharper k_Zeck=2 interval equivalence at M={M}")

    for n in range(1, 201):
        M = 1 << n
        c = zeck_encode(M)
        d = zeck_encode(2 * M)
        k1 = next(i for i, x in enumerate(c) if x) + 2
        k2 = next(i for i, x in enumerate(d) if x) + 2
        fl_phi = (M + math.isqrt(5 * M * M)) // 2
        bit_true = fl_phi & 1
        bit_pred = (sum(1 for i, x in enumerate(c) if x and (i + 2) % 3 != 2) + (1 if k1 % 2 == 0 else 0)) & 1
        check(bit_true == bit_pred, f"E3 phi parity formula at 2^{n}")
        fr_phi = (Fraction(M, 2) - fl_phi, Fraction(M, 2))
        if quad_gt(fr_phi, (Fraction(1, 4), Fraction(0)), 5) and quad_lt(fr_phi, (Fraction(3, 4), Fraction(0)), 5):
            check(k1 <= 3, f"E3 phi same-shift cutoff <= 3 at n={n}")
            check(k1 == 2 or k2 == 2, f"E3 phi one-step k_Zeck=2 at n={n}")

    # --- 3. Period-2 Ostrowski (sqrt(3)): 24-state transducer + sharper k_{sqrt(3)}=1 ---
    # State = (parity_of_j_to_read, u, v, pcmax, pdmax) where parity in {0, 1}:
    # j odd => a_{j+1} = 2 (digits in {0,1,2}), j even => a_{j+1} = 1 (digits in {0,1}).
    # Transition at j reads (c_j, d_j) with a_next = 2 if parity==1 else 1, updates (u', v') = (a_next*u + v + 2c - d, u)
    # and switches parity -> 1 - parity! Acceptance occurs after reading j=1 (so after parity==1 step, at parity==0 state with u+v==0!).
    s3_starts = {(0, 0, 0, 0, 0), (1, 0, 0, 0, 0)}
    s3_edges = {}
    q = deque(s3_starts)
    s3_seen = set(s3_starts)
    while q:
        st = q.popleft()
        par, u, v, pcm, pdm = st
        a_next = 2 if par == 1 else 1
        s3_edges[st] = []
        c_dom = (0,) if pcm else tuple(range(a_next + 1))
        d_dom = (0,) if pdm else tuple(range(a_next + 1))
        for c in c_dom:
            for d in d_dom:
                u2 = a_next * u + v + 2 * c - d
                v2 = u
                if (u2, v2) in C7:
                    nxt = (1 - par, u2, v2, 1 if c == a_next else 0, 1 if d == a_next else 0)
                    s3_edges[st].append((c, d, nxt))
                    if nxt not in s3_seen:
                        s3_seen.add(nxt)
                        q.append(nxt)
    s3_acc = {st for st in s3_seen if st[0] == 0 and st[1] + st[2] == 0}
    s3_rev = {st: [] for st in s3_seen}
    for st, el in s3_edges.items():
        for c, d, nxt in el:
            s3_rev[nxt].append(st)
    s3_coreach = set(s3_acc)
    q = deque(s3_coreach)
    while q:
        st = q.popleft()
        for prev in s3_rev[st]:
            if prev not in s3_coreach:
                s3_coreach.add(prev)
                q.append(prev)
    s3_even_st = {st for st in s3_coreach if st[0] == 0}
    s3_odd_st = {st for st in s3_coreach if st[0] == 1}
    s3_edge_cnt = sum(1 for st in s3_coreach for (c, d, nxt) in s3_edges[st] if nxt in s3_coreach)
    check(len(s3_even_st) == 12 and len(s3_odd_st) == 12 and len(s3_coreach) == 24,
          f"E3 sqrt(3): 12+12=24 states (got {len(s3_even_st)}+{len(s3_odd_st)})")
    check({(st[1], st[2]) for st in s3_even_st} == C7 and {(st[1], st[2]) for st in s3_odd_st} == C7,
          "E3 sqrt(3): exact 7 carry pairs C7 at both parities")
    stats["s3_transducer"] = (len(s3_coreach), s3_edge_cnt, len(s3_acc & s3_coreach))

    a3 = [1 if i % 2 == 0 else 2 for i in range(360)]
    p3 = [0, 1]
    q3 = [1, 1]
    for k in range(1, 350):
        p3.append(a3[k] * p3[-1] + p3[-2])
        q3.append(a3[k] * q3[-1] + q3[-2])

    def s3_encode(M):
        if M == 0:
            return [0]
        L = 1
        while q3[L + 1] <= M:
            L += 1
        c = [0] * (L + 1)
        rem = M
        for j in range(L, 0, -1):
            dig = rem // q3[j]
            c[j] = dig
            rem -= dig * q3[j]
        assert rem == 0 and c[0] == 0
        return c

    # Exact {M*sqrt(3)} interval for k_{sqrt(3)}(M) == 1: (2 - sqrt(3), 6 - 3*sqrt(3))
    lo_s3 = (Fraction(2), Fraction(-1))
    hi_s3 = (Fraction(6), Fraction(-3))
    for M in range(1, 2001):
        c = s3_encode(M)
        d = s3_encode(2 * M)
        L = max(len(c), len(d)) - 1
        cv = c + [0] * (L + 1 - len(c))
        dv = d + [0] * (L + 1 - len(d))
        st = (L % 2, 0, 0, 0, 0)
        for j in range(L, 0, -1):
            nxts = [nxt for (cc, dd, nxt) in s3_edges[st] if cc == cv[j] and dd == dv[j] and nxt in s3_coreach]
            check(len(nxts) == 1, f"E3 sqrt(3) transducer step M={M}, j={j}")
            st = nxts[0]
        check(st in s3_acc, f"E3 sqrt(3) transducer accept M={M}")
        k1 = next(j for j in range(1, len(c)) if c[j])
        k2 = next(j for j in range(1, len(d)) if d[j])
        if k1 == 2:
            check(k2 in (1, 2), f"E3 sqrt(3) k=2 -> {{1,2}} M={M}")
        elif k1 >= 3:
            check(k2 in (k1 - 2, k1), f"E3 sqrt(3) k>=3 -> {{k-2,k}} M={M}")
        fr_s3 = quad_fract_mul(M, 3)
        in_k1 = quad_gt(fr_s3, lo_s3, 3) and quad_lt(fr_s3, hi_s3, 3)
        check((k1 == 1) == in_k1, f"E3 sqrt(3) sharper k=1 interval equivalence at M={M}")

    for n in range(1, 201):
        M = 1 << n
        c = s3_encode(M)
        d = s3_encode(2 * M)
        k1 = next(j for j in range(1, len(c)) if c[j])
        k2 = next(j for j in range(1, len(d)) if d[j])
        bit_true = quad_floor_mul(M, 3) & 1
        bit_pred = (sum(c[j] for j in range(1, len(c), 2)) + (1 if k1 % 2 == 1 else 0)) & 1
        check(bit_true == bit_pred, f"E3 sqrt(3) parity formula at 2^{n}")
        fr_s3 = quad_fract_mul(M, 3)
        if quad_gt(fr_s3, (Fraction(1, 4), Fraction(0)), 3) and quad_lt(fr_s3, (Fraction(3, 4), Fraction(0)), 3):
            check(k1 <= 2, f"E3 sqrt(3) same-shift cutoff <= 2 at n={n}")
            check(k1 == 1 or k2 == 1, f"E3 sqrt(3) one-step k=1 at n={n}")

    return stats


# ===========================================================================
# E4: Christoffel, Uvarov, Geronimus, Coupled & Norm-Form Moment Determinants
# ===========================================================================

def verify_e4():
    stats = {}
    m = [Fraction(math.comb(2 * n, n), 1 << (2 * n)) for n in range(30)]

    # 1. Exact Christoffel determinant: det H_r((c - t) dmu_arc) == 2^{-r(2r-1)} T_r(2c - 1)
    for c in (Fraction(2), Fraction(3), Fraction(5, 2), Fraction(9, 4), Fraction(441, 2)):
        for r in range(1, 8):
            mat = [[c * m[i + j] - m[i + j + 1] for j in range(r)] for i in range(r)]
            d = det_frac(mat)
            pred = Fraction(1, 1 << (r * (2 * r - 1))) * cheb_T(r, 2 * c - 1)
            check(d == pred, f"E4 Christoffel c={c}, r={r}")

    # Verify c = 2 recovers even Pell numerators p_{2r} = T_r(3) = 3, 17, 99, 577, ...
    p_even = [1, 3]
    for _ in range(8):
        p_even.append(6 * p_even[-1] - p_even[-2])
    for r in range(1, 8):
        check(cheb_T(r, Fraction(3)) == p_even[r], f"E4 T_{r}(3) == p_{{2r}}")

    # 2. Exact Uvarov determinant: det H_r(dmu_arc + w*delta_{x0}) == 2^{-(2r-1)(r-1)} * (1 + w*(2r-1+U_{2r-2}(2x0-1))/2)
    for x0 in (Fraction(0), Fraction(1, 2), Fraction(1, 3), Fraction(2), Fraction(5, 7)):
        for w in (Fraction(1), Fraction(1, 3), Fraction(3, 5)):
            for r in range(1, 8):
                mat = [[m[i + j] + w * (x0 ** (i + j)) for j in range(r)] for i in range(r)]
                d = det_frac(mat)
                K_val = Fraction(2 * r - 1) + cheb_U(2 * r - 2, 2 * x0 - 1)
                pred = Fraction(1, 1 << ((2 * r - 1) * (r - 1))) * (1 + w * fdiv(K_val, 2))
                check(d == pred, f"E4 Uvarov x0={x0}, w={w}, r={r}")

    # 3. Exact Geronimus (Bernstein-Szego) determinant for 1/(c - t) dmu_arc
    # Verify exact orthogonality of P_k(t) = T_k(2t - 1) - rho * T_{k-1}(2t - 1) for c = 2 (rho = 3 - 2*sqrt(2))!
    # Helper: polynomial coefficients of T_k(2t - 1) in t
    def cheb_T_poly(k):
        # returns list of Fraction coeffs [a_0, a_1, ..., a_k] of T_k(2t - 1)
        if k == 0:
            return [Fraction(1)]
        if k == 1:
            return [Fraction(-1), Fraction(2)]
        p0 = [Fraction(1)]
        p1 = [Fraction(-1), Fraction(2)]
        for _ in range(2, k + 1):
            # 2*(2t - 1)*p1 - p0 = (4t - 2)*p1 - p0
            p2 = [Fraction(0)] * (len(p1) + 1)
            for i, c0 in enumerate(p1):
                p2[i] -= 2 * c0
                p2[i + 1] += 4 * c0
            for i, c0 in enumerate(p0):
                p2[i] -= c0
            p0, p1 = p1, p2
        return p1

    # s_n = int_0^1 t^n / (2 - t) dmu_arc: s_0 = sqrt(2)/2, s_{n+1} = 2*s_n - m_n
    s_c2 = [(Fraction(0), Fraction(1, 2))]
    for n in range(18):
        s_c2.append((2 * s_c2[-1][0] - m[n], 2 * s_c2[-1][1]))
    rho2 = (Fraction(3), Fraction(-2))  # 3 - 2*sqrt(2)
    for k in range(1, 8):
        pk = cheb_T_poly(k)
        pkm1 = cheb_T_poly(k - 1)
        # Coeffs of P_k(t) = T_k(2t-1) - rho2 * T_{k-1}(2t-1) in Q(sqrt(2))[t]
        P_coeffs = [(pk[i], Fraction(0)) for i in range(k + 1)]
        for i in range(k):
            P_coeffs[i] = qsub(P_coeffs[i], qmul(rho2, (pkm1[i], Fraction(0)), 2))
        for j in range(k):
            # int t^j P_k(t) / (2 - t) dmu == 0
            ip = (Fraction(0), Fraction(0))
            for i in range(k + 1):
                ip = qadd(ip, qmul(P_coeffs[i], s_c2[i + j], 2))
            check(ip == (Fraction(0), Fraction(0)), f"E4 Bernstein-Szego orthogonality k={k}, j={j}")

    # Verify closed-form Geronimus determinant for 4 distinct (c, D) pairs (r = 1..6)
    ger_cases = [
        ("sqrt(2) c=2", Fraction(2), 2, (Fraction(0), Fraction(1))),
        ("sqrt(3) c=3/2", Fraction(3, 2), 3, (Fraction(0), Fraction(1, 2))),
        ("sqrt(5) c=5/4", Fraction(5, 4), 5, (Fraction(0), Fraction(1, 4))),
        ("non-unit d=7 c=9/7", Fraction(9, 7), 2, (Fraction(0), Fraction(3, 7))),
    ]
    for label, c, D, sqrt_cc1 in ger_cases:
        s = [qinv(sqrt_cc1, D)]
        for n in range(15):
            s.append((c * s[-1][0] - m[n], c * s[-1][1]))
        eta_inv = (2 * c - 1 - 2 * sqrt_cc1[0], -2 * sqrt_cc1[1])
        for r in range(1, 7):
            mat = [[s[i + j] for j in range(r)] for i in range(r)]
            d = det_quad(mat, D)
            scale = Fraction(1, 1 << ((2 * r - 3) * (r - 1))) if r >= 2 else Fraction(1)
            pred = qmul((scale, Fraction(0)), qmul(s[0], qpow(eta_inv, r - 1, D), D), D)
            check(d == pred, f"E4 Geronimus {label} r={r}")

    # 4. Exact shifted arcsine tail determinants K^(arc)(M, r) for M = 0, 1, 2 (r = 1..6)
    T_arc = [(Fraction(0), Fraction(1))]
    for n in range(20):
        T_arc.append((2 * (T_arc[-1][0] - m[n]), 2 * T_arc[-1][1]))
    s2_elt = (Fraction(0), Fraction(1))
    delta_inv = (Fraction(-1), Fraction(1))  # sqrt(2) - 1
    for r in range(1, 7):
        # M = 0: det K(0, r) = 2^{-2(r-1)(r-2)} * sqrt(2) * (3 - 2*sqrt(2))^{r-1}
        mat0 = [[T_arc[i + j] for j in range(r)] for i in range(r)]
        d0 = det_quad(mat0, 2)
        exp0 = 2 * (r - 1) * (r - 2)
        sc0 = Fraction(1, 1 << exp0)
        pred0 = qmul((sc0, Fraction(0)), qmul(s2_elt, qpow(rho2, r - 1, 2), 2), 2)
        check(d0 == pred0, f"E4 det K(0, {r}) exact")
        n0 = qnorm(d0, 2)
        check(n0 == Fraction(-2, 1 << (2 * exp0)), f"E4 N(det K(0, {r})) pure 2-power")

        # M = 1: det K(1, r) = 2^{-(2r^2 - 4r + 1)} * (sqrt(2) - 1)^{2r - 1}
        mat1 = [[T_arc[1 + i + j] for j in range(r)] for i in range(r)]
        d1 = det_quad(mat1, 2)
        exp1 = 2 * r * r - 4 * r + 1
        sc1 = Fraction(1 << (-exp1)) if exp1 < 0 else Fraction(1, 1 << exp1)
        pred1 = qmul((sc1, Fraction(0)), qpow(delta_inv, 2 * r - 1, 2), 2)
        check(d1 == pred1, f"E4 det K(1, {r}) exact")
        n1 = qnorm(d1, 2)
        check(n1 == -sc1 * sc1, f"E4 N(det K(1, {r})) pure 2-power")

        # M = 2: det K(2, r) = 2^{-(2r^2 - 2r + 1)} * sqrt(2) * (3 - 2*sqrt(2))^{r-1} * ((12r - 4) + (3 - 8r)*sqrt(2))
        mat2 = [[T_arc[2 + i + j] for j in range(r)] for i in range(r)]
        d2 = det_quad(mat2, 2)
        exp2 = 2 * r * r - 2 * r + 1
        sc2 = Fraction(1, 1 << exp2)
        lin_r = (Fraction(12 * r - 4), Fraction(3 - 8 * r))
        pred2 = qmul((sc2, Fraction(0)), qmul(qmul(s2_elt, qpow(rho2, r - 1, 2), 2), lin_r, 2), 2)
        check(d2 == pred2, f"E4 det K(2, {r}) exact")
        n2 = qnorm(d2, 2)
        check(n2 == Fraction(-(8 * r * r - 1), 1 << (2 * (2 * r * r - 2 * r))),
              f"E4 N(det K(2, {r})) == -(8r^2 - 1) / 2^(4r^2 - 4r)")

    # 5. Exact coupled (sqrt(2), sqrt(3)) Geronimus weight 1/((2 - t)(3/2 - t)) dmu_arc in Q(sqrt(2), sqrt(3))
    s1_b = [(Fraction(0), Fraction(1, 2), Fraction(0), Fraction(0))]
    for n in range(14):
        s1_b.append(bsub((2 * s1_b[-1][0], 2 * s1_b[-1][1], 2 * s1_b[-1][2], 2 * s1_b[-1][3]),
                         (m[n], Fraction(0), Fraction(0), Fraction(0))))
    s2_b = [(Fraction(0), Fraction(0), Fraction(2, 3), Fraction(0))]
    for n in range(14):
        s2_b.append(bsub((Fraction(3, 2) * s2_b[-1][0], Fraction(3, 2) * s2_b[-1][1],
                          Fraction(3, 2) * s2_b[-1][2], Fraction(3, 2) * s2_b[-1][3]),
                         (m[n], Fraction(0), Fraction(0), Fraction(0))))
    w_b = [tuple(2 * v for v in bsub(s2_b[n], s1_b[n])) for n in range(14)]
    expected_coupled_norms = {
        1: Fraction(100, 9),
        2: Fraction(16, 9),
        3: Fraction(1, 2304),
        4: Fraction(1, 618475290624),
        5: Fraction(1, 10880332376531662572355584),
    }
    for r in range(1, 6):
        mat_b = [[w_b[i + j] for j in range(r)] for i in range(r)]
        db = det_biquad(mat_b)
        nb = bnorm(db)
        check(nb == expected_coupled_norms[r], f"E4 coupled (s2, s3) r={r}: N(det) == {expected_coupled_norms[r]}")
        if r >= 2:
            # Verify all-r >= 2 exact closed form: N(det H_r(mu_{2,3})) = 2^{-8r^2 + 28r - 20} / 9
            exp_c = -8 * r * r + 28 * r - 20
            pred_nb = Fraction(1 << exp_c, 9) if exp_c >= 0 else Fraction(1, 9 << (-exp_c))
            check(nb == pred_nb, f"E4 coupled r={r} closed-form 2^{exp_c}/9")
            # Verify prime support of numerator and denominator is subset of {2, 3}
            for prime_p in factor_int_exact(nb.numerator):
                check(prime_p in (2, 3), f"E4 coupled r={r} num prime {prime_p}")
            for prime_p in factor_int_exact(nb.denominator):
                check(prime_p in (2, 3), f"E4 coupled r={r} den prime {prime_p}")
    # Verify exact degree-2 Bernstein-Szego orthogonality & monic norm h_k = 2^{-(4k-5)} * rho1 * rho2 (k = 2..6)
    rho1_b = (Fraction(3), Fraction(-2), Fraction(0), Fraction(0))
    rho2_b = (Fraction(2), Fraction(0), Fraction(-1), Fraction(0))
    rsum_b = badd(rho1_b, rho2_b)
    rprod_b = bmul(rho1_b, rho2_b)
    check(bnorm(rho1_b) == 1 and bnorm(rho2_b) == 1 and bnorm(rprod_b) == 1,
          "E4 coupled: N(rho1) = N(rho2) = N(rho1*rho2) = 1")
    for k in range(2, 7):
        pk_c = cheb_T_poly(k)
        pk1_c = cheb_T_poly(k - 1)
        pk2_c = cheb_T_poly(k - 2)
        Q_b = [(pk_c[i], Fraction(0), Fraction(0), Fraction(0)) for i in range(k + 1)]
        for i in range(k):
            Q_b[i] = bsub(Q_b[i], bmul(rsum_b, (pk1_c[i], Fraction(0), Fraction(0), Fraction(0))))
        for i in range(k - 1):
            Q_b[i] = badd(Q_b[i], bmul(rprod_b, (pk2_c[i], Fraction(0), Fraction(0), Fraction(0))))
        for j in range(k):
            ip_b = (Fraction(0), Fraction(0), Fraction(0), Fraction(0))
            for i in range(k + 1):
                ip_b = badd(ip_b, bmul(Q_b[i], w_b[i + j]))
            check(ip_b == (Fraction(0), Fraction(0), Fraction(0), Fraction(0)),
                  f"E4 coupled Bernstein-Szego orthogonality k={k}, j={j}")
        ipk_b = (Fraction(0), Fraction(0), Fraction(0), Fraction(0))
        for i in range(k + 1):
            ipk_b = badd(ipk_b, bmul(Q_b[i], w_b[i + k]))
        hk_b = tuple(v * Fraction(1, 1 << (2 * k - 1)) for v in ipk_b)
        pred_hk = tuple(v * Fraction(1, 1 << (4 * k - 5)) for v in rprod_b)
        check(hk_b == pred_hk, f"E4 coupled monic norm h_{k} == 2^(-(4k-5)) * rho1 * rho2")
    stats["coupled_norms"] = expected_coupled_norms

    # 6. Non-unit norm-form Pade exact identity + Major 3 exact gcd(P_r, Q_r) = g^{2r} * 2^{eps2*r} & Pell-collapse checks
    norm_form_cases = [
        (3, 1, 7),    # primitive odd norm d_red=7 > 1 => gcd=1, degrades at reduced height
        (5, 2, 17),   # primitive odd norm d_red=17 > 1 => gcd=1, degrades at reduced height
        (9, 4, 49),   # primitive odd norm d_red=49 > 1 => gcd=1, degrades at reduced height
        (7, 5, -1),   # primitive unit (1+sqrt(2))^3 => gcd=1, Pell subsequence
        (10, 7, 2),   # Major 3 primitive counterexample: d=2, eps2=1, d_red=1 => gcd=2^r, collapses to (7,5,-1) Pell!
        (3, 3, -9),   # Major 3 non-primitive counterexample: g=3, d=-9, d_red=1 => gcd=3^(2r), collapses to Pell!
        (9, 6, 9),    # Major 3 positive-z counterexample: g=3, d=9, d_red=1 => gcd=3^(2r), collapses to Pell!
        (6, 1, 34),   # primitive even-p with non-unit odd part: eps2=1, d_red=17 => gcd=2^r, still degrades!
    ]
    reduced_by_case = {}
    for p, q, d in norm_form_cases:
        check(p * p - 2 * q * q == d, f"E4 norm form {p}^2 - 2*{q}^2 == {d}")
        g = math.gcd(p, q)
        p0 = p // g
        eps2 = 1 if (p0 % 2 == 0) else 0
        x_val = Fraction(p * p + 2 * q * q, d)
        alpha_sq = qpow((Fraction(p), Fraction(q)), 2, 2)
        conj_sq = qpow((Fraction(p), Fraction(-q)), 2, 2)
        red_list = []
        for r in range(1, 9):
            Pr = (d ** r) * cheb_T(r, x_val)
            Qr = 2 * p * q * (d ** (r - 1)) * cheb_U(r - 1, x_val)
            a2r = qpow(alpha_sq, r, 2)
            c2r = qpow(conj_sq, r, 2)
            check(Pr == a2r[0] and Qr == a2r[1], f"E4 norm-form Pade ({p},{q},{d}) r={r}")
            # Exact remainder: Pr*sqrt(2) - 2*Qr = sqrt(2)*(p - q*sqrt(2))^{2r}
            rem = qsub(qmul((Pr, Fraction(0)), s2_elt, 2), (2 * Qr, Fraction(0)))
            check(rem == qmul(s2_elt, c2r, 2), f"E4 norm-form Pade remainder ({p},{q},{d}) r={r}")
            # Exact gcd control: gcd(P_r, Q_r) == g^{2r} * 2^{eps2*r}, and A_r = P_r/g_r is odd with gcd(A_r, 2*B_r)=1
            Pr_int = Pr.numerator
            Qr_int = Qr.numerator
            check(Pr.denominator == 1 and Qr.denominator == 1, f"E4 integer P_r, Q_r ({p},{q},{d}) r={r}")
            gr = math.gcd(Pr_int, Qr_int)
            pred_gr = (g ** (2 * r)) * (1 << (eps2 * r))
            check(gr == pred_gr, f"E4 Major 3 gcd(P_{r}, Q_{r}) == {pred_gr} for ({p},{q},{d}) (got {gr})")
            Ar = Pr_int // gr
            Br = Qr_int // gr
            check((Ar & 1) == 1 and math.gcd(Ar, 2 * Br) == 1,
                  f"E4 Major 3 reduced approximant 2*{Br}/{Ar} in lowest terms for ({p},{q},{d}) r={r}")
            red_list.append(Fraction(2 * Br, Ar))
        reduced_by_case[(p, q, d)] = red_list
    # Explicitly verify Pell-approximant collapse on the reviewer's counterexamples
    check(reduced_by_case[(10, 7, 2)] == reduced_by_case[(7, 5, -1)],
          "E4 Major 3: primitive (10,7,d=2) cancels 2^r back to exact (7,5,-1) Pell approximants")
    check(reduced_by_case[(10, 7, 2)][:2] == [Fraction(140, 99), Fraction(27720, 19601)],
          "E4 Major 3: (10,7,d=2) first two reduced approximants are 140/99, 27720/19601")
    check(reduced_by_case[(3, 3, -9)][:5] == [
        Fraction(4, 3), Fraction(24, 17), Fraction(140, 99), Fraction(816, 577), Fraction(4756, 3363)
    ], "E4 Major 3: (3,3,d=-9) cancels 3^(2r) back to exact Pell approximants")
    check(reduced_by_case[(9, 6, 9)][:3] == [Fraction(24, 17), Fraction(816, 577), Fraction(27720, 19601)],
          "E4 Major 3: (9,6,d=9) cancels 3^(2r) back to exact even-indexed Pell approximants")

    return stats


# ===========================================================================
# E5: Consolidated Frontier, Exact sigma_1 <= chi_N <= 2*sigma_1 & Bounds
# ===========================================================================

def verify_e5():
    stats = {}

    # 1. Certify exact sharp inequality sigma_1(x; N) <= chi_N(x) <= 2*sigma_1(x; N)
    # across benchmark constants and quadratic-field representatives!
    targets = [
        ("sqrt(2)", lambda N: bits_of_rat_sqrt(1, 1, 2, N)),
        ("sqrt(3)", lambda N: bits_of_rat_sqrt(1, 1, 3, N)),
        ("phi", lambda N: bits_of_affine_sqrt(1, 2, 1, 2, 5, N)),
        ("sqrt(2)/3", lambda N: bits_of_rat_sqrt(1, 3, 2, N)),
        ("5*sqrt(2)/21", lambda N: bits_of_rat_sqrt(5, 21, 2, N)),
        ("10413*sqrt(2)/1093", lambda N: bits_of_rat_sqrt(10413, 1093, 2, N)),
        ("1/sqrt(3)", lambda N: bits_of_rat_sqrt(1, 3, 3, N)),
        ("1/sqrt(5)", lambda N: bits_of_rat_sqrt(1, 5, 5, N)),
        ("5*sqrt(7)/21", lambda N: bits_of_rat_sqrt(5, 21, 7, N)),
        ("phi/3", lambda N: bits_of_affine_sqrt(1, 6, 1, 6, 5, N)),
    ]
    for name, bit_fn in targets:
        for N in (16, 32, 64, 128, 256):
            bits = bit_fn(N)
            sig = sigma1_exact_from_bits(bits)
            chi = transitions_from_bits(bits)
            check(sig <= chi <= 2 * sig, f"E5 sharp sandwich {name} N={N}: sig={sig}, chi={chi}")

    # 2. Verify Theorem 4.2 forcing constants for all frontier quadratic representatives
    # alpha = a*sqrt(D)/q => alpha^2 = D*a^2/q^2, a_2 = 1 (w_pm = 1), const = sqrt(2*c(r))
    rep_table = [
        ("1/sqrt(3)", 3, 1, 3, 1, Fraction(1, 2), Fraction(1)),            # 2*c/1 = 1
        ("1/sqrt(5)", 5, 1, 5, 1, Fraction(1, 2), Fraction(1)),            # 2*c/1 = 1
        ("5*sqrt(7)/21", 7, 5, 21, 1, Fraction(1, 2), Fraction(1)),        # 2*c/1 = 1
        ("10413*sqrt(2)/1093", 2, 10413, 1093, 1, Fraction(71, 182), Fraction(71, 91)),
        ("5*sqrt(2)/21", 2, 5, 21, 1, Fraction(5, 14), Fraction(5, 7)),
        ("sqrt(2)/17", 2, 1, 17, 1, Fraction(23, 68), Fraction(23, 34)),
        ("sqrt(2)/3", 2, 1, 3, 1, Fraction(1, 3), Fraction(2, 3)),
    ]
    for name, D, a, q, a2_tilde, c_exp, sq_const in rep_table:
        r = Fraction(D * a * a, q * q)
        c_act = orbit_density_I2(r.numerator, r.denominator)
        check(c_act == c_exp, f"E5 {name}: c({r}) == {c_exp}")
        check(fdiv(2 * c_act, naf_weight(a2_tilde)) == sq_const, f"E5 {name}: const^2 == {sq_const}")
    # Also phi/3: 3*alpha^2 - alpha = 1/3 (a_2 = 3, w_pm(3) = 2, c(1/3) = 1/2 => const^2 = 1/2)
    check(naf_weight(3) == 2 and orbit_density_I2(1, 3) == Fraction(1, 2), "E5 phi/3: const^2 == 1/2")
    check(fdiv(2 * Fraction(1, 2), naf_weight(3)) == Fraction(1, 2), "E5 phi/3: 2*c/w_pm(3) == 1/2")

    # 3. Verify explicit finite-N polynomial forcing inequality on 5*sqrt(2)/21 and 10413*sqrt(2)/1093
    # For alpha = a*sqrt(2)/q, Y_N = (x'_N)^2 where x'_N = floor(2^N alpha) (or +1):
    # w_pm(Y_N) <= w*(w+1)/2 and w_pm(Y_N) >= sigma_1(2a^2/q^2; M)
    for label, a, q, c_exp in (("5*sqrt(2)/21", 5, 21, Fraction(5, 14)),
                               ("10413*sqrt(2)/1093", 10413, 1093, Fraction(71, 182))):
        for N in (64, 128, 256):
            A_N = math.isqrt((2 * a * a) << (2 * N)) // q
            w = naf_weight(A_N)
            w_sq = naf_weight(A_N * A_N)
            check(2 * w_sq <= w * (w + 1), f"E5 squaring NAF inequality {label} N={N}")
            # Check error |2a^2/q^2 - A_N^2 / 4^N| < 2*(alpha + 1) * 2^{-N}
            alpha_ceil = (a * 2) // q + 2
            C1 = (2 * alpha_ceil).bit_length() + 2
            M = N - C1
            # Exact K_I2(2a^2/q^2; M)
            Q = q * q
            cur = (2 * a * a) % Q
            hits_M = 0
            for _ in range(M):
                if Q <= 3 * cur < 2 * Q:
                    hits_M += 1
                cur = (2 * cur) % Q
            check(w_sq >= hits_M - 1, f"E5 forcing lower bound w_pm(A_N^2) >= K_I2(r; M) - 1 ({label}, N={N})")

    # 4. Certify algebraic-integer forcing barrier on sqrt(2), sqrt(3), phi (monic primitive min polys!)
    for name, coeffs in (("sqrt(2)", (-2, 0, 1)), ("sqrt(3)", (-3, 0, 1)), ("phi", (-1, -1, 1))):
        check(coeffs[-1] == 1 and math.gcd(*coeffs) == 1, f"E5 {name} monic primitive => fails Thm 4.3")

    return stats


# ===========================================================================
# AST Self-Audit: ZERO floats in ALL [exact] code above!
# ===========================================================================

def verify_ast_zero_floats():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden_funcs = {"float", "complex", "round"}
    allowed_math = {"floor", "isqrt", "comb", "gcd", "lcm"}
    checked_fns = 0
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            if node.name == "run_isolated_finite_measurements":
                continue
            checked_fns += 1
            scope = node.name
        else:
            scope = "<module>"
        for sub in ast.walk(node):
            if isinstance(sub, ast.Constant) and isinstance(sub.value, (float, complex)):
                raise AssertionError(f"AST float/complex literal {sub.value} in {scope}:{sub.lineno}")
            if isinstance(sub, (ast.BinOp, ast.AugAssign)) and isinstance(sub.op, ast.Div):
                raise AssertionError(f"AST true-division `/` in {scope}:{sub.lineno}")
            if isinstance(sub, ast.BinOp) and isinstance(sub.op, ast.Pow):
                if isinstance(sub.right, ast.UnaryOp) and isinstance(sub.right.op, ast.USub):
                    raise AssertionError(f"AST negative exponent `**` in {scope}:{sub.lineno}")
            if isinstance(sub, ast.Call):
                if isinstance(sub.func, ast.Name) and sub.func.id in forbidden_funcs:
                    raise AssertionError(f"AST {sub.func.id}() call in {scope}:{sub.lineno}")
                if isinstance(sub.func, ast.Name) and sub.func.id == "pow" and len(sub.args) == 2:
                    raise AssertionError(f"AST 2-arg pow() call in {scope}:{sub.lineno}")
            if (isinstance(sub, ast.Attribute)
                    and isinstance(sub.value, ast.Name)
                    and sub.value.id == "math"
                    and sub.attr not in allowed_math):
                raise AssertionError(f"AST math.{sub.attr} in {scope}:{sub.lineno}")
    check(checked_fns > 0, f"AST self-audit clean across {checked_fns} exact top-level functions")
    return checked_fns


# ===========================================================================
# Isolated [finite] / [float] Readouts (BEARS ON NO ASYMPTOTIC LIMIT!)
# ===========================================================================

def run_isolated_finite_measurements(e1_s, e2_s, e3_s, e4_s):
    print("\n--- Isolated [finite] / [float] readouts (bear on NO asymptotic limit) ---")
    nw_c, nw_q, nw_a = e1_s["non_w_max"]
    print(f"  [E1] Non-Wieferich exact max: q={nw_q}, a={nw_a}, c={nw_c} = {float(nw_c):.6f}, sqrt(2c)={math.sqrt(2*float(nw_c)):.6f}")
    w1_c, w1_a = e1_s["1093_max"]
    print(f"  [E1] Wieferich q=1093 exact max: a={w1_a}, c={w1_c} = {float(w1_c):.6f}, sqrt(2c)={math.sqrt(2*float(w1_c)):.6f}")
    w1s_c, w1s_a = e1_s["1093_small_a_max"]
    print(f"  [E1] Wieferich q=1093 max over 1<=a<1093: a={w1s_a}, c={w1s_c} = {float(w1s_c):.6f}")
    w2_c, w2_a = e1_s["3511_max"]
    print(f"  [E1] Wieferich q=3511 exact max: a={w2_a}, c={w2_c} = {float(w2_c):.6f}, sqrt(2c)={math.sqrt(2*float(w2_c)):.6f}")
    print(f"  [E2] Countermodel A (N={e2_s['cmA'][0]}): sig(xA)={e2_s['cmA'][1]}, sig(xA/3)={e2_s['cmA'][2]}")
    print(f"  [E2] Countermodel B (N={e2_s['cmB'][0]}): sig(xB)={e2_s['cmB'][1]}, sig(yB)={e2_s['cmB'][2]}")
    print(f"  [E2] Countermodel C (N={e2_s['cmC'][0]}): sig(xC)={e2_s['cmC'][1]}, sig(yC-j/3)={e2_s['cmC'][2]}")
    print(f"  [E2] Countermodel C exact N*(1-D_N) brackets: {e2_s['cmC_gap']}")
    print(f"  [E2] Countermodel D (N={e2_s['cmD'][0]}): sig(xD)={e2_s['cmD'][1]}, min_q3={e2_s['cmD'][2]}, min_q5={e2_s['cmD'][3]}")
    print(f"  [E2] Thm E2.4 DP check (N=48, q=3): sqrt(2) (sig_x={e2_s['e22_sqrt2_q3'][1]}, sig_pw={e2_s['e22_sqrt2_q3'][2]}, B_3={e2_s['e22_sqrt2_q3'][3]}); cmC (sig_x={e2_s['e22_cmC_q3'][1]}, sig_pw={e2_s['e22_cmC_q3'][2]})")
    print(f"  [E3] Zeckendorf bimachine: (|A_L|={e3_s['zeck_bimachine'][0]}, |A_R|={e3_s['zeck_bimachine'][1]}, triples={e3_s['zeck_bimachine'][2]})")
    print(f"  [E3] sqrt(3) period-2 transducer: (states={e3_s['s3_transducer'][0]}, edges={e3_s['s3_transducer'][1]}, acc={e3_s['s3_transducer'][2]})")
    print(f"  [E4] Coupled (sqrt(2), sqrt(3)) biquadratic norms: { {r: str(v) for r, v in e4_s['coupled_norms'].items()} }")


def main():
    c0 = CHECKS
    e1_s = verify_e1()
    c1 = CHECKS
    e2_s = verify_e2()
    c2 = CHECKS
    e3_s = verify_e3()
    c3 = CHECKS
    e4_s = verify_e4()
    c4 = CHECKS
    verify_e5()
    c5 = CHECKS
    n_fns = verify_ast_zero_floats()
    c6 = CHECKS

    print("Phase 28 Track E exact verification summary:")
    print(f"  E1 checks: {c1 - c0}")
    print(f"  E2 checks: {c2 - c1}")
    print(f"  E3 checks: {c3 - c2}")
    print(f"  E4 checks: {c4 - c3}")
    print(f"  E5 checks: {c5 - c4}")
    print(f"  AST check: {c6 - c5} ({n_fns} audited top-level functions, ZERO floats)")
    print(f"  TOTAL [exact] checks: {EXACT_CHECKS}")
    run_isolated_finite_measurements(e1_s, e2_s, e3_s, e4_s)


if __name__ == "__main__":
    main()
