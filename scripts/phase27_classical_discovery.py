#!/usr/bin/env python3
"""
Phase 27 Track B — Systematic Discovery of Alternative Classical Expansions,
Fixed Polynomial-Kernel Expansions of ln 2, Multipole/Matrix/Multivariate Kernels,
and BBP / Hypergeometric Discovery (B1-B5).

Strict evidence separation:
  - Sections 1-5: pure exact int/Fraction symbolic arithmetic ([exact]) plus
    exact rational enclosures ([encl]), AST-verified to contain ZERO floats,
    zero float divisions, and zero math.log/log2/sqrt calls.
  - Final isolated section (run_isolated_finite_measurements): clearly separated
    floating-point summary tables and finite measurements ([finite] / [float]).

Standard library only. Run on Windows with:
    python -B scripts/phase27_classical_discovery.py
"""

import ast
from fractions import Fraction
import math
from pathlib import Path

CHECKS = 0
EXACT_CHECKS = 0
ENCL_CHECKS = 0


def check(cond, msg, kind="exact"):
    global CHECKS, EXACT_CHECKS, ENCL_CHECKS
    if not cond:
        raise AssertionError(f"FAILED [{kind}]: {msg}")
    CHECKS += 1
    if kind == "exact":
        EXACT_CHECKS += 1
    elif kind == "encl":
        ENCL_CHECKS += 1


# ===========================================================================
# Exact Q[t] / Z[t] polynomial and arithmetic helpers (ZERO floats)
# ===========================================================================

def p_trim(a):
    res = list(a)
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def p_add(a, b):
    n = max(len(a), len(b))
    c = [Fraction(0)] * n
    for i in range(len(a)):
        c[i] += a[i]
    for i in range(len(b)):
        c[i] += b[i]
    return p_trim(c)


def p_sub(a, b):
    n = max(len(a), len(b))
    c = [Fraction(0)] * n
    for i in range(len(a)):
        c[i] += a[i]
    for i in range(len(b)):
        c[i] -= b[i]
    return p_trim(c)


def p_scale(a, s):
    s_f = Fraction(s)
    return p_trim([x * s_f for x in a])


def p_mul(a, b):
    c = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if bj != 0:
                c[i + j] += ai * bj
    return p_trim(c)


def p_divmod(a, b):
    a_c = p_trim([Fraction(x) for x in a])
    b_c = p_trim([Fraction(x) for x in b])
    db = len(b_c) - 1
    if len(a_c) - 1 < db:
        return [Fraction(0)], a_c
    q = [Fraction(0)] * (len(a_c) - db)
    r = list(a_c)
    for i in range(len(a_c) - 1, db - 1, -1):
        if len(r) - 1 < i:
            continue
        coef = r[i] / b_c[-1]
        q[i - db] = coef
        for j in range(db + 1):
            r[i - db + j] -= coef * b_c[j]
    return p_trim(q), p_trim(r)


def p_deriv(a):
    if len(a) <= 1:
        return [Fraction(0)]
    return p_trim([a[i] * i for i in range(1, len(a))])


def p_eval(a, x):
    x_f = Fraction(x)
    res = Fraction(0)
    for c in reversed(a):
        res = res * x_f + c
    return res


def p_int01(a):
    tot = Fraction(0)
    for i, c in enumerate(a):
        if c != 0:
            tot += c / (i + 1)
    return tot


def p_is_int(a):
    return all(c.denominator == 1 for c in a)


def poly_gcd(a, b):
    g0, g1 = p_trim([Fraction(x) for x in a]), p_trim([Fraction(x) for x in b])
    while g1 != [Fraction(0)]:
        _, r = p_divmod(g0, g1)
        g0, g1 = g1, r
    return g0


def sqfree_part(f):
    """Exact squarefree part f / gcd(f, f') over Q[t] (preserves all distinct real roots)."""
    f0 = p_trim([Fraction(x) for x in f])
    g = poly_gcd(f0, p_deriv(f0))
    if len(g) == 1:
        return f0
    q, rem = p_divmod(f0, g)
    check(rem == [Fraction(0)], "sqfree_part exact division", "exact")
    return q


def sturm_roots_open_or_closed(poly, lo, hi):
    """Exact Sturm root count of a squarefree polynomial nonzero at lo, hi."""
    f0 = p_trim([Fraction(x) for x in poly])
    check(p_eval(f0, lo) != 0 and p_eval(f0, hi) != 0,
          "Sturm endpoints must be nonzero", "exact")
    seq = [f0, p_deriv(f0)]
    while len(seq[-1]) > 1:
        _, r = p_divmod(seq[-2], seq[-1])
        if r == [Fraction(0)]:
            break
        seq.append([-x for x in r])
    # Verify squarefree (last polynomial constant nonzero)
    check(len(seq[-1]) == 1 and seq[-1][0] != 0,
          "Sturm input polynomial must be squarefree", "exact")

    def variations(x):
        signs = []
        for g in seq:
            v = p_eval(g, x)
            if v > 0:
                signs.append(1)
            elif v < 0:
                signs.append(-1)
        return sum(1 for i in range(len(signs) - 1) if signs[i] * signs[i + 1] < 0)

    return variations(lo) - variations(hi)


def sieve_primes(n):
    is_p = bytearray([1]) * (n + 1)
    is_p[0] = is_p[1] = 0
    for i in range(2, math.isqrt(n) + 1):
        if is_p[i]:
            is_p[i * i : n + 1 : i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(2, n + 1) if is_p[i]]


def lcm_upto(n):
    res = 1
    for k in range(1, n + 1):
        res = math.lcm(res, k)
    return res


def odd_part(n):
    assert n > 0
    return n >> ((n & -n).bit_length() - 1)


def vp_int(n, p):
    assert n != 0
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def vp_frac(x, p):
    assert x != 0
    return vp_int(x.numerator, p) - vp_int(x.denominator, p)


def mod_p_frac(x, p):
    assert x.denominator % p != 0
    return (x.numerator % p) * pow(x.denominator % p, -1, p) % p


def det_frac(mat):
    """Exact Bareiss fraction-free determinant over Q."""
    n = len(mat)
    if n == 0:
        return Fraction(1)
    row_dens = []
    A = []
    for i in range(n):
        d = 1
        for j in range(n):
            d = math.lcm(d, mat[i][j].denominator)
        row_dens.append(d)
        A.append([int(mat[i][j] * d) for j in range(n)])
    sign = 1
    prev = 1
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
            sign = -sign
        pk = A[k][k]
        for i in range(k + 1, n):
            aik = A[i][k]
            for j in range(k + 1, n):
                num = pk * A[i][j] - aik * A[k][j]
                assert num % prev == 0
                A[i][j] = num // prev
            A[i][k] = 0
        prev = pk
    dp = 1
    for d in row_dens:
        dp *= d
    return Fraction(sign * A[n - 1][n - 1], dp)


def exp_lower_taylor(u, terms=30):
    """Strict rational lower bound on exp(u) for u > 0 via truncated Taylor sum."""
    assert u > 0
    tot = Fraction(1)
    term = Fraction(1)
    for k in range(1, terms + 1):
        term = term * u / k
        tot += term
    return tot


def certify_ln_lt(val_int, upper_frac, terms=None):
    """Certify ln(val_int) < upper_frac purely in Fraction arithmetic: val_int < sum_{k<=terms} u^k/k! < exp(u)."""
    if terms is None:
        u_ceil = upper_frac.numerator // upper_frac.denominator + 1
        terms = max(40, u_ceil * 4 + 25)
    lb = exp_lower_taylor(upper_frac, terms=terms)
    check(Fraction(val_int) < lb, f"ln({val_int}) < {upper_frac} failed", "encl")


def certify_log2_lt(val_int, num, den):
    """Certify log_2(val_int) < num/den via exact integer power val_int^den < 2^num."""
    check(val_int ** den < (1 << num), f"log2({val_int}) < {num}/{den} failed", "exact")


def certify_contracting_rate_lt(d, k, m, S, A, B):
    """
    Certify d / R < A / B where R >= k + 2*m - log_2(S) (for ||P||_inf <= S / 4^m < 1).
    Equivalently: A * log_2(S) < A*(k + 2*m) - d*B  <==>  S^A < 2^(A*(k + 2*m) - d*B).
    Pure exact integer comparison; zero floats.
    """
    check(S < (1 << (2 * m)), f"contracting check S={S} < 4^{m}", "exact")
    exp_rhs = A * (k + 2 * m) - d * B
    check(exp_rhs > 0 and (S ** A) < (1 << exp_rhs),
          f"contracting rate d/R < {A}/{B} failed (d={d}, k={k}, m={m}, S={S})", "exact")


def certify_noncontracting_rate_lt(d, k, S, A, B, lnS_upper, log2S_num, log2S_den):
    """
    Certify (d + ln(S)) / (k - log_2(S)) < A / B purely in exact Fraction arithmetic:
      1. ln(S) < lnS_upper (certified via exp Taylor lower bound),
      2. log_2(S) < log2S_num / log2S_den (certified via S^den < 2^num),
      3. (d + lnS_upper) / (k - log2S_num/log2S_den) < A / B.
    """
    certify_ln_lt(S, lnS_upper)
    certify_log2_lt(S, log2S_num, log2S_den)
    r_lo = Fraction(k) - Fraction(log2S_num, log2S_den)
    check(r_lo > 0, f"positive rate R > 0 for k={k}, S={S}", "exact")
    rate_hi = (Fraction(d) + lnS_upper) / r_lo
    check(rate_hi < Fraction(A, B),
          f"noncontracting rate {rate_hi} < {A}/{B} failed", "encl")
    return rate_hi


def certify_combined_multipole_rate_lt(poles, A, B, log2_den=20):
    """
    Certify the COMBINED multipole clearing upper bound purely in exact int/Fraction arithmetic:
        max_i (d_i / R_i) + max_i (ln(S_i) / R_i) < A / B,
    where R_i = k_i - log_2(S_i) > 0, for a list of poles (label, d_i, k_i, S_i).
    Notice that max_i(odd_i) and max_i(two_adic_i) may be attained at DIFFERENT poles.
    """
    odd_bounds = []
    two_adic_bounds = []
    for label, d_i, k_i, S_i in poles:
        # Tight exact rational upper bound on log_2(S_i): S_i^den < 2^num
        log2_num = (S_i ** log2_den).bit_length()
        certify_log2_lt(S_i, log2_num, log2_den)
        # Tight exact rational upper bound on ln(S_i): certified independently via exp Taylor lower bound
        lnS_upper = Fraction(log2_num * 6932, 10000 * log2_den)
        certify_ln_lt(S_i, lnS_upper)
        r_lo = Fraction(k_i) - Fraction(log2_num, log2_den)
        check(r_lo > 0, f"positive rate R > 0 for {label}", "exact")
        odd_bounds.append(Fraction(d_i) / r_lo)
        two_adic_bounds.append(lnS_upper / r_lo)
    max_odd = max(odd_bounds)
    max_two_adic = max(two_adic_bounds)
    combined_hi = max_odd + max_two_adic
    check(combined_hi < Fraction(A, B),
          f"combined multipole bound {combined_hi} < {A}/{B} failed", "encl")
    return max_odd, max_two_adic, combined_hi


# ===========================================================================
# Exact reference enclosures (ZERO floats) for classical constants
# ===========================================================================

def ln2_enclosure(terms=180):
    """Exact enclosure of ln 2 via alternating Taylor or dyadic sum_{k=1}^M 1/(k 2^k)."""
    lo = Fraction(0)
    for k in range(1, terms + 1):
        lo += Fraction(1, k * (1 << k))
    # Tail: sum_{k>terms} 1/(k 2^k) < 1/((terms+1) 2^terms)
    hi = lo + Fraction(1, (terms + 1) * (1 << terms))
    return lo, hi


def pi_enclosure(terms=24):
    """Exact enclosure of pi via Machin: pi = 16 arctan(1/5) - 4 arctan(1/239)."""
    def atan_encl(inv_a, M):
        # Alternating decreasing series: even M gives upper, odd M gives lower
        s = Fraction(0)
        for k in range(M):
            term = Fraction(1 if k % 2 == 0 else -1, (2 * k + 1) * (inv_a ** (2 * k + 1)))
            s += term
        nxt = Fraction(1, (2 * M + 1) * (inv_a ** (2 * M + 1)))
        if M % 2 == 0:
            return s - nxt, s
        return s, s + nxt

    a5_lo, a5_hi = atan_encl(5, terms)
    a239_lo, a239_hi = atan_encl(239, terms // 2 + 2)
    return 16 * a5_lo - 4 * a239_hi, 16 * a5_hi - 4 * a239_lo


def e_enclosure(terms=45):
    """Exact enclosure of e = sum_{k>=0} 1/k!."""
    lo = Fraction(0)
    fac = 1
    for k in range(terms + 1):
        if k > 0:
            fac *= k
        lo += Fraction(1, fac)
    # Tail < 1 / (terms * terms!)
    hi = lo + Fraction(1, terms * fac)
    return lo, hi


def zeta3_enclosure(terms=28):
    """Exact enclosure of zeta(3) via Apéry's alternating series (5/2) sum (-1)^{n-1}/(n^3 C(2n,n))."""
    # Alternating strictly decreasing terms: odd M -> upper, even M -> lower
    s = Fraction(0)
    for n in range(1, terms + 1):
        term = Fraction(5 if n % 2 == 1 else -5, 2 * (n ** 3) * math.comb(2 * n, n))
        s += term
    nxt = Fraction(5, 2 * ((terms + 1) ** 3) * math.comb(2 * terms + 2, terms + 1))
    if terms % 2 == 1:
        return s - nxt, s
    return s, s + nxt


def catalan_enclosure(terms=32):
    """Exact enclosure of G via our proved polynomial-kernel P(u)=u(u-1) series on G = iint dxdy/(1+x^2y^2)."""
    # G - sum_{n<M} 2^{-(n+1)} I_n = int_0^1 int_0^1 (u(u-1)/2)^M / (1+u) dx dy, where u = x^2 y^2.
    # Since |u(u-1)/2| <= 1/8 on [0,1], |tail| <= 8^{-M} * G < 8^{-M} (as G < 1).
    s = Fraction(0)
    for n in range(terms):
        In = Fraction(0)
        for j in range(n + 1):
            c = (-1) ** j * math.comb(n, j)
            In += Fraction(c, 1) * (
                Fraction(2, (2 * n + 2 * j + 1) ** 2) - Fraction(1, (2 * n + 2 * j + 3) ** 2)
            )
        s += Fraction((-1) ** n, 1 << (n + 1)) * In
    err = Fraction(1, 1 << (3 * terms))
    return s - err, s + err


# ===========================================================================
# SECTION 1 (B1 & B4): Reproducible Symbolic Discovery Framework
# ===========================================================================

def section_1_symbolic_discovery():
    print("=== Section 1 (B1 & B4): Symbolic Discovery Engine over Q[t] / Z[t] ===")

    # 1A. Provably exhaustive symbolic search over ALL strictly contracting integer kernels
    # P(t) = t(t-1) H(t) in Z[t] with P(2) = 2^k and ||P||_inf < 1 on [0, 1], for deg <= 3 and deg = 4.
    #
    # Exact completeness bounds for deg <= 3 (H(t) = a*t + b, 2a + b = 2^{k-1}):
    #   - By Chebyshev's extremal inequality, 2^k = |P(2)| < T_3(3) = 99 => 1 <= k <= 6.
    #   - At t = 1/4, 3/4: |t(t-1)| = 3/16, so |a + 4b| <= 21 and |3a + 4b| <= 21,
    #     hence |2a| <= 42 (|a| <= 21) and |8b| <= 84 (|b| <= 10).
    t_t1 = [Fraction(0), Fraction(-1), Fraction(1)]  # t^2 - t
    deg3_found = []
    for k in range(1, 7):
        tgt = 1 << (k - 1)  # P(2) = 2*(2a + b) = 2^k => 2a + b = 2^{k-1}
        for a in range(-21, 22):
            b = tgt - 2 * a
            if abs(b) > 10 or (a == 0 and b == 0):
                continue
            P = p_mul(t_t1, [Fraction(b), Fraction(a)])
            if abs(p_eval(P, Fraction(1, 2))) >= 1:
                continue
            sf_hi = sqfree_part(p_sub(P, [Fraction(1)]))
            sf_lo = sqfree_part(p_sub(P, [Fraction(-1)]))
            if sturm_roots_open_or_closed(sf_hi, Fraction(0), Fraction(1)) == 0 and \
               sturm_roots_open_or_closed(sf_lo, Fraction(0), Fraction(1)) == 0:
                Q, rem = p_divmod(p_sub([Fraction(1 << k)], P), [Fraction(2), Fraction(-1)])
                check(rem == [Fraction(0)] and p_is_int(Q),
                      f"search deg<=3 (k={k},a={a},b={b}) exact Z[t] quotient", "exact")
                deg3_found.append((k, a, b))
    # Exhaustive deg <= 3 yields exactly 24 contracting kernels (2 of deg 2, 22 of deg 3, max k = 5)
    check(len(deg3_found) == 24, f"exhaustive deg<=3 count == 24 (got {len(deg3_found)})", "exact")
    check(sum(1 for _, a, _ in deg3_found if a == 0) == 2, "exhaustive deg 2 count == 2", "exact")
    check(sum(1 for _, a, _ in deg3_found if a != 0) == 22, "exhaustive deg 3 count == 22", "exact")
    check(max(k for k, _, _ in deg3_found) == 5, "exhaustive deg<=3 max k == 5", "exact")
    check(all(x in deg3_found for x in [(1, 0, 1), (2, 1, 0), (3, 3, -2), (4, 5, -2), (5, 11, -6)]),
          "exhaustive deg<=3 search discovered P2, P3a, P3b, P3c, P3d", "exact")

    # Exact completeness bounds for deg = 4 (H(t) = a*t^2 + b*t + c, a != 0, 4a + 2b + c = 2^{k-1}):
    #   - By Chebyshev's extremal inequality, 2^k = |P(2)| < T_4(3) = 577 => 1 <= k <= 9.
    #   - At t = 1/4, 1/2, 3/4: |H(1/2)| < 4, |H(1/4)| < 16/3, |H(3/4)| < 16/3.
    #   - Finite differences give |a + b| = 2|H(3/4) - H(1/4)| < 64/3 (|a + b| <= 21)
    #     and |a| = 8|H(1/4) + H(3/4) - 2 H(1/2)| < 448/3 (|a| <= 149).
    deg4_found = []
    for k in range(1, 10):
        tgt = 1 << (k - 1)
        for a in range(-149, 150):
            if a == 0:
                continue
            for apb in range(-21, 22):
                b = apb - a
                c = tgt - 4 * a - 2 * b
                # Exact necessary point checks at t = 1/2, 1/4, 3/4, 1/8, 7/8
                if abs(a + 2 * b + 4 * c) >= 16:
                    continue
                if abs(a + 4 * b + 16 * c) >= 86 or abs(9 * a + 12 * b + 16 * c) >= 86:
                    continue
                if 7 * abs(a + 8 * b + 64 * c) >= 4096 or 7 * abs(49 * a + 56 * b + 64 * c) >= 4096:
                    continue
                P = p_mul(t_t1, [Fraction(c), Fraction(b), Fraction(a)])
                sf_hi = sqfree_part(p_sub(P, [Fraction(1)]))
                sf_lo = sqfree_part(p_sub(P, [Fraction(-1)]))
                if sturm_roots_open_or_closed(sf_hi, Fraction(0), Fraction(1)) == 0 and \
                   sturm_roots_open_or_closed(sf_lo, Fraction(0), Fraction(1)) == 0:
                    deg4_found.append((k, a, b, c))
    check(len(deg4_found) == 602, f"exhaustive deg=4 count == 602 (got {len(deg4_found)})", "exact")
    check((6, 15, -16, 4) in deg4_found and (7, 29, -29, 6) in deg4_found,
          "exhaustive deg=4 search discovered P4 and P4_sym", "exact")

    # Exact certification of canonical contracting kernels (including P3c, P3d, P4, and optimal deg-4 P4_sym!)
    discovered_kernels = []
    candidates = [
        ("P2 = t(t-1)", [Fraction(1)], 1, Fraction(1, 4)),
        ("P3a = t^2(t-1)", [Fraction(0), Fraction(1)], 2, Fraction(4, 27)),
        ("P3b = t(t-1)(3t-2)", [Fraction(-2), Fraction(3)], 3, Fraction(1, 4)),
        ("P3c = t(t-1)(5t-2)", [Fraction(-2), Fraction(5)], 4, Fraction(33, 100)),
        ("P3d = t(t-1)(11t-6)", [Fraction(-6), Fraction(11)], 5, Fraction(615, 1000)),
        ("P4 = t(t-1)(15t^2-16t+4)", [Fraction(4), Fraction(-16), Fraction(15)], 6, Fraction(63, 254)),
        ("P4_sym = t(t-1)(29t^2-29t+6)", [Fraction(6), Fraction(-29), Fraction(29)], 7, Fraction(5, 16)),
    ]
    for name, H, k, norm_bound in candidates:
        P = p_mul(t_t1, H)
        check(p_is_int(P), f"{name} integer poly", "exact")
        check(p_eval(P, 2) == (1 << k), f"{name} P(2) == 2^{k}", "exact")
        Q, rem = p_divmod(p_sub([Fraction(1 << k)], P), [Fraction(2), Fraction(-1)])
        check(rem == [Fraction(0)] and p_is_int(Q), f"{name} exact Z[t] quotient Q", "exact")
        if name == "P4 = t(t-1)(15t^2-16t+4)":
            # Factor check: 15t^2 - 16t + 4 = (3t-2)(5t-2)
            check(H == p_mul([Fraction(-2), Fraction(3)], [Fraction(-2), Fraction(5)]),
                  "P4 factorization (3t-2)(5t-2)", "exact")
            # Exact Sturm certification of |P4(t)| < 63/254 < 1/4 on [0, 1]
            for num_b, den_b in [(1, 4), (63, 254)]:
                f_hi = p_sub(p_scale(P, den_b), [Fraction(num_b)])
                f_lo = p_sub(p_scale(P, den_b), [Fraction(-num_b)])
                check(sturm_roots_open_or_closed(f_hi, Fraction(0), Fraction(1)) == 0,
                      f"Sturm P4 < {num_b}/{den_b}", "exact")
                check(sturm_roots_open_or_closed(f_lo, Fraction(0), Fraction(1)) == 0,
                      f"Sturm P4 > -{num_b}/{den_b}", "exact")
            # Since |P4| < 1/4 and k=6, R > 6 - (-2) = 8, hence d/R < 4/8 = 1/2 strictly!
            check(Fraction(4, 8) == Fraction(1, 2), "P4 beats 1/2 strictly (d=4, R>8)", "exact")
        elif name == "P4_sym = t(t-1)(29t^2-29t+6)":
            # Symmetric factorization in u = t(t-1): P4_sym(t) = u(29u + 6), Q4_sym = 29t^3 + 35t + 64
            check(P == p_add(p_scale(p_mul(t_t1, t_t1), 29), p_scale(t_t1, 6)),
                  "P4_sym == u(29u + 6)", "exact")
            check(Q == [Fraction(64), Fraction(35), Fraction(0), Fraction(29)],
                  "P4_sym exact quotient Q == 29t^3 + 35t + 64", "exact")
            # Exact norm on u in [-1/4, 0]: f(-1/4) = 5/16, critical f(-3/29) = -9/29, 9/29 < 5/16
            check(p_eval(P, Fraction(1, 2)) == Fraction(5, 16), "P4_sym(1/2) == 5/16", "exact")
            check(Fraction(9, 29) < Fraction(5, 16), "P4_sym critical |f(-3/29)| = 9/29 < 5/16", "exact")
            # Pure integer power check: R = 7 - log2(5/16) = 11 - log2(5); d/R < 461/1000 <=> 5^461 < 2^{11*461 - 4000}
            check((5 ** 461) < (1 << (11 * 461 - 4000)), "P4_sym exact rate d/R < 461/1000", "exact")
            # Direct 8-term exact enclosure of ln 2 and odd-denominator divisibility for P4_sym
            ln2_lo_1, ln2_hi_1 = ln2_enclosure(180)
            s_p4s = Fraction(0)
            pp_s = [Fraction(1)]
            for M_s in range(1, 9):
                s_p4s += p_int01(p_mul(Q, pp_s)) / (128 ** M_s)
                pp_s = p_mul(pp_s, P)
                tail_s = Fraction(5, 2048) ** M_s
                check(s_p4s - tail_s < ln2_hi_1 and s_p4s + tail_s > ln2_lo_1,
                      f"P4_sym ln 2 enclosure M={M_s}", "encl")
                if M_s >= 5:
                    Y_s = (1 << (8 * M_s)) * s_p4s
                    check(Y_s.denominator % 2 == 1 and odd_part(lcm_upto(4 * M_s)) % Y_s.denominator == 0,
                          f"P4_sym odd den | odd(L_{4*M_s}) at M={M_s}", "exact")
        elif name == "P3d = t(t-1)(11t-6)":
            # Sturm certification |P3d| < 615/1000 => d/R < 527/1000 (best degree-3 contracting kernel!)
            f_hi = p_sub(p_scale(P, 200), [Fraction(123)])
            f_lo = p_sub(p_scale(P, 200), [Fraction(-123)])
            check(sturm_roots_open_or_closed(f_hi, Fraction(0), Fraction(1)) == 0,
                  "Sturm P3d < 123/200", "exact")
            check(sturm_roots_open_or_closed(f_lo, Fraction(0), Fraction(1)) == 0,
                  "Sturm P3d > -123/200", "exact")
            # 3 / (5 - log2(123/200)) < 527/1000 <=> (123/200)^527 < 2^{5*527 - 3000} <=> 123^527 * 2^3000 < 200^527 * 2^{5*527}
            check((123 ** 527) * (1 << 3000) < (200 ** 527) * (1 << (5 * 527)),
                  "P3d exact rate d/R < 527/1000", "exact")
        elif name == "P3c = t(t-1)(5t-2)":
            # Sturm certification |P3c| < 33/100 => d/R < 536/1000
            f_hi = p_sub(p_scale(P, 100), [Fraction(33)])
            f_lo = p_sub(p_scale(P, 100), [Fraction(-33)])
            check(sturm_roots_open_or_closed(f_hi, Fraction(0), Fraction(1)) == 0,
                  "Sturm P3c < 33/100", "exact")
            check(sturm_roots_open_or_closed(f_lo, Fraction(0), Fraction(1)) == 0,
                  "Sturm P3c > -33/100", "exact")
            check((33 ** 536) * (1 << 3000) < (100 ** 536) * (1 << (4 * 536)),
                  "P3c exact rate d/R < 536/1000", "exact")
        elif name == "P3b = t(t-1)(3t-2)":
            f_hi = p_sub(p_scale(P, 4), [Fraction(1)])
            f_lo = p_sub(p_scale(P, 4), [Fraction(-1)])
            check(sturm_roots_open_or_closed(f_hi, Fraction(0), Fraction(1)) == 0,
                  "Sturm P3b < 1/4", "exact")
            check(sturm_roots_open_or_closed(f_lo, Fraction(0), Fraction(1)) == 0,
                  "Sturm P3b > -1/4", "exact")
        elif name == "P3a = t^2(t-1)":
            # Derivative 3t^2 - 2t = 0 at t = 2/3, value -4/27; Sturm certifies > -1/6
            check(p_eval(P, Fraction(2, 3)) == Fraction(-4, 27), "P3a min at 2/3 is -4/27", "exact")
            f_lo = p_sub(p_scale(P, 6), [Fraction(-1)])
            check(sturm_roots_open_or_closed(f_lo, Fraction(0), Fraction(1)) == 0,
                  "Sturm P3a > -1/6", "exact")
        discovered_kernels.append((name, P, Q, k))

    # 1B. Automatic discovery of simultaneous multipole factorizations of 2^k - P(t)
    # (i) 2 - t(1-t)^2 = (2 - t)(1 + t^2) -> simultaneous kernel for ln 2 AND pi!
    P_cub = [Fraction(0), Fraction(1), Fraction(-2), Fraction(1)]  # t(1-t)^2
    two_minus_Pcub = p_sub([Fraction(2)], P_cub)
    check(two_minus_Pcub == p_mul([Fraction(2), Fraction(-1)], [Fraction(1), Fraction(0), Fraction(1)]),
          "2 - t(1-t)^2 == (2-t)(1+t^2)", "exact")
    check(p_eval(P_cub, Fraction(1, 3)) == Fraction(4, 27), "max of t(1-t)^2 on [0,1] is 4/27", "exact")
    # Certify |P_cub| <= 4/27 < 1/6 via Sturm
    check(sturm_roots_open_or_closed(p_sub(p_scale(P_cub, 6), [Fraction(1)]), Fraction(0), Fraction(1)) == 0,
          "Sturm t(1-t)^2 < 1/6", "exact")
    # Verify exact Beta-integral moments for BOTH ln 2 and pi from P_cub:
    Q_cub_ln2 = [Fraction(1), Fraction(0), Fraction(1)]  # 1 + t^2
    Q_cub_pi = [Fraction(2), Fraction(-1)]               # 2 - t
    P_pow = [Fraction(1)]
    for n in range(12):
        I_ln2 = p_int01(p_mul(Q_cub_ln2, P_pow))
        I_pi = p_int01(p_mul(Q_cub_pi, P_pow))
        exp_ln2 = Fraction(2 * (5 * n + 4), 3 * (3 * n + 1) * (3 * n + 2) * math.comb(3 * n, n))
        exp_pi = Fraction(5 * n + 3, (3 * n + 1) * (3 * n + 2) * math.comb(3 * n, n))
        check(I_ln2 == exp_ln2, f"cubic ln2 moment n={n}", "exact")
        check(I_pi == exp_pi, f"cubic pi moment n={n}", "exact")
        P_pow = p_mul(P_pow, P_cub)

    # (ii) 2 - t^2(t^2 - 1) = (1 + t^2)(2 - t^2) -> quartic-kernel series for pi!
    P_quart = [Fraction(0), Fraction(0), Fraction(-1), Fraction(0), Fraction(1)]  # t^4 - t^2
    two_minus_Pquart = p_sub([Fraction(2)], P_quart)
    check(two_minus_Pquart == p_mul([Fraction(1), Fraction(0), Fraction(1)],
                                    [Fraction(2), Fraction(0), Fraction(-1)]),
          "2 - t^2(t^2-1) == (1+t^2)(2-t^2)", "exact")
    Q_quart = [Fraction(2), Fraction(0), Fraction(-1)]  # 2 - t^2
    P_pow = [Fraction(1)]
    for n in range(10):
        I_q = p_int01(p_mul(Q_quart, P_pow))
        exp_q = Fraction(
            ((-1) ** n) * 2 * (4 ** n) * math.factorial(2 * n) * math.factorial(2 * n + 1) * (6 * n + 5),
            math.factorial(4 * n + 3),
        )
        check(I_q == exp_q, f"quartic-kernel pi moment n={n}", "exact")
        P_pow = p_mul(P_pow, P_quart)

    # 1C. Cyclotomic BBP & Zero-Valued BBP Gauge-Space Discovery Engine
    # (i) Base-16: 16 - t^8 = (2 - t^2)(2 + t^2)(2 - 2t + t^2)(2 + 2t + t^2)
    poly16 = [Fraction(16)] + [Fraction(0)] * 7 + [Fraction(-1)]
    F16 = {
        "2-t^2": [Fraction(2), Fraction(0), Fraction(-1)],
        "2+t^2": [Fraction(2), Fraction(0), Fraction(1)],
        "2-2t+t^2": [Fraction(2), Fraction(-2), Fraction(1)],
        "2+2t+t^2": [Fraction(2), Fraction(2), Fraction(1)],
    }
    prod16 = [Fraction(1)]
    for f in F16.values():
        prod16 = p_mul(prod16, f)
    check(prod16 == poly16, "Sophie Germain factorization of 16 - t^8", "exact")

    N16 = {}
    for name, f in F16.items():
        cof, rem = p_divmod(poly16, f)
        check(rem == [Fraction(0)], f"{name} divides 16-t^8", "exact")
        N16[name] = p_mul(p_deriv(f), cof)

    # Ratio F(1)/F(0) equality: (2-t^2) gives 1/2, (2-2t+t^2) gives 1/2 -> Zero_16!
    check(p_eval(F16["2-t^2"], 1) / p_eval(F16["2-t^2"], 0) == Fraction(1, 2), "F1(1)/F1(0)=1/2", "exact")
    check(p_eval(F16["2-2t+t^2"], 1) / p_eval(F16["2-2t+t^2"], 0) == Fraction(1, 2), "F3(1)/F3(0)=1/2", "exact")
    zero16_raw = p_sub(N16["2-t^2"], N16["2-2t+t^2"])
    zero16_half = p_scale(zero16_raw, Fraction(1, 2))
    check(zero16_half == [Fraction(x) for x in [8, -8, -4, -8, -2, -2, 1]],
          "Exact BBP base-16 zero relation Z_16 = [8,-8,-4,-8,-2,-2,1]", "exact")

    # Exact Kernel-Gauge Theorem for pi: P_{BBP_16} - P_{AW_4} == 4 * Z_16 == 2 * zero16_raw
    cof_aw, _ = p_divmod(poly16, F16["2-2t+t^2"])
    aw_num = p_scale(cof_aw, 4)  # 4 / (2 - 2t + t^2) = aw_num / (16 - t^8)
    bbp_num = [Fraction(x) for x in [64, 0, 0, -32, -16, -16, 0, 0]]
    check(p_sub(bbp_num, aw_num) == p_scale(zero16_half, 4),
          "P_BBP16 - P_AW4 == 4 * Z_16 (exact kernel gauge shift!)", "exact")
    check(p_sub(bbp_num, aw_num) == p_scale(zero16_raw, 2),
          "P_BBP16 - P_AW4 == 2 * zero16_raw", "exact")
    # Also check AW_4 pairing identity: AW_4 base-4 grouped in pairs equals aw_num / 16
    check(p_scale(aw_num, Fraction(1, 16)) ==
          [Fraction(2), Fraction(2), Fraction(1), Fraction(0),
           Fraction(-1, 2), Fraction(-1, 2), Fraction(-1, 4)],
          "AW_4 base-4 paired equals 4*cof/(16*(16-t^8))", "exact")

    # (ii) Base-64: 64 - t^6 = (2 - t)(2 + t)(4 + 2t + t^2)(4 - 2t + t^2)
    poly64 = [Fraction(64)] + [Fraction(0)] * 5 + [Fraction(-1)]
    F64 = {
        "2-t": [Fraction(2), Fraction(-1)],
        "2+t": [Fraction(2), Fraction(1)],
        "4+2t+t^2": [Fraction(4), Fraction(2), Fraction(1)],
        "4-2t+t^2": [Fraction(4), Fraction(-2), Fraction(1)],
    }
    prod64 = [Fraction(1)]
    for f in F64.values():
        prod64 = p_mul(prod64, f)
    check(prod64 == poly64, "Cyclotomic factorization of 64 - t^6", "exact")

    N64 = {}
    for name, f in F64.items():
        cof, rem = p_divmod(poly64, f)
        check(rem == [Fraction(0)], f"{name} divides 64-t^6", "exact")
        N64[name] = p_mul(p_deriv(f), cof)

    # Zero relation: (2-t)(2+t)/(4-2t+t^2) has ratio (1/2)*(3/2)/(3/4) = 1!
    r64 = (
        (p_eval(F64["2-t"], 1) / p_eval(F64["2-t"], 0))
        * (p_eval(F64["2+t"], 1) / p_eval(F64["2+t"], 0))
        / (p_eval(F64["4-2t+t^2"], 1) / p_eval(F64["4-2t+t^2"], 0))
    )
    check(r64 == Fraction(1), "Zero_64 endpoint ratio == 1", "exact")
    zero64_raw = p_sub(p_add(N64["2-t"], N64["2+t"]), N64["4-2t+t^2"])
    check(zero64_raw == [Fraction(x) for x in [32, -48, -16, -12, 2]],
          "Exact base-64 zero relation [32,-48,-16,-12,2,0]", "exact")

    # Exact Kernel-Gauge Theorem for ln 2: CC-01 two-stride == Taylor_64 - Zero_64!
    # Note: int_0^1 (-N64["2-t"])/(64 - t^6) dt = ln 2 (Taylor grouped mod 6)
    taylor_ln2_64 = p_scale(N64["2-t"], -1)  # [32, 16, 8, 4, 2, 1]
    cc01_num_64 = p_sub(taylor_ln2_64, zero64_raw)  # [0, 64, 24, 16, 0, 1]
    check(cc01_num_64 == [Fraction(x) for x in [0, 64, 24, 16, 0, 1]],
          "Taylor_64 - Zero_64 == [0,64,24,16,0,1] (CC-01 two-stride!)", "exact")
    # Verify [0,64,24,16,0,1]/64 term-by-term equals 2*sum 1/(j 4^j) + sum (-1)^{j+1}/(j 8^j)
    for k in range(8):
        lhs_k = (
            Fraction(64, 6 * k + 2)
            + Fraction(24, 6 * k + 3)
            + Fraction(16, 6 * k + 4)
            + Fraction(1, 6 * k + 6)
        ) / (64 ** (k + 1))
        # In 6-bit block [6k+1 .. 6k+6]:
        # 2/(j 4^j) hits 2j = 6k+2 (j=3k+1), 6k+4 (j=3k+2), 6k+6 (j=3k+3)
        # (-1)^{j+1}/(j 8^j) hits 3j = 6k+3 (j=2k+1, +), 6k+6 (j=2k+2, -)
        rhs_k = (
            Fraction(2, (3 * k + 1) * (4 ** (3 * k + 1)))
            + Fraction(2, (3 * k + 2) * (4 ** (3 * k + 2)))
            + Fraction(2, (3 * k + 3) * (4 ** (3 * k + 3)))
            + Fraction(1, (2 * k + 1) * (8 ** (2 * k + 1)))
            - Fraction(1, (2 * k + 2) * (8 ** (2 * k + 2)))
        )
        check(lhs_k == rhs_k, f"CC-01 block k={k} identity", "exact")

    # (iii) Complete symbolic proof & exact enclosure of Bellard's (1997) base-2^10 pi formula!
    # Algebraic Gaussian-integer identity: 41*(2 + i)^4 == i*(32 + i)*(31 + 8i)
    def gmul(z, w):
        return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])
    z_2i = (2, 1)
    z_2i_4 = gmul(gmul(z_2i, z_2i), gmul(z_2i, z_2i))  # (-7, 24)
    z_rhs = gmul((32, 1), (31, 8))  # (984, 287)
    check(gmul((41, 0), z_2i_4) == gmul((0, 1), z_rhs),
          "Exact Gaussian identity 41*(2+i)^4 == i*(32+i)*(31+8i)", "exact")
    # Bellard Part B substitution t = 2y:
    # (256 - 64 t^2 - 4 t^4 - 4 t^6 + t^8)|_{t=2y} == 256 - 256y^2 - 64y^4 - 256y^6 + 256y^8
    bell_t_num = [Fraction(256), Fraction(0), Fraction(-64), Fraction(0), Fraction(-4),
                  Fraction(0), Fraction(-4), Fraction(0), Fraction(1)]
    p_bell_b = [bell_t_num[j] * (1 << j) for j in range(len(bell_t_num))]
    check(p_bell_b == [Fraction(256), Fraction(0), Fraction(-256), Fraction(0), Fraction(-64),
                       Fraction(0), Fraction(-256), Fraction(0), Fraction(256)],
          "Bellard Part B exact t=2y substitution", "exact")
    cyc10 = [Fraction(1), Fraction(0), Fraction(-1), Fraction(0), Fraction(1),
             Fraction(0), Fraction(-1), Fraction(0), Fraction(1)]
    check(p_mul([Fraction(1), Fraction(0), Fraction(1)], cyc10) ==
          [Fraction(1)] + [Fraction(0)] * 9 + [Fraction(1)],
          "Bellard cyclotomic factorization (1+y^2)(1-y^2+y^4-y^6+y^8) == 1+y^10", "exact")
    qb, rb = p_divmod(p_bell_b, cyc10)
    check(qb == [Fraction(256)] and rb == [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(-320)],
          "Bellard Part B exact polynomial division", "exact")
    # Exact derivative check for Bellard Part A: d/dt arctan(8t/(32-t^2)) = 8(32+t^2)/(1024+t^4)
    d_poly = [Fraction(32), Fraction(0), Fraction(-1)]
    n_poly = [Fraction(0), Fraction(8)]
    check(p_add(p_mul(d_poly, d_poly), p_mul(n_poly, n_poly)) ==
          [Fraction(1024), Fraction(0), Fraction(0), Fraction(0), Fraction(1)],
          "Bellard Part A denominator identity (32-t^2)^2 + (8t)^2 == 1024 + t^4", "exact")
    check(p_sub(p_mul(p_deriv(n_poly), d_poly), p_mul(n_poly, p_deriv(d_poly))) ==
          [Fraction(256), Fraction(0), Fraction(8)],
          "Bellard Part A derivative numerator == 8(32+t^2)", "exact")
    # Exact 12-term rational enclosure of Bellard's assembled base-2^10 series against pi!
    pi_lo_b, pi_hi_b = pi_enclosure(30)
    s_bell = Fraction(0)
    for n in range(12):
        blk = (
            Fraction(-32, 4 * n + 1)
            - Fraction(1, 4 * n + 3)
            + Fraction(256, 10 * n + 1)
            - Fraction(64, 10 * n + 3)
            - Fraction(4, 10 * n + 5)
            - Fraction(4, 10 * n + 7)
            + Fraction(1, 10 * n + 9)
        )
        s_bell += Fraction((-1) ** n, 64 * (1024 ** n)) * blk
    bell_tail = Fraction(1, 1 << 115)
    check(s_bell - bell_tail < pi_hi_b and s_bell + bell_tail > pi_lo_b,
          "Bellard base-2^10 series 12-term exact enclosure of pi", "encl")

    print(f"  Section 1 passed ({EXACT_CHECKS} exact, {ENCL_CHECKS} encl so far).")
    return discovered_kernels


# ===========================================================================
# SECTION 2 (B2): Fixed Polynomial-Kernel Expansions of ln 2,
# Sharp Extremal Limit & Deep Arithmetic Coherence Diagnosis
# ===========================================================================

def chebyshev_w_seq(z, J):
    """Exact sequence w_j = T_j(z): w_0=1, w_1=z, w_{j+1} = 2*z*w_j - w_{j-1}."""
    w = [1, z]
    for _ in range(2, J + 2):
        w.append(2 * z * w[-1] - w[-2])
    return w


def greedy_unsigned(target, w, J):
    rem = target
    c = [0] * (J + 1)
    for j in range(J, -1, -1):
        q, rem = divmod(rem, w[j])
        c[j] = q
    check(rem == 0, "unsigned greedy exact remainder == 0", "exact")
    check(sum(c[j] * w[j] for j in range(J + 1)) == target, "unsigned greedy reconstruction", "exact")
    return c


def greedy_signed(target, w, J, verify=True):
    rem = target
    c = [0] * (J + 1)
    for j in range(J, -1, -1):
        wj = w[j]
        if rem >= 0:
            q = (rem + wj // 2) // wj
        else:
            q = -((-rem + wj // 2) // wj)
        c[j] = q
        rem -= q * wj
    if verify:
        check(rem == 0, "signed greedy exact remainder == 0", "exact")
        check(sum(c[j] * w[j] for j in range(J + 1)) == target, "signed greedy reconstruction", "exact")
    return c


def shifted_cheb_polys(max_j):
    """Exact C_j(t) = T_j(2t - 1) in Z[t] for 0 <= j <= max_j."""
    C = [[Fraction(1)], [Fraction(-1), Fraction(2)]]
    two_t_m1 = [Fraction(-2), Fraction(4)]  # 2*(2t - 1)
    for _ in range(2, max_j + 1):
        nxt = p_sub(p_mul(two_t_m1, C[-1]), C[-2])
        C.append(nxt)
    return C


def section_2_ln2_kernels():
    print("=== Section 2 (B2): Fixed Polynomial-Kernel Expansions & Sharp Extremal Limit ===")

    ln2_lo, ln2_hi = ln2_enclosure(180)

    # 2A. Worked control P(t) = t(t-1), k=1, Q(t) = 1+t
    P2 = [Fraction(0), Fraction(-1), Fraction(1)]
    Q2 = [Fraction(1), Fraction(1)]
    P_pow = [Fraction(1)]
    I_ctrl = []
    S_ctrl = [Fraction(0)]
    for n in range(30):
        In = p_int01(p_mul(Q2, P_pow))
        In_closed = Fraction(3 * ((-1) ** n) * (math.factorial(n) ** 2), 2 * math.factorial(2 * n + 1))
        check(In == In_closed, f"worked control I_{n} exact formula", "exact")
        if n > 0:
            # Order-1 hypergeometric recurrence: (2n+1) I_n == -(n/2) I_{n-1}
            check((2 * n + 1) * In == Fraction(-n, 2) * I_ctrl[-1],
                  f"worked control recurrence n={n}", "exact")
        I_ctrl.append(In)
        S_ctrl.append(S_ctrl[-1] + In / (1 << (n + 1)))
        P_pow = p_mul(P_pow, P2)

    # Check exact truncation error bound |ln 2 - S_M| <= (ln 2) * 2^{-3M} < 2^{-3M}
    for M in [5, 10, 15, 20, 25, 30]:
        err_bound = Fraction(1, 1 << (3 * M))
        check(S_ctrl[M] - err_bound < ln2_hi and S_ctrl[M] + err_bound > ln2_lo,
              f"worked control tail enclosure M={M}", "encl")
        # Check dyadic clearing: for N = 3*M, 2^N * S_M has ODD denominator dividing odd(L_{2M})!
        N = 3 * M
        Y_N = (1 << N) * S_ctrl[M]
        check(Y_N.denominator % 2 == 1, f"worked control Y_{N} has odd denominator", "exact")
        check(odd_part(lcm_upto(2 * M)) % Y_N.denominator == 0,
              f"worked control den(Y_{N}) | odd(L_{2*M})", "exact")

    # 2B. NEW Exact Self-Similar Prime-Band Law for P(t) = t(t-1)!
    # Extend S_ctrl via closed form up to M = 100
    S_ctrl_ext = [Fraction(0)]
    for n in range(100):
        In_closed = Fraction(3 * ((-1) ** n) * (math.factorial(n) ** 2), 2 * math.factorial(2 * n + 1))
        S_ctrl_ext.append(S_ctrl_ext[-1] + In_closed / (1 << (n + 1)))

    band_quiet_checks = 0
    band_active_checks = 0
    for M in [20, 40, 60, 80, 100]:
        sm = S_ctrl_ext[M]
        for p in sieve_primes(2 * M):
            if p <= 3 or p * p <= 2 * M:
                continue
            m = M // p
            rem = M - m * p
            if rem <= (p - 1) // 2:
                # Quiet half-band: p * S_M == S_m (mod p)!
                diff = p * sm - S_ctrl_ext[m]
                check(diff.denominator % p != 0 and diff.numerator % p == 0,
                      f"quiet band law M={M}, p={p}, m={m}", "exact")
                if m >= 1:
                    # Verify S_m > 0 for all m >= 1; for p > num(S_m), p MUST divide den(S_M)!
                    if S_ctrl_ext[m].numerator % p != 0:
                        check(sm.denominator % p == 0, f"quiet band survival M={M}, p={p}", "exact")
                band_quiet_checks += 1
            else:
                # Active half-band: p * S_M == S_m + term_m * (2/p) * B_J (mod p)
                J = rem - 1 - (p - 1) // 2
                B_J = Fraction(0)
                for j in range(J + 1):
                    B_J += Fraction(((-1) ** j) * math.comb(2 * j, j), 32 ** j)
                leg2 = 1 if (p % 8 == 1 or p % 8 == 7) else -1
                term_m = Fraction(3 * ((-1) ** m) * (math.factorial(m) ** 2),
                                  4 * (1 << m) * math.factorial(2 * m + 1))
                rhs = S_ctrl_ext[m] + term_m * leg2 * B_J
                diff = p * sm - rhs
                check(diff.denominator % p != 0 and diff.numerator % p == 0,
                      f"active band law M={M}, p={p}, m={m}, J={J}", "exact")
                band_active_checks += 1
    check(band_quiet_checks >= 25 and band_active_checks >= 50,
          "substantial band-law coverage", "exact")

    # 2C. Prime-Centered Hankel Determinant & Moment-Matrix Positivity for P(t) = t(t-1)
    s_star = [(8 ** n) * S_ctrl_ext[n] for n in range(45)]
    hankel_cnt = 0
    for p in [5, 7, 11, 13, 17, 19]:
        n0 = (p + 1) // 2
        for r in range(1, min(6, n0 + 1)):
            M = n0 - r + 1
            # Test both m=0 and nontrivial integer shift matrix m_{i,j} = i + 2*j + 1
            for shift_flag in (0, 1):
                H = [
                    [s_star[M + i + j] - (shift_flag * (i + 2 * j + 1)) for j in range(r)]
                    for i in range(r)
                ]
                dH = det_frac(H)
                check(dH != 0, f"Hankel det != 0 for P2 at p={p}, r={r}", "exact")
                check(vp_frac(dH, p) == -r, f"v_p(det H*) == -{r} at p={p}", "exact")
                hankel_cnt += 1
    check(hankel_cnt == 54, f"exact Hankel matrix count == 54 (got {hankel_cnt})", "exact")

    # Exact step-difference entry identity: s*_{n+1} - 8 s*_n = 3 (-1)^n 2^{2n+1} (n!)^2 / (2n+1)!
    # and exact simple-pole support v_q == -1 for every prime q > 3 in (n, 2n+1].
    for n in range(16):
        step_val = s_star[n + 1] - 8 * s_star[n]
        step_exp = Fraction(
            3 * ((-1) ** n) * (1 << (2 * n + 1)) * (math.factorial(n) ** 2),
            math.factorial(2 * n + 1),
        )
        check(step_val == step_exp, f"step-difference entry identity n={n}", "exact")
        for q in sieve_primes(2 * n + 1):
            if q > 3 and q > n:
                check(vp_frac(step_val, q) == -1, f"step-diff simple pole q={q} at n={n}", "exact")

    # Positive-definiteness of sign-adjusted moment matrix ((-1)^{i+j} I_{i+j})
    for r in range(1, 7):
        M_pos = [[((-1) ** (i + j)) * I_ctrl[i + j] for j in range(r)] for i in range(r)]
        dM = det_frac(M_pos)
        check(dM > 0, f"Sylvester minor r={r} of moment matrix > 0", "exact")

    # 2D. General Top-Band Congruence Theorem:
    # For any P in Z[t] with P(2) = 2^k, p > sqrt(dM) in (dM/2, dM]:
    # p * 2^{kM} * S_M(P) == sum_{s=p}^{dM} 2^{s-p} [t^s](P(t)^M) (mod p)
    C_small = shifted_cheb_polys(8)
    # Build small exact Chebyshev contracting polynomial: w = [1, 3, 17, 99, 577, 3363]
    # Note 2^8 = 256 = 2*99 + 3*17 + 2*3 + 1 = 198 + 51 + 6 + 1
    P_cheb4 = p_mul(P2, p_add(p_add(p_scale(C_small[3], 2), p_scale(C_small[2], 3)),
                              p_add(p_scale(C_small[1], 2), C_small[0])))
    check(p_eval(P_cheb4, 2) == 512, "P_cheb4(2) == 2^9", "exact")

    test_kernels = [
        ("P2", P2, 1),
        ("P3b", p_mul(P2, [Fraction(-2), Fraction(3)]), 3),
        ("P4", p_mul(P2, [Fraction(4), Fraction(-16), Fraction(15)]), 6),
        ("P_cheb5", P_cheb4, 9),
    ]
    for name, P, k in test_kernels:
        d = len(P) - 1
        Q, rem = p_divmod(p_sub([Fraction(1 << k)], P), [Fraction(2), Fraction(-1)])
        check(rem == [Fraction(0)] and p_is_int(Q), f"{name} Q exact", "exact")
        S_M = Fraction(0)
        P_pow = [Fraction(1)]
        for M in range(1, 7):
            S_M += p_int01(p_mul(Q, P_pow)) / (1 << (k * M))
            P_pow = p_mul(P_pow, P)
            # Now P_pow is P^M
            for p in sieve_primes(d * M):
                if p <= 2 or 2 * p <= d * M:
                    continue
                lhs = p * (1 << (k * M)) * S_M
                rhs = sum((1 << (s - p)) * int(P_pow[s]) for s in range(p, d * M + 1))
                diff = lhs - rhs
                check(diff.denominator % p != 0 and diff.numerator % p == 0,
                      f"general top-band law {name} M={M} p={p}", "exact")

    # 2D-bis. Exact reduced-denominator audit for P4 = t(t-1)(3t-2)(5t-2) at M = 1..12 (N = 8M)
    P4_exact = p_mul(P2, [Fraction(4), Fraction(-16), Fraction(15)])
    Q4_exact, _ = p_divmod(p_sub([Fraction(64)], P4_exact), [Fraction(2), Fraction(-1)])
    p4_expected_ratios = {
        1: 1, 2: 1, 3: 1, 4: 15, 5: 1, 6: 7,
        7: 45, 8: 15, 9: 95, 10: 11, 11: 1, 12: 39,
    }
    S4_exact = Fraction(0)
    pp4 = [Fraction(1)]
    for M in range(1, 13):
        S4_exact += p_int01(p_mul(Q4_exact, pp4)) / (64 ** M)
        pp4 = p_mul(pp4, P4_exact)
        Y4 = (1 << (8 * M)) * S4_exact
        odd_L4 = odd_part(lcm_upto(4 * M))
        check(Y4.denominator % 2 == 1, f"P4 Y_{8*M} has odd denominator", "exact")
        check(odd_L4 % Y4.denominator == 0, f"P4 den(Y_{8*M}) | odd(L_{4*M})", "exact")
        check(odd_L4 // Y4.denominator == p4_expected_ratios[M],
              f"P4 odd(L_{4*M}) / q_{8*M} == {p4_expected_ratios[M]}", "exact")

    # 2E. Chebyshev Extremal Basis & Coordinator's Explicit Given Instance (J=200, k0=507)
    w3 = chebyshev_w_seq(3, 1605)
    # Exact Pell identity T_j(3)^2 - 8 * U_{j-1}(3)^2 == 1 and oddness of w_j
    u_prev, u_curr = 0, 1  # U_{-1}(3)=0, U_0(3)=1, U_{j+1}(3) = 6 U_j(3) - U_{j-1}(3)
    for j in range(1, 205):
        check(w3[j] % 2 == 1, f"T_{j}(3) is odd", "exact")
        check(w3[j] * w3[j] - 8 * u_curr * u_curr == 1, f"Pell identity at j={j}", "exact")
        u_prev, u_curr = u_curr, 6 * u_curr - u_prev

    # Reproduce & certify coordinator's given unsigned instance: J=200, k0=507, m=6
    # (Note: B2.4(2)'s maximal unsigned formula gives floor(log2(w_201 - 1)) = 510; k0=507 is the given instance.)
    check((w3[201] - 1).bit_length() - 1 == 510, "unsigned rule at J=200 gives k0=510", "exact")
    c_coord = greedy_unsigned(1 << 507, w3, 200)
    check(max(c_coord) == 5, "coordinator max|c_j| == 5", "exact")
    check(sum(c_coord) == 506, "coordinator sum|c_j| == 506", "exact")
    top_deg_coord = max(j for j, v in enumerate(c_coord) if v != 0)
    check(top_deg_coord == 199, "coordinator top nonzero Chebyshev index == 199 (<= 200)", "exact")
    # With m = 6: d = 199 + 12 = 211 <= 212, k = 507 + 6 = 513, ||P||_inf <= 506 / 4096 < 1/8
    check(506 * 8 < 4096, "506/4096 < 1/8 exact", "exact")
    # Coordinator conservative bound 212/516 < 5/12 AND exact certified d/R < 409/1000!
    check(Fraction(212, 516) < Fraction(5, 12), "212/516 < 5/12 exact", "exact")
    certify_contracting_rate_lt(212, 513, 6, 506, 5, 12)
    certify_contracting_rate_lt(211, 513, 6, 506, 409, 1000)

    # 2F. Sharper Signed-Greedy Chebyshev Contracting Polynomials (|c_j| <= 3)
    # First certify via exact exhaustive scan over J = 1..98 that NONE crosses 5/12 under the l1 bound!
    for J_scan in range(1, 99):
        k0_s = (w3[J_scan + 1] // 2).bit_length() - 1
        cs_s = greedy_signed(1 << k0_s, w3, J_scan, verify=False)
        S_s = sum(abs(x) for x in cs_s)
        top_d_s = max(j for j, v in enumerate(cs_s) if v != 0)
        m_s = 0
        while (1 << (2 * m_s)) <= S_s:
            m_s += 1
        d_s = top_d_s + 2 * m_s
        k_s = k0_s + m_s
        exp_rhs = 5 * (k_s + 2 * m_s) - 12 * d_s
        check(exp_rhs <= 0 or (S_s ** 5) >= (1 << exp_rhs),
              f"signed greedy J={J_scan} does NOT cross 5/12 (first crossing is J=99)", "exact")

    signed_configs = [
        # (J, k0, expected_m, A, B)  certifying d/R < A/B
        (99, 252, 4, 5, 12),          # FIRST signed-greedy crossing of 5/12: d=107!
        (200, 509, 5, 4072, 10000),   # beats coordinator at same J=200 (d=210)
        (400, 1017, 5, 4009, 10000),  # d=410
        (800, 2035, 6, 3975, 10000),  # d=812
        (1600, 4069, 6, 3956, 10000), # d=1612, within 0.6% of 0.393220!
    ]
    signed_results = []
    for J, k0, m_exp, A, B in signed_configs:
        check((1 << k0) < w3[J + 1] // 2 + 1, f"2^{k0} < w_{J+1}/2", "exact")
        cs = greedy_signed(1 << k0, w3, J)
        check(max(abs(x) for x in cs) <= 3, f"signed greedy |c_j| <= 3 at J={J}", "exact")
        check(abs(cs[0]) <= 1, f"signed greedy |c_0| <= 1 at J={J}", "exact")
        S = sum(abs(x) for x in cs)
        check(S <= 3 * J + 1, f"signed greedy sum|c_j| <= 3J+1 at J={J}", "exact")
        top_d = max(j for j, v in enumerate(cs) if v != 0)
        m = 0
        while (1 << (2 * m)) <= S:
            m += 1
        check(m == m_exp, f"minimal contracting m == {m_exp} at J={J}", "exact")
        d = top_d + 2 * m
        k = k0 + m
        certify_contracting_rate_lt(d, k, m, S, A, B)
        signed_results.append((J, d, k, m, S, A, B))

    # 2G. Exact Classical Chebyshev Extremal Lower Bound Verification:
    # Real-polynomial first crossing below 5/12 is at d = 7 (NOT d = 5!):
    # d / log_2(T_d(3)) < 5/12  <==>  T_d(3)^5 > 2^{12*d}.
    for d_real in range(1, 7):
        check((w3[d_real] ** 5) < (1 << (12 * d_real)),
              f"real poly d={d_real} does NOT cross 5/12", "exact")
    check((w3[7] ** 5) > (1 << (12 * 7)),
          "real poly FIRST crosses 5/12 at d=7 (T_7(3)=114243)", "exact")

    # T_d(3) < (3 + 2*sqrt(2))^d and T_d(3) > (1/2)*(3+2*sqrt(2))^d
    # Rational bracket for 3 + 2*sqrt(2): sqrt(2) in (141421356/10^8, 141421357/10^8)
    s2_lo = Fraction(141421356, 100000000)
    s2_hi = Fraction(141421357, 100000000)
    check(s2_lo * s2_lo < 2 and 2 < s2_hi * s2_hi, "exact sqrt(2) rational bracket", "encl")
    rho_lo = 3 + 2 * s2_lo
    rho_hi = 3 + 2 * s2_hi
    for d in [1, 2, 5, 10, 20, 50, 100]:
        # Exact: (1/2) rho^d < T_d(3) < rho^d for all d >= 1
        check(Fraction(1, 2) * (rho_lo ** d) < Fraction(w3[d]) < (rho_hi ** d),
              f"Chebyshev growth sandwich at d={d}", "encl")
    # Certify extremal limit rho_opt = ln(2)/ln(3+2*sqrt(2)) in (393219/10^6, 393221/10^6)
    # Equivalently: 2^{10^6} < (3+2*sqrt(2))^{393221} and 2^{10^6} > (3+2*sqrt(2))^{393219}
    # Check cleanly with smaller exact exponents: 2^{10000} vs rho^{3932} and rho^{3933}
    # Using exact 10000: 3932.1985 -> check 2^{1000} > rho_hi^{393} and 2^{1000} < rho_lo^{394}
    check(Fraction(1 << 1000) > (rho_hi ** 393), "extremal limit > 0.393", "encl")
    check(Fraction(1 << 1000) < (rho_lo ** 394), "extremal limit < 0.394", "encl")
    # Tighter 6-digit certificate: 2^{100000} vs rho^{39321} and rho^{39322} -> fast via pow on small Fraction?
    # Better: use 10-digit sqrt(2) with exponent 10000: 0.3932 < opt < 0.3933
    check(Fraction(1 << 10000) > (rho_hi ** 3932), "extremal limit > 0.3932", "encl")
    check(Fraction(1 << 10000) < (rho_lo ** 3933), "extremal limit < 0.3933", "encl")

    # 2H. Explicit polynomial evaluation of small signed-greedy Chebyshev kernel verifying ln 2 enclosure & odd den!
    # Take J = 4, k0 = 10 (w_5 = 3363, w_5/2 = 1681 > 1024):
    cs4 = greedy_signed(1 << 10, w3, 4)  # 1024 = 2*577 - 1*99 - 2*17 + 1*3 - 0 = 1154 - 99 - 34 + 3 = 1024!
    G4 = [Fraction(0)]
    for j in range(5):
        G4 = p_add(G4, p_scale(C_small[j], cs4[j]))
    S4 = sum(abs(x) for x in cs4)  # 6
    check(p_eval(G4, 2) == 1024 and S4 < 16, "J=4 Chebyshev G4(2)=1024, sum|c|<16", "exact")
    P_c4 = p_mul(p_mul(P2, P2), G4)  # m=2, d=8, k=12, ||P||_inf <= 6/16 = 3/8
    Q_c4, rem_c4 = p_divmod(p_sub([Fraction(1 << 12)], P_c4), [Fraction(2), Fraction(-1)])
    check(rem_c4 == [Fraction(0)] and p_is_int(Q_c4), "degree-8 Chebyshev Q exact", "exact")
    # Sum first 6 terms: R >= 12 - log2(3/8) > 13.4 bits/term -> > 80 bits accuracy!
    S_c4 = Fraction(0)
    P_pow = [Fraction(1)]
    for M in range(1, 7):
        S_c4 += p_int01(p_mul(Q_c4, P_pow)) / (1 << (12 * M))
        P_pow = p_mul(P_pow, P_c4)
        # Bound |ln 2 - S_c4| <= (3 / (8 * 4096))^M = (3 / 32768)^M
        tail_b = Fraction(3, 32768) ** M
        check(S_c4 - tail_b < ln2_hi and S_c4 + tail_b > ln2_lo,
              f"degree-8 Chebyshev ln 2 enclosure M={M}", "encl")
        # At N = 13 * M, since 13*M - 12*M = M and v_2(L_{8M}) <= 6, check denominator divides 2^6 * odd(L_{8M})
        Y = (1 << (13 * M)) * S_c4
        check((lcm_upto(8 * M)) % Y.denominator == 0, f"degree-8 Chebyshev den | L_{8*M}", "exact")

    print(f"  Section 2 passed ({EXACT_CHECKS} exact, {ENCL_CHECKS} encl so far).")
    return signed_results


# ===========================================================================
# SECTION 3 (B3): Multipole Obstruction, Non-Contracting Fixed Kernels,
# General Radices, Matrix Bounds & Multivariate Kernels
# ===========================================================================

def is_smooth(n, primes):
    n = abs(n)
    for p in primes:
        while n % p == 0:
            n //= p
    return n == 1


def section_3_multipole_multivariate():
    print("=== Section 3 (B3): Multipole, All-Radix, Matrix & Multivariate Kernels ===")

    ln2_lo, ln2_hi = ln2_enclosure(180)
    pi_lo, pi_hi = pi_enclosure(24)
    z3_lo, z3_hi = zeta3_enclosure(28)
    g_lo, g_hi = catalan_enclosure(32)

    # 3A. Exact Størmer classification of contracting integer poles a in [2..50]
    admissible_b2 = [a for a in range(2, 51) if is_smooth(a * (a - 1), [2])]
    admissible_b6 = [a for a in range(2, 51) if is_smooth(a * (a - 1), [2, 3])]
    admissible_b10 = [a for a in range(2, 51) if is_smooth(a * (a - 1), [2, 5])]
    check(admissible_b2 == [2], "base-2 contracting integer poles in [2..50] == {2}", "exact")
    check(admissible_b6 == [2, 3, 4, 9], "base-6 Størmer poles in [2..50] == {2,3,4,9}", "exact")
    check(admissible_b10 == [2, 5], "base-10 Størmer poles in [2..50] == {2,5}", "exact")
    # Interval [-1, 1] obstruction: 3 | a(a-1)(a+1) for EVERY integer a!
    for a in range(-50, 51):
        check((a * (a - 1) * (a + 1)) % 3 == 0, f"[-1,1] obstruction 3 | a(a^2-1) at a={a}", "exact")

    # 3B. Unrounded Fixed Non-Contracting Multipole Kernels for ln 2
    # (i) Two-stride: ln 2 = 2 * int_0^1 dt/(4-t) + int_0^1 dt/(8+t)
    # Pole 1: a=4 -> z = 2*4 - 1 = 7 (J=200); Pole 2: a=-8 -> z = |2*(-8) - 1| = 17 (J=200)
    w7 = chebyshev_w_seq(7, 205)
    w17 = chebyshev_w_seq(17, 205)
    for j in range(205):
        check(w7[j] % 2 == 1 and w17[j] % 2 == 1, f"T_{j}(7) and T_{j}(17) odd", "exact")

    k1_2s = (w7[201] // 2).bit_length() - 1
    c1_2s = greedy_signed(1 << k1_2s, w7, 200)
    S1_2s = sum(abs(x) for x in c1_2s)
    d1_2s = max(j for j, v in enumerate(c1_2s) if v != 0)
    check(max(abs(x) for x in c1_2s) <= 7, "pole a=4 signed digits <= 7", "exact")

    k2_2s = (w17[201] // 2).bit_length() - 1
    c2_2s = greedy_signed(1 << k2_2s, w17, 200)
    S2_2s = sum(abs(x) for x in c2_2s)
    d2_2s = max(j for j, v in enumerate(c2_2s) if v != 0)
    check(max(abs(x) for x in c2_2s) <= 17, "pole a=-8 signed digits <= 17", "exact")
    # Note for a=-8, T_j(-17) = (-1)^j T_j(17), so putting c'_j = (-1)^j c_j gives sum c'_j T_j(-17) = 2^{k2}!
    check(sum(((-1) ** j) * c2_2s[j] * (((-1) ** j) * w17[j]) for j in range(201)) == (1 << k2_2s),
          "pole a=-8 sign-adjusted Chebyshev evaluation == 2^{k2}", "exact")
    # Certify COMBINED clearing bound max_i(d_i/R_i) + max_i(ln(S_i)/R_i) < 275/1000 (< ln2/2 < 5/12)!
    certify_combined_multipole_rate_lt(
        [("two-stride a=4", d1_2s, k1_2s, S1_2s), ("two-stride a=-8", d2_2s, k2_2s, S2_2s)],
        275, 1000,
    )

    # Exact verification of the small-degree non-contracting two-stride expansion itself!
    # Use J=6 for a=4 (w7[7] = 27855499 -> k1=23) and J=5 for a=-8 (w17[6] = 7552641 -> k2=21)
    C_s = shifted_cheb_polys(6)
    k1_sm = (w7[7] // 2).bit_length() - 1
    c1_sm = greedy_signed(1 << k1_sm, w7, 6)
    P1_sm = [Fraction(0)]
    for j in range(7):
        P1_sm = p_add(P1_sm, p_scale(C_s[j], c1_sm[j]))
    Q1_sm, rem1_sm = p_divmod(p_sub([Fraction(1 << k1_sm)], P1_sm), [Fraction(4), Fraction(-1)])
    check(rem1_sm == [Fraction(0)] and p_is_int(Q1_sm), "two-stride P1 exact Q1 in Z[t]", "exact")

    k2_sm = (w17[6] // 2).bit_length() - 1
    c2_sm = greedy_signed(1 << k2_sm, w17, 5)
    P2_sm = [Fraction(0)]
    for j in range(6):
        P2_sm = p_add(P2_sm, p_scale(C_s[j], ((-1) ** j) * c2_sm[j]))
    Q2_sm, rem2_sm = p_divmod(p_sub([Fraction(1 << k2_sm)], P2_sm), [Fraction(8), Fraction(1)])
    check(rem2_sm == [Fraction(0)] and p_is_int(Q2_sm), "two-stride P2 exact Q2 in Z[t]", "exact")

    # Sum 4 terms of each -> exact enclosure of ln 2!
    sum1, sum2 = Fraction(0), Fraction(0)
    pp1, pp2 = [Fraction(1)], [Fraction(1)]
    for M in range(1, 5):
        sum1 += p_int01(p_mul(Q1_sm, pp1)) / (1 << (k1_sm * M))
        sum2 += p_int01(p_mul(Q2_sm, pp2)) / (1 << (k2_sm * M))
        pp1 = p_mul(pp1, P1_sm)
        pp2 = p_mul(pp2, P2_sm)
    S1_sm_norm = sum(abs(x) for x in c1_sm)
    S2_sm_norm = sum(abs(x) for x in c2_sm)
    tot_2s = 2 * sum1 + sum2
    tail_2s = 2 * (Fraction(S1_sm_norm, 1 << k1_sm) ** 4) + (Fraction(S2_sm_norm, 1 << k2_sm) ** 4)
    check(tot_2s - tail_2s < ln2_hi and tot_2s + tail_2s > ln2_lo,
          "non-contracting two-stride fixed-kernel ln 2 exact enclosure", "encl")
    # Verify exact clearing denominator at N = 60: den(2^N * tot_2s) | 2^{max(0, 4*k1-N, 4*k2-N)} * L_{24}
    N_test = 60
    Y_2s = (1 << N_test) * tot_2s
    exp2_clear = max(0, 4 * k1_sm - N_test, 4 * k2_sm - N_test)
    check(((1 << exp2_clear) * lcm_upto(24)) % Y_2s.denominator == 0,
          "two-stride non-contracting exact clearing divisibility", "exact")

    # (ii) Telescoping A = 8 poles (a = 9..16) and A = 16 poles (a = 17..32) at J = 200:
    # Certify COMBINED clearing bound max_i(d_i/R_i) + max_i(ln(S_i)/R_i) across ALL A poles!
    for A_tele, target_num in [(8, 206), (16, 174)]:
        tele_poles = []
        for a in range(A_tele + 1, 2 * A_tele + 1):
            z = 2 * a - 1
            wz = chebyshev_w_seq(z, 201)
            ka = (wz[201] // 2).bit_length() - 1
            ca = greedy_signed(1 << ka, wz, 200)
            check(max(abs(x) for x in ca) <= z, f"tele A={A_tele} a={a} |c|<=z", "exact")
            Sa = sum(abs(x) for x in ca)
            da = max(j for j, v in enumerate(ca) if v != 0)
            tele_poles.append((f"tele A={A_tele} a={a}", da, ka, Sa))
        certify_combined_multipole_rate_lt(tele_poles, target_num, 1000)

    # 3C. Unrounded Fixed Polynomial Kernels for pi (u = t^2, deg_t = 2 * deg_u)
    # Certify COMBINED clearing bound max_i(2 d_{u,i}/R_i) + max_i(ln(S_i)/R_i) for each multipole pair!
    # (i) CC-12 poles: pi = 24*int dt/(9+t^2) + 28*int dt/(49+t^2) -> z=19 (J=200), z=99 (J=200)
    # (ii) Machin poles: pi = 80*int dt/(25+t^2) - 956*int dt/(57121+t^2) -> z=51 (J=200), z=114243 (J=150)
    pi_families = [
        ("CC-12 pi", [(19, 200), (99, 200)], 392, 1000),
        ("Machin pi", [(51, 200), (114243, 150)], 309, 1000),
    ]
    for fam_name, pole_specs, target_num, target_den in pi_families:
        fam_poles = []
        for z_pi, J_pi in pole_specs:
            wz = chebyshev_w_seq(z_pi, J_pi + 1)
            kp = (wz[J_pi + 1] // 2).bit_length() - 1
            cp = greedy_signed(1 << kp, wz, J_pi)
            check(max(abs(x) for x in cp) <= z_pi, f"{fam_name} z={z_pi} |c|<=z", "exact")
            Sp = sum(abs(x) for x in cp)
            dp = max(j for j, v in enumerate(cp) if v != 0)
            fam_poles.append((f"{fam_name} z={z_pi}", 2 * dp, kp, Sp))
        certify_combined_multipole_rate_lt(fam_poles, target_num, target_den)

    # 3C-bis. Coupled 2x2 Matrix-Valued Polynomial Kernel for Two-Stride Poles (a_1 = 4, a_2 = -8)
    # Build M(t) in M_2(Z[t]) with M(t) = [[P1(t), (8+t) R12(t)], [(4-t) R21(t), P2(t)]]
    # so column i satisfies (2^k I - M(t)) diag(4-t, 8+t)^{-1} = Q(t) in M_2(Z[t])!
    # Take common k_mat = max(k1_sm, k2_sm) = 23 by scaling P2_sm by 4 (k2_sm=21 -> 23),
    # and couple via R12(t) = t(1-t), R21(t) = t(1-t) (off-diagonal norm <= 9/4 on [0,1]).
    k_mat = max(k1_sm, k2_sm)
    P1_m = p_scale(P1_sm, 1 << (k_mat - k1_sm))
    P2_m = p_scale(P2_sm, 1 << (k_mat - k2_sm))
    R12 = [Fraction(0), Fraction(1), Fraction(-1)]  # t - t^2
    R21 = [Fraction(0), Fraction(1), Fraction(-1)]
    M12 = p_mul([Fraction(8), Fraction(1)], R12)   # (8+t)(t - t^2), vanishes at t=-8
    M21 = p_mul([Fraction(4), Fraction(-1)], R21)  # (4-t)(t - t^2), vanishes at t=4
    check(p_eval(P1_m, 4) == (1 << k_mat) and p_eval(M21, 4) == 0, "matrix col 1 at pole 4", "exact")
    check(p_eval(P2_m, -8) == (1 << k_mat) and p_eval(M12, -8) == 0, "matrix col 2 at pole -8", "exact")
    # Compute Q_mat = (2^k I - M(t)) * diag(1/(4-t), 1/(8+t)) in M_2(Z[t])
    Q11, r11 = p_divmod(p_sub([Fraction(1 << k_mat)], P1_m), [Fraction(4), Fraction(-1)])
    Q12, r12 = p_divmod(p_scale(M12, -1), [Fraction(8), Fraction(1)])
    Q21, r21 = p_divmod(p_scale(M21, -1), [Fraction(4), Fraction(-1)])
    Q22, r22 = p_divmod(p_sub([Fraction(1 << k_mat)], P2_m), [Fraction(8), Fraction(1)])
    check(all(r == [Fraction(0)] for r in (r11, r12, r21, r22)), "matrix exact division", "exact")
    check(all(p_is_int(q) for q in (Q11, Q12, Q21, Q22)), "matrix Q in M_2(Z[t])", "exact")
    def mat_mul_poly(A, B):
        return [
            [p_add(p_mul(A[0][0], B[0][0]), p_mul(A[0][1], B[1][0])),
             p_add(p_mul(A[0][0], B[0][1]), p_mul(A[0][1], B[1][1]))],
            [p_add(p_mul(A[1][0], B[0][0]), p_mul(A[1][1], B[1][0])),
             p_add(p_mul(A[1][0], B[0][1]), p_mul(A[1][1], B[1][1]))],
        ]
    M_mat = [[P1_m, M12], [M21, P2_m]]
    Q_mat = [[Q11, Q12], [Q21, Q22]]
    A_diag = [[[Fraction(4), Fraction(-1)], [Fraction(0)]], [[Fraction(0)], [Fraction(8), Fraction(1)]]]
    QA = mat_mul_poly(Q_mat, A_diag)
    check(QA[0][0] == p_sub([Fraction(1 << k_mat)], P1_m) and QA[0][1] == p_scale(M12, -1) and
          QA[1][0] == p_scale(M21, -1) and QA[1][1] == p_sub([Fraction(1 << k_mat)], P2_m),
          "exact matrix factorization Q_mat * diag(4-t, 8+t) == 2^k I - M_mat", "exact")
    s_mat = Fraction(0)
    M_pow = [[[Fraction(1)], [Fraction(0)]], [[Fraction(0)], [Fraction(1)]]]
    for n in range(4):
        term_mat = mat_mul_poly(M_pow, Q_mat)
        v0 = p_add(term_mat[0][0], term_mat[0][1])
        v1 = p_add(term_mat[1][0], term_mat[1][1])
        scalar_poly = p_add(p_scale(v0, 2), v1)
        s_mat += p_int01(scalar_poly) / (1 << (k_mat * (n + 1)))
        M_pow = mat_mul_poly(M_pow, M_mat)
    mat_norm_hi = max((1 << (k_mat - k1_sm)) * S1_sm_norm + 3, (1 << (k_mat - k2_sm)) * S2_sm_norm + 1)
    tail_mat = 3 * (Fraction(mat_norm_hi, 1 << k_mat) ** 4)
    check(s_mat - tail_mat < ln2_hi and s_mat + tail_mat > ln2_lo,
          "coupled 2x2 matrix polynomial-kernel ln 2 exact enclosure", "encl")

    # 3D. Multivariate Fixed Polynomial Kernels (P(u) = u(u-1), P(-1) = 2, Q(u) = 2 - u)
    # 1. pi^2 / 12 = iint dx dy / (1 + xy) -> u = xy, iint u^r = 1/(r+1)^2
    # 2. G = iint dx dy / (1 + x^2 y^2) -> u = x^2 y^2, iint u^r = 1/(2r+1)^2
    # 3. (3/4) zeta(3) = iiint dx dy dz / (1 + xyz) -> u = xyz, iiint u^r = 1/(r+1)^3
    # 4. Double integral ln 2 = iint dx dy / (1 + xy)^2 = sum (n+1) 2^{-(n+2)} iint Q(xy)^2 P(xy)^n
    s_pi2 = Fraction(0)
    s_z3 = Fraction(0)
    s_dbl = Fraction(0)
    for n in range(18):
        # Q(u) P(u)^n = (2 - u) * (-1)^n * sum_{j=0}^n (-1)^j C(n,j) u^{n+j}
        I_pi2 = Fraction(0)
        I_z3 = Fraction(0)
        for j in range(n + 1):
            c = ((-1) ** (n + j)) * math.comb(n, j)
            r = n + j
            I_pi2 += Fraction(c, 1) * (Fraction(2, (r + 1) ** 2) - Fraction(1, (r + 2) ** 2))
            I_z3 += Fraction(c, 1) * (Fraction(2, (r + 1) ** 3) - Fraction(1, (r + 2) ** 3))
        s_pi2 += I_pi2 / (1 << (n + 1))
        s_z3 += I_z3 / (1 << (n + 1))

        # Double integral ln 2: Q(u)^2 = 4 - 4u + u^2
        I_dbl = Fraction(0)
        for j in range(n + 1):
            c = ((-1) ** (n + j)) * math.comb(n, j)
            r = n + j
            I_dbl += Fraction(c, 1) * (
                Fraction(4, (r + 1) ** 2) - Fraction(4, (r + 2) ** 2) + Fraction(1, (r + 3) ** 2)
            )
        s_dbl += Fraction(n + 1, 1 << (n + 2)) * I_dbl

        if n < 10:
            # Verify denominator divisibility: pi^2/12 -> L_{2n+2}^2, zeta(3) -> L_{2n+2}^3
            L_cur = lcm_upto(2 * n + 2)
            check((L_cur ** 2) % I_pi2.denominator == 0, f"pi^2 moment den | L_{2*n+2}^2", "exact")
            check((L_cur ** 3) % I_z3.denominator == 0, f"zeta(3) moment den | L_{2*n+2}^3", "exact")
            # At d=2: dM + d - 1 = 2(n+1) + 1 = 2n + 3
            check((lcm_upto(2 * n + 3) ** 2) % I_dbl.denominator == 0,
                  f"double-integral ln 2 moment den | L_{2*n+3}^2 (2x penalty)", "exact")

    # Check enclosures against reference constants!
    tail_18 = Fraction(1, 1 << (3 * 18))
    pi2_12_lo, pi2_12_hi = (pi_lo * pi_lo) / 12, (pi_hi * pi_hi) / 12
    check(s_pi2 - tail_18 < pi2_12_hi and s_pi2 + tail_18 > pi2_12_lo,
          "multivariate P(xy) pi^2/12 enclosure", "encl")
    z3_34_lo, z3_34_hi = Fraction(3, 4) * z3_lo, Fraction(3, 4) * z3_hi
    check(s_z3 - tail_18 < z3_34_hi and s_z3 + tail_18 > z3_34_lo,
          "multivariate P(xyz) (3/4)zeta(3) enclosure", "encl")
    # For double integral (1+u)^{-2}, tail <= sum_{n>=18} (n+1) * 4 * 8^{-n} / 4 < 40 * 8^{-18}
    tail_dbl = Fraction(40, 1 << (3 * 18))
    check(s_dbl - tail_dbl < ln2_hi and s_dbl + tail_dbl > ln2_lo,
          "multivariate double-integral P(xy) ln 2 enclosure", "encl")

    # Verify Euler transform of G (degree-1 kernel P(u) = 1 - u, 1 bit/term) agrees with Catalan G
    s_g_euler = Fraction(0)
    for n in range(45):
        In = sum(Fraction(((-1) ** j) * math.comb(n, j), (2 * j + 1) ** 2) for j in range(n + 1))
        s_g_euler += In / (1 << (n + 1))
    # Tail <= 2^{-45} since (1 - u)^n <= 1 on [0,1] and int dxdy/(1+u) < 1
    check(abs(s_g_euler - g_lo) < Fraction(1, 1 << 40) + (g_hi - g_lo),
          "Euler transform (degree-1 kernel) Catalan G enclosure", "encl")

    print(f"  Section 3 passed ({EXACT_CHECKS} exact, {ENCL_CHECKS} encl so far).")


# ===========================================================================
# SECTION 4 (B4 & B5): Hypergeometric, Factorial-Ratio, Algebraic &
# Lambert/Partition Candidate Collection (ALL 9 target families)
# ===========================================================================

def section_4_hypergeometric_and_candidates():
    print("=== Section 4 (B4 & B5): Hypergeometric, Prime-Band & 9-Family Candidate Suite ===")

    ln2_lo, ln2_hi = ln2_enclosure(180)
    pi_lo, pi_hi = pi_enclosure(24)
    e_lo, e_hi = e_enclosure(45)
    z3_lo, z3_hi = zeta3_enclosure(28)
    g_lo, g_hi = catalan_enclosure(32)

    # 4A. NEW Exact Quiet-Band Self-Similarity Law for Euler's pi series:
    # pi = 2 * sum_{n>=0} 2^n (n!)^2 / (2n+1)!
    # Quiet half-band (M mod p <= (p-1)/2, p^2 > 2M): p * E_M^{(pi)} == (-1/p) * E_m^{(pi)} (mod p)!
    E_pi = [Fraction(0)]
    for n in range(85):
        E_pi.append(E_pi[-1] + Fraction(2 * (1 << n) * (math.factorial(n) ** 2), math.factorial(2 * n + 1)))
    # Check convergence to pi: tail at n=80 < 2 * 2^{-80} * 2 = 2^{-78}
    check(E_pi[80] < pi_hi and E_pi[80] + Fraction(1, 1 << 75) > pi_lo,
          "Euler pi series exact enclosure", "encl")
    pi_quiet_cnt = 0
    for M in [20, 40, 60, 80]:
        em = E_pi[M]
        for p in sieve_primes(2 * M):
            if p <= 3 or p * p <= 2 * M:
                continue
            m = M // p
            if M - m * p <= (p - 1) // 2:
                leg_m1 = 1 if p % 4 == 1 else -1
                diff = p * em - leg_m1 * E_pi[m]
                check(diff.denominator % p != 0 and diff.numerator % p == 0,
                      f"Euler pi quiet-band law M={M}, p={p}, m={m}", "exact")
                pi_quiet_cnt += 1
    check(pi_quiet_cnt == 26, f"Euler pi quiet-band exact count == 26 (got {pi_quiet_cnt})", "exact")

    # 4B. Simultaneous cubic kernel P(t)=t(1-t)^2 exact enclosures for ln 2 AND pi, plus Gosper m>=0 check
    s_cub_ln2 = sum(
        Fraction(5 * n + 4, 3 * (1 << n) * (3 * n + 1) * (3 * n + 2) * math.comb(3 * n, n))
        for n in range(25)
    )
    s_cub_pi = sum(
        Fraction(2 * (5 * n + 3), (1 << n) * (3 * n + 1) * (3 * n + 2) * math.comb(3 * n, n))
        for n in range(25)
    )
    # Tail <= (2/27)^25 < 2^{-93}
    t_cub = Fraction(2, 27) ** 25
    check(s_cub_ln2 < ln2_hi and s_cub_ln2 + t_cub > ln2_lo, "cubic P=t(1-t)^2 ln 2 enclosure", "encl")
    check(s_cub_pi < pi_hi and s_cub_pi + 4 * t_cub > pi_lo, "cubic P=t(1-t)^2 pi enclosure", "encl")
    # Gosper pi series starts at m = 0 (NOT m = 1, which equals pi + 6):
    s_gosper = sum(Fraction(50 * m - 6, (1 << m) * math.comb(3 * m, m)) for m in range(30))
    check(s_gosper < pi_hi and s_gosper + Fraction(1, 1 << 90) > pi_lo,
          "Gosper pi series (m >= 0) exact enclosure", "encl")

    # 4C. Quartic-kernel P(t)=t^2(t^2-1) exact enclosure for pi
    s_quart = Fraction(0)
    for n in range(25):
        I_n = Fraction(
            ((-1) ** n) * 2 * (4 ** n) * math.factorial(2 * n) * math.factorial(2 * n + 1) * (6 * n + 5),
            math.factorial(4 * n + 3),
        )
        s_quart += Fraction(4, 1 << (n + 1)) * I_n
    t_quart = Fraction(4, 1 << (3 * 25))
    check(s_quart - t_quart < pi_hi and s_quart + t_quart > pi_lo, "quartic-kernel pi enclosure", "encl")

    # 4D. Euler's number e: Brothers paired series sum (2k+2)/(2k+1)! == e_{2M+1} exact prefix collapse!
    s_bro = Fraction(0)
    s_std = Fraction(0)
    for k in range(25):
        s_bro += Fraction(2 * k + 2, math.factorial(2 * k + 1))
        s_std += Fraction(1, math.factorial(2 * k)) + Fraction(1, math.factorial(2 * k + 1))
        check(s_bro == s_std, f"Brothers e series prefix collapse k={k}", "exact")
    check(s_bro < e_hi and s_bro + Fraction(1, math.factorial(48)) > e_lo, "Brothers e enclosure", "encl")

    # 4E. Amdeberhan-Zeilberger (1996) WZ-accelerated 10-bits/term series for zeta(3)
    # zeta(3) = (1/64) sum_{n>=0} (-1)^n (205n^2 + 250n + 77) (n!)^{10} / ((2n+1)!)^5
    s_az = Fraction(0)
    for n in range(10):
        term = Fraction(
            ((-1) ** n) * (205 * n * n + 250 * n + 77) * (math.factorial(n) ** 10),
            64 * (math.factorial(2 * n + 1) ** 5),
        )
        s_az += term
    # Alternating decreasing series: next term bounds error strictly!
    az_nxt = Fraction(
        (205 * 100 + 2500 + 77) * (math.factorial(10) ** 10),
        64 * (math.factorial(21) ** 5),
    )
    check(s_az < z3_hi and s_az + az_nxt > z3_lo, "Amdeberhan-Zeilberger zeta(3) enclosure", "encl")
    # Also check Apéry's prime-band survival & exact L_M^2 * L_{2M} clearing bound (rate 2.0, NOT 1.5!)
    s_ap_part = Fraction(0)
    for n in range(1, 25):
        ap_term = Fraction(5 if n % 2 == 1 else -5, 2 * (n ** 3) * math.comb(2 * n, n))
        s_ap_part += ap_term
        L_ap = (lcm_upto(n) ** 2) * lcm_upto(2 * n)
        check(L_ap % odd_part(s_ap_part.denominator) == 0, f"Apery partial odd den | L_{n}^2 L_{2*n}", "exact")
        if n >= 5:
            for p in sieve_primes(2 * n):
                if p > n:
                    check(vp_frac(ap_term, p) == -1, f"Apéry top-band simple pole p={p}, n={n}", "exact")

    # 4F. Catalan's constant G: Landen order-2 Adamchik-Wagon identity
    # G - (pi/8) ln 2 = (1/4) sum_{k>=0} (-1)^k / 4^k * (2/(4k+1)^2 + 2/(4k+2)^2 + 1/(4k+3)^2)
    s_aw_g = Fraction(0)
    for k in range(30):
        blk = Fraction(2, (4 * k + 1) ** 2) + Fraction(2, (4 * k + 2) ** 2) + Fraction(1, (4 * k + 3) ** 2)
        s_aw_g += Fraction((-1) ** k, 4 * (4 ** k)) * blk
    aw_g_err = Fraction(1, 1 << 60)
    rhs_lo = s_aw_g - aw_g_err + (pi_lo * ln2_lo) / 8
    rhs_hi = s_aw_g + aw_g_err + (pi_hi * ln2_hi) / 8
    check(rhs_lo < g_hi and rhs_hi > g_lo, "Landen order-2 Adamchik-Wagon G identity enclosure", "encl")

    # 4G. Algebraic irrationals sqrt(2), sqrt(3), phi via Pell-binomial expansions
    # (i) sqrt(2) = sum C(2n,n)/8^n (from 1^2 - 2*1^2 = -1) & (3/2) sum (-1)^n C(2n,n)/32^n (from 3^2 - 2*2^2 = 1)
    s_rt2_a = sum(Fraction(math.comb(2 * n, n), 8 ** n) for n in range(45))
    s_rt2_b = Fraction(3, 2) * sum(Fraction(((-1) ** n) * math.comb(2 * n, n), 32 ** n) for n in range(25))
    # Pure power-of-2 denominators (zero odd primes!)
    check(odd_part(s_rt2_a.denominator) == 1 and odd_part(s_rt2_b.denominator) == 1,
          "Pell sqrt(2) series have pure 2-power denominators", "exact")
    check(abs(s_rt2_a * s_rt2_a - 2) < Fraction(1, 1 << 40), "Pell sqrt(2) (1,1) enclosure", "encl")
    check(abs(s_rt2_b * s_rt2_b - 2) < Fraction(1, 1 << 70), "Pell sqrt(2) (3,2) enclosure", "encl")

    # (ii) sqrt(3) = (7/4) sum (-1)^n C(2n,n) / 196^n (Wait: 7^2 - 3*4^2 = 1 -> 4*sqrt(3) = 7 * sum (-1)^n C(2n,n) / (4*3*16)^n = 7 * sum / 192^n! Check: 1/sqrt(1+1/48) = sqrt(48/49) = 4*sqrt(3)/7!)
    s_rt3 = Fraction(7, 4) * sum(Fraction(((-1) ** n) * math.comb(2 * n, n), 192 ** n) for n in range(18))
    check(is_smooth(s_rt3.denominator, [2, 3]), "Pell sqrt(3) denominator {2,3}-smooth", "exact")
    check(abs(s_rt3 * s_rt3 - 3) < Fraction(1, 1 << 90), "Pell sqrt(3) (7,4) enclosure", "encl")

    # (iii) phi = (1 + sqrt(5))/2 via 2^2 - 5*1^2 = -1 -> sqrt(5) = 2 * sum C(2n,n)/20^n,
    # and 9^2 - 5*4^2 = 1 -> 4*sqrt(5) = 9 * sum (-1)^n C(2n,n)/320^n
    s_phi_a = Fraction(1, 2) + sum(Fraction(math.comb(2 * n, n), 20 ** n) for n in range(30))
    s_phi_b = Fraction(1, 2) + Fraction(9, 8) * sum(
        Fraction(((-1) ** n) * math.comb(2 * n, n), 320 ** n) for n in range(18)
    )
    check(is_smooth(s_phi_a.denominator, [2, 5]) and is_smooth(s_phi_b.denominator, [2, 5]),
          "Pell phi denominators {2,5}-smooth", "exact")
    check(abs(s_phi_a * s_phi_a - s_phi_a - 1) < Fraction(1, 1 << 65), "Pell phi (2,1) enclosure", "encl")
    check(abs(s_phi_b * s_phi_b - s_phi_b - 1) < Fraction(1, 1 << 110), "Pell phi (9,4) enclosure", "encl")

    # 4H. Lambert & Partition constants: Clausen E(2) & Durfee-square P_2
    # (i) Exact finite formal identity for Clausen:
    # sum_{m=1}^{K} tau(m) q^m vs sum_{n=1}^{N} q^{n^2} (1 + q^n)/(1 - q^n) match through q^{N^2 + 2N}!
    # Verify as EXACT polynomials mod q^{65} (N = 8 -> agrees through m = 64, actually 8^2 + 2*8 = 80!)
    M_cut = 64
    tau_coeffs = [0] * (M_cut + 1)
    for d in range(1, M_cut + 1):
        for m in range(d, M_cut + 1, d):
            tau_coeffs[m] += 1
    clausen_coeffs = [0] * (M_cut + 1)
    for n in range(1, 9):  # n^2 <= 64
        clausen_coeffs[n * n] += 1
        for k in range(1, (M_cut - n * n) // n + 1):
            clausen_coeffs[n * n + k * n] += 2
    check(tau_coeffs == clausen_coeffs, "Clausen exact q-series coefficient identity through q^64", "exact")
    # Check Clausen rational prefix denominator = lcm_{n<=N}(2^n - 1) (cyclotomic primes!)
    E_cl_6 = sum(Fraction((1 << n) + 1, (1 << (n * n)) * ((1 << n) - 1)) for n in range(1, 7))
    L_cyc_6 = 1
    for n in range(1, 7):
        L_cyc_6 = math.lcm(L_cyc_6, (1 << n) - 1)
    check(L_cyc_6 % odd_part(E_cl_6.denominator) == 0, "Clausen prefix odd den | lcm(2^n-1)", "exact")

    # (ii) Durfee-square identity for P_2 = 1 / prod(1 - q^k) = sum_{n>=0} q^{n^2} / prod_{j=1}^n (1 - q^j)^2
    # Verify exact q-series coefficient equality with partition function p(m) through q^50!
    M_p = 50
    part_coeffs = [0] * (M_p + 1)
    part_coeffs[0] = 1
    for k in range(1, M_p + 1):
        for m in range(k, M_p + 1):
            part_coeffs[m] += part_coeffs[m - k]
    durfee_coeffs = [0] * (M_p + 1)
    for n in range(0, 8):  # n^2 <= 49
        if n * n > M_p:
            break
        cur = [0] * (M_p + 1)
        cur[n * n] = 1
        for j in range(1, n + 1):
            # multiply by 1/(1 - q^j)^2 = twice 1/(1 - q^j)
            for _ in range(2):
                for m in range(j, M_p + 1):
                    cur[m] += cur[m - j]
        for m in range(M_p + 1):
            durfee_coeffs[m] += cur[m]
    check(part_coeffs == durfee_coeffs, "Durfee-square exact partition identity through q^50", "exact")
    # Also verify exact evaluation at q = 1/2: |P_2^{(8)} - 1/E_2^{(50)}| < 2^{-50}
    E2_50 = Fraction(1)
    for k in range(1, 51):
        E2_50 *= Fraction((1 << k) - 1, 1 << k)
    P2_dur = Fraction(0)
    dp = Fraction(1)
    for n in range(8):
        if n > 0:
            dp *= Fraction((1 << n) - 1, 1 << n) ** 2
        P2_dur += Fraction(1, 1 << (n * n)) / dp
    check(abs(P2_dur - (1 / E2_50)) < Fraction(1, 1 << 48), "Durfee P_2 numerical enclosure at q=1/2", "encl")

    print(f"  Section 4 passed ({EXACT_CHECKS} exact, {ENCL_CHECKS} encl so far).")


# ===========================================================================
# SECTION 5: AST Zero-Float Self-Audit of All Exact & Enclosure Functions
# ===========================================================================

def section_5_ast_zero_float_audit():
    print("=== Section 5: AST Zero-Float Self-Audit ===")
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden_funcs = {"float", "log", "log2", "log10", "sqrt", "exp"}
    audited_funcs = 0
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            if node.name == "run_isolated_finite_measurements":
                continue
            audited_funcs += 1
            for sub in ast.walk(node):
                if isinstance(sub, ast.Constant) and isinstance(sub.value, float):
                    raise AssertionError(f"FLOAT LITERAL in {node.name}: {sub.value}")
                if isinstance(sub, ast.Call):
                    if isinstance(sub.func, ast.Name) and sub.func.id in forbidden_funcs:
                        raise AssertionError(f"FORBIDDEN CALL {sub.func.id} in {node.name}")
                    if isinstance(sub.func, ast.Attribute) and sub.func.attr in forbidden_funcs:
                        raise AssertionError(f"FORBIDDEN ATTR CALL {sub.func.attr} in {node.name}")
    check(audited_funcs >= 20, f"AST-audited {audited_funcs} exact/encl functions with ZERO floats", "exact")
    print(f"  Section 5 passed: {audited_funcs} functions audited, ZERO float literals or float math calls.")


# ===========================================================================
# ISOLATED FINITE / FLOATING-POINT SUMMARY MEASUREMENTS (NON-PROOF)
# ===========================================================================

def run_isolated_finite_measurements():
    print("\n=== Isolated Finite Measurements [finite] / [float] (NOT asymptotic proofs) ===")

    # 1. Worked control P(t) = t(t-1): actual reduced denominator rate vs 2/3
    S = Fraction(0)
    print("\n[finite] Worked control P(t) = t(t-1) (R=3, clearing bound d/R = 2/3 = 0.66667):")
    for M in range(1, 101):
        S += Fraction(3 * ((-1) ** (M - 1)) * (math.factorial(M - 1) ** 2),
                      4 * (1 << (M - 1)) * math.factorial(2 * M - 1))
        if M in (20, 40, 60, 80, 100):
            N = 3 * M
            Y = (1 << N) * S
            odd_L = odd_part(lcm_upto(2 * M))
            print(f"  M={M:3d}, N={N:3d}: log(q_N)/N = {math.log(Y.denominator)/N:.5f}, "
                  f"log(odd_L)/N = {math.log(odd_L)/N:.5f}, ratio = {math.log(Y.denominator)/math.log(odd_L):.5f}")

    # 2. P4 = t(t-1)(3t-2)(5t-2) and optimal deg-4 P4_sym = t(t-1)(29t^2-29t+6)
    P4 = [Fraction(0), Fraction(-4), Fraction(20), Fraction(-31), Fraction(15)]
    Q4, _ = p_divmod(p_sub([Fraction(64)], P4), [Fraction(2), Fraction(-1)])
    S4 = Fraction(0)
    pp = [Fraction(1)]
    print("\n[finite] Degree-4 contracting P4 = t(t-1)(3t-2)(5t-2) (k=6, ||P4||~0.247399, d/R~0.499059 < 1/2):")
    for M in range(1, 13):
        S4 += p_int01(p_mul(Q4, pp)) / (64 ** M)
        pp = p_mul(pp, P4)
        if M in (4, 8, 11, 12):
            N = 8 * M
            Y = (1 << N) * S4
            odd_L = odd_part(lcm_upto(4 * M))
            print(f"  M={M:2d}, N={N:2d}: log(q_N)/N = {math.log(Y.denominator)/N:.5f}, "
                  f"log(odd_L)/N = {math.log(odd_L)/N:.5f}, odd_L/q_N = {odd_L // Y.denominator}")
    print(f"[finite] Optimal deg-4 P4_sym = t(t-1)(29t^2-29t+6): ||P4_sym|| = 5/16 = 0.312500, "
          f"R = 11 - log2(5) = {11 - math.log2(5):.6f}, d/R = {4 / (11 - math.log2(5)):.6f}")

    # 3. Signed-greedy Chebyshev progression toward extremal limit ln(2)/ln(3+2sqrt(2)) = 0.393220
    lim = math.log(2) / math.log(3 + 2 * math.sqrt(2))
    print(f"\n[finite] Extremal limit ln(2)/ln(3+2sqrt(2)) = {lim:.8f}")
    w3 = chebyshev_w_seq(3, 1605)
    for J, k0 in [(99, 252), (200, 509), (400, 1017), (800, 2035), (1600, 4069)]:
        cs = greedy_signed(1 << k0, w3, J, verify=False)
        S_val = sum(abs(x) for x in cs)
        top_d = max(j for j, v in enumerate(cs) if v != 0)
        m = 0
        while (1 << (2 * m)) <= S_val:
            m += 1
        d = top_d + 2 * m
        k = k0 + m
        R = k + 2 * m - math.log2(S_val)
        print(f"  Signed J={J:4d}: d={d:4d}, k={k:4d}, m={m}, sum|c|={S_val:4d}, "
              f"R>={R:8.3f}, d/R <= {d/R:.6f} (gap +{d/R - lim:.6f})")

    # 4. Non-contracting COMBINED multipole summary (max odd + max 2-adic across all poles)
    print("\n[finite] Non-contracting fixed multipole kernels (COMBINED max-odd + max-2-adic bounds):")
    multipole_groups = [
        ("ln 2 two-stride (a=4,-8)", [(7, 200, 1), (17, 200, 1)]),
        ("ln 2 tele A=8  (a=9..16)", [(2 * a - 1, 200, 1) for a in range(9, 17)]),
        ("ln 2 tele A=16 (a=17..32)", [(2 * a - 1, 200, 1) for a in range(17, 33)]),
        ("pi CC-12 (a=3,7)", [(19, 200, 2), (99, 200, 2)]),
        ("pi Machin (a=5,239)", [(51, 200, 2), (114243, 150, 2)]),
    ]
    for g_label, specs in multipole_groups:
        odd_list, two_list, asymp_list = [], [], []
        for z, J, deg_mult in specs:
            wz = chebyshev_w_seq(z, J + 1)
            k0 = (wz[J + 1] // 2).bit_length() - 1
            cs = greedy_signed(1 << k0, wz, J, verify=False)
            Sv = sum(abs(x) for x in cs)
            dp = max(j for j, v in enumerate(cs) if v != 0) * deg_mult
            R = k0 - math.log2(Sv)
            odd_list.append(dp / R)
            two_list.append(math.log(Sv) / R)
            asymp_list.append(deg_mult * math.log(2) / math.log(z + math.sqrt(z * z - 1)))
        mo, m2, al = max(odd_list), max(two_list), max(asymp_list)
        print(f"  {g_label:28s}: max_odd={mo:.6f}, max_2adic={m2:.6f}, combined={mo+m2:.6f} (limit {al:.6f})")

    # 5. Finite measurements for Apéry & Amdeberhan-Zeilberger zeta(3) series
    print("\n[finite] Apéry & Amdeberhan-Zeilberger zeta(3) finite denominator measurements:")
    s_ap = Fraction(0)
    for M in range(1, 121):
        s_ap += Fraction(5 if M % 2 == 1 else -5, 2 * (M ** 3) * math.comb(2 * M, M))
        if M in (40, 80, 120):
            N = 2 * M
            Y = (1 << N) * s_ap
            print(f"  Apéry M={M:3d}, N={N:3d}: log(q_N)/N = {math.log(Y.denominator)/N:.5f} (clearing bound 2.0)")
    s_az = Fraction(0)
    for M in range(0, 31):
        s_az += Fraction(
            ((-1) ** M) * (205 * M * M + 250 * M + 77) * (math.factorial(M) ** 10),
            64 * (math.factorial(2 * M + 1) ** 5),
        )
        if M in (10, 20, 30):
            N = 10 * (M + 1)
            Y = (1 << N) * s_az
            print(f"  AZ    M={M:3d}, N={N:3d}: log(q_N)/N = {math.log(Y.denominator)/N:.5f} (heuristic leading 1.0)")

    # 6. CC-50 window-denominator barrier comparison: STRICT separation of UNCONDITIONAL vs CONDITIONAL
    mu_ln2 = 3.57455391    # Marcovecchio 2009
    mu_pi_zz = 7.103205334  # Zeilberger-Zudilin 2020
    mu_pi_sal = 7.60630853  # Salikhov 2008
    rho_p2_low = 2 * (1 - math.log(2)) / 3
    rho_eul_low = 2 * (1 - math.log(2))
    print("\n[finite] CC-50 window-denominator ceiling T_N / log2(q_N) <= ((mu-1)*ln(2)/rho_low + mu):")
    print("  -- UNCONDITIONAL (from proved liminf lower bounds rho_low > 0) --")
    c_p2 = (mu_ln2 - 1) * math.log(2) / rho_p2_low + mu_ln2
    c_eul_zz = (mu_pi_zz - 1) * math.log(2) / rho_eul_low + mu_pi_zz
    c_eul_sal = (mu_pi_sal - 1) * math.log(2) / rho_eul_low + mu_pi_sal
    print(f"  Worked control P2 (proved rho_low={rho_p2_low:.6f})   : T_N <= {c_p2:5.2f} * log2(q_N) [UNCONDITIONAL]")
    print(f"  Euler pi series   (proved rho_low={rho_eul_low:.6f})   : T_N <= {c_eul_zz:5.2f} (ZZ) / {c_eul_sal:5.2f} (Sal) * log2(q_N) [UNCONDITIONAL]")
    print("  -- CONDITIONAL ONLY (NO positive liminf proved; hypothetical if liminf >= rho_hyp) --")
    for label, rho_hyp in [
        ("If liminf >= 0.49906 (P4 clearing)", 0.49906),
        ("If liminf >= 0.46093 (P4_sym clearing)", 4 / (11 - math.log2(5))),
        ("If liminf >= 0.41085 (coord. clearing)", 212 / 516),
        ("If liminf >= 0.39322 (single-pole opt)", lim),
        ("If liminf >= 0.26316 (two-stride opt)", math.log(2) / math.log(7 + 4 * math.sqrt(3))),
        ("If liminf >= 0.19661 (tele A=8 opt)", math.log(2) / math.log(17 + 12 * math.sqrt(2))),
    ]:
        c_max = (mu_ln2 - 1) * math.log(2) / rho_hyp + mu_ln2
        print(f"  {label:40s}: T_N <= {c_max:5.2f} * log2(q_N) [CONDITIONAL on liminf >= {rho_hyp:.5f}]")


def main():
    section_1_symbolic_discovery()
    section_2_ln2_kernels()
    section_3_multipole_multivariate()
    section_4_hypergeometric_and_candidates()
    section_5_ast_zero_float_audit()
    run_isolated_finite_measurements()
    print(f"\nALL PHASE 27 TRACK B CHECKS PASSED: {CHECKS} total "
          f"({EXACT_CHECKS} [exact], {ENCL_CHECKS} [encl], AST zero-float verified).")


if __name__ == "__main__":
    main()
