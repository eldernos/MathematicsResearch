#!/usr/bin/env python3
"""
Phase 27 Track D — Algebraic Irrationals and Quadratic-Field Representation Search (D1–D6).

Strict evidence separation:
  - Sections D1–D6: pure exact int / fractions.Fraction arithmetic ([exact]) plus
    exact outward-certified rational enclosures ([encl]) with ZERO floating-point
    operations or literals inside any [exact] / [encl] verification function.
  - Final section ([finite] / [float]): clearly isolated finite measurements that
    bear on no asymptotic limit.

Standard library only. Run with:
    python -B scripts/phase27_algebraic_quadratic.py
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
# Exact int / Fraction primitives (ZERO floats)
# ===========================================================================

def s2(n):
    return bin(abs(n)).count("1")


def vp_int(n, p):
    assert n != 0
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def odd_part(n):
    assert n != 0
    n = abs(n)
    while (n & 1) == 0:
        n >>= 1
    return n


def mult_order(a, m):
    """Exact multiplicative order of a mod m (gcd(a, m) == 1)."""
    if m == 1:
        return 1
    assert math.gcd(a, m) == 1
    cur = a % m
    k = 1
    while cur != 1:
        cur = (cur * a) % m
        k += 1
    return k


def naf_digits(n):
    """Canonical Reitwiesner NAF of integer n as list of (-1, 0, 1) from LSB."""
    sign = 1
    if n < 0:
        sign = -1
        n = -n
    digs = []
    while n > 0:
        if n & 1:
            d = 2 - (n & 3)  # +1 if n ≡ 1 (mod 4), -1 if n ≡ 3 (mod 4)
            n -= d
            digs.append(sign * d)
        else:
            digs.append(0)
        n >>= 1
    return digs


def naf_weight(n):
    return sum(1 for d in naf_digits(n) if d != 0)


def exact_det_frac(mat):
    """Exact Bareiss fraction-free determinant of a matrix of Fractions."""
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
    prev_piv = 1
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
                assert num % prev_piv == 0
                A[i][j] = num // prev_piv
            A[i][k] = 0
        prev_piv = pk
    det_int = sign * A[n - 1][n - 1]
    den_prod = 1
    for d in row_dens:
        den_prod *= d
    return Fraction(det_int, den_prod)


def exact_discrepancy_finite(pts):
    """Exact extreme interval discrepancy D_N of a finite list of Fractions in [0, 1)."""
    n = len(pts)
    assert n >= 1
    s = sorted(pts)
    # D_N = max(max_{i} (i+1)/n - s_i, max_{i} s_i - i/n) + max of opposite side:
    # Actually extreme interval discrepancy over all [u, v) in [0, 1] is:
    # sup_{u<v} |F([u,v)) - (v-u)| = max(0, max_{j} G_j^+ - min_{i} G_i^-)
    # Wait: for left-closed right-open [u, v):
    # G(t) = #{x < t}/n - t. At each point x_i (with multiplicity), left limit is i/n - x_i
    # and right limit is (i+1)/n - x_i. Also at t=0: G(0)=0, at t=1: G(1)=0.
    # For any 0 <= u < v <= 1, F([u, v)) - (v - u) = G(v) - G(u), so
    # sup_{0<=u<v<=1} |G(v) - G(u)| = sup_{t in [0,1]} G(t) - inf_{t in [0,1]} G(t)
    # = max(0, max_i ((i+1)/n - s_i)) - min(0, min_i (i/n - s_i)).
    hi = Fraction(0)
    lo = Fraction(0)
    for i, x in enumerate(s):
        r_val = Fraction(i + 1, n) - x
        l_val = Fraction(i, n) - x
        if r_val > hi:
            hi = r_val
        if l_val < lo:
            lo = l_val
    return hi - lo


def periodic_orbit_base2(r):
    """For reduced rational r = a/q with q odd, return its exact periodic base-2 orbit."""
    r = r - math.floor(r)
    q = r.denominator
    assert q % 2 == 1
    pts = []
    seen = set()
    cur = r
    while cur not in seen:
        seen.add(cur)
        pts.append(cur)
        cur = (2 * cur) % 1
    return pts


def sigma1_exact_rat(r, N):
    """Exact minimal base-2 signed-digit complexity sigma_1(r; N) via tail-constrained DP.

    An admissible representation r - sum_{m>=1} a_m 2^{-m} in Z with a_m in {-1, 0, 1}
    has carry states delta_m = 2^m sum_{k>m} (a_k - d_k) 2^{-k} in {-1, 0}, and
    a_m = d_m + 2 delta_{m-1} - delta_m (with delta_0 in {-1, 0} free, and final
    delta_N admissible iff t_N + delta_N in [-1, 1], which holds for both -1 and 0
    when t_N = {2^N r} in (0, 1), and for t_N = 0: delta_N in {-1, 0} both give 0 or -1 in [-1,1]).
    Wait: check t_N = 0! For a_m in {-1,0,1}, sum_{j>=1} a_{N+j} 2^{-j} can equal any
    value in [-1, 1], INCLUDING -1 (all -1s) and 0 (all 0s) and +1 (all +1s)!
    So delta_N in {-1, 0} is ALWAYS extendable! Wait: what about delta_0 in {-1, 0, 1}?
    If t_0 = {r} = 0, delta_0 = +1 gives r + 1 = 1 = 0.111... Wait: let's track
    exact signed remainder intervals directly: y_0 = {r} - delta_0 in [-1, 1], so
    delta_0 in {0, 1} if {r} > 0 (so {r} - delta_0 in (-1, 1)) and {-1, 0, 1} if {r} == 0.
    Equivalently: states are c in {-1, 0, 1} where prefix value is floor(2^n r) + c,
    meaning residual 2^n r - (floor(2^n r) + c) = {2^n r} - c must lie in [-1, 1].
    """
    r0 = r - math.floor(r)
    # Generate first N binary digits and fractional parts t_n = {2^n r}
    digs = []
    ts = [r0]
    cur = r0
    for _ in range(N):
        cur2 = 2 * cur
        d = 1 if cur2 >= 1 else 0
        digs.append(d)
        cur = cur2 - d
        ts.append(cur)
    INF = 10**9
    # State c in {-1, 0, 1} represents offset: X_n = floor(2^n r) + c, residual = t_n - c in [-1, 1]
    # At n = 0: X_0 = c, residual = t_0 - c in [-1, 1]
    dp = {}
    for c in (-1, 0, 1):
        if -1 <= ts[0] - c <= 1:
            dp[c] = 0
        else:
            dp[c] = INF
    for n in range(N):
        d = digs[n]
        ndp = {-1: INF, 0: INF, 1: INF}
        for c_prev, cost in dp.items():
            if cost >= INF:
                continue
            for a in (-1, 0, 1):
                # X_{n+1} = 2 X_n + a = 2 floor(2^n r) + 2 c_prev + a
                # floor(2^{n+1} r) = 2 floor(2^n r) + d
                # so c_next = 2 c_prev + a - d
                c_next = 2 * c_prev + a - d
                if c_next in (-1, 0, 1) and -1 <= ts[n + 1] - c_next <= 1:
                    nc = cost + (1 if a != 0 else 0)
                    if nc < ndp[c_next]:
                        ndp[c_next] = nc
        dp = ndp
    return min(dp.values())


def quad_cmp_zero(u, v, D):
    """Exact sign (-1, 0, +1) of u + v * sqrt(D) for Fractions u, v and nonsquare int D > 0."""
    if u == 0 and v == 0:
        return 0
    if u >= 0 and v >= 0:
        return 1
    if u <= 0 and v <= 0:
        return -1
    # Opposite signs: compare u^2 vs D * v^2
    lhs = u * u
    rhs = D * v * v
    if u > 0:  # v < 0
        return 1 if lhs > rhs else -1
    else:  # u < 0, v > 0
        return 1 if rhs > lhs else -1


def quad_gt(u1, v1, u2, v2, D):
    return quad_cmp_zero(u1 - u2, v1 - v2, D) > 0


def quad_lt(u1, v1, u2, v2, D):
    return quad_cmp_zero(u1 - u2, v1 - v2, D) < 0


def quad_floor_mul(M, D):
    """Exact floor(M * sqrt(D)) for int M >= 0, nonsquare int D > 0."""
    return math.isqrt(M * M * D)


def quad_turn_dist(M, D):
    """Return exact (u, v) representing ||M * sqrt(D)|| = u + v * sqrt(D) in (0, 1/2)."""
    fl = quad_floor_mul(M, D)
    # Candidate 1: M*sqrt(D) - fl = (-fl) + M*sqrt(D)
    # Candidate 2: (fl + 1) - M*sqrt(D) = (fl + 1) + (-M)*sqrt(D)
    # Compare M*sqrt(D) - fl < 1/2 iff (2*fl + 1) > 2*M*sqrt(D) iff (2*fl+1)^2 > 4*M^2*D
    if (2 * fl + 1) ** 2 > 4 * M * M * D:
        return (Fraction(-fl), Fraction(M))
    else:
        return (Fraction(fl + 1), Fraction(-M))


def cf_sqrt(D):
    """Exact periodic continued fraction of sqrt(D) = [a0; bar(a1, ..., aL)]."""
    a0 = math.isqrt(D)
    assert a0 * a0 < D
    m, d, a = 0, 1, a0
    period = []
    while True:
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d
        period.append(a)
        if a == 2 * a0:
            break
    return a0, period


def cf_convergents_fract_sqrt(D, count):
    """Return (a_list, p_list, q_list) for alpha = {sqrt(D)} = [0; a_1, a_2, ...].

    Indexing:
      q_0 = 1, p_0 = 0
      q_1 = a_1, p_1 = 1
      q_{n} = a_n q_{n-1} + q_{n-2}, p_n = a_n p_{n-1} + p_{n-2} (n >= 2)
    Here a_list[k] = a_{k+1} for k >= 0.
    """
    _, per = cf_sqrt(D)
    L = len(per)
    a_list = [per[k % L] for k in range(count)]
    p = [0, 1]
    q = [1, a_list[0]]
    for k in range(1, count):
        a_next = a_list[k]
        p.append(a_next * p[-1] + p[-2])
        q.append(a_next * q[-1] + q[-2])
    return a_list, p, q


def ostrowski_encode(M, a_list, q_list):
    """Exact greedy Ostrowski representation M = sum_{j>=0} c_{j+1} q_j."""
    assert M >= 0
    if M == 0:
        return []
    # Find largest j with q_j <= M
    j = 0
    while q_list[j + 1] <= M:
        j += 1
    coeffs = [0] * (j + 1)
    rem = M
    for idx in range(j, -1, -1):
        c = rem // q_list[idx]
        coeffs[idx] = c
        rem -= c * q_list[idx]
    assert rem == 0
    # Verify legality: 0 <= c_1 < a_1, 0 <= c_{i+1} <= a_{i+1}, c_{i+1} == a_{i+1} => c_i == 0
    assert 0 <= coeffs[0] < a_list[0]
    for i in range(1, len(coeffs)):
        assert 0 <= coeffs[i] <= a_list[i]
        if coeffs[i] == a_list[i]:
            assert coeffs[i - 1] == 0
    return coeffs


def legendre_symbol(a, p):
    """Exact Legendre symbol (a/p) for odd prime p."""
    assert p > 2
    a %= p
    if a == 0:
        return 0
    r = pow(a, (p - 1) // 2, p)
    return 1 if r == 1 else -1


def sieve_primes(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i : limit + 1 : i] = bytearray(len(range(i * i, limit + 1, i)))
    return [i for i in range(2, limit + 1) if sieve[i]]


SMALL_PRIMES = sieve_primes(10000)


def factor_int_exact(n):
    """Exact deterministic prime factorization for n <= 10^18 (trial + deterministic MR + Pollard rho)."""
    assert n >= 1
    n_orig = n
    factors = {}
    for p in SMALL_PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            factors[p] = e
    if n == 1:
        return factors

    def is_prime_mr(m):
        if m < 2:
            return False
        for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
            if m == p:
                return True
            if m % p == 0:
                return False
        d = m - 1
        r = 0
        while (d & 1) == 0:
            d >>= 1
            r += 1
        # Deterministic for all m < 3.317e24 using first 12 primes
        for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
            x = pow(a, d, m)
            if x == 1 or x == m - 1:
                continue
            for _ in range(r - 1):
                x = (x * x) % m
                if x == m - 1:
                    break
            else:
                return False
        return True

    def pollard_rho(m):
        if m % 2 == 0:
            return 2
        c = 1
        while True:
            x = 2
            y = 2
            d = 1
            while d == 1:
                x = (x * x + c) % m
                y = (y * y + c) % m
                y = (y * y + c) % m
                d = math.gcd(abs(x - y), m)
            if d != m:
                return d
            c += 1

    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime_mr(m):
            factors[m] = factors.get(m, 0) + 1
        else:
            d = pollard_rho(m)
            stack.append(d)
            stack.append(m // d)
    # Certify exact product
    prod = 1
    for p, e in factors.items():
        assert is_prime_mr(p)
        prod *= p ** e
    assert prod == n_orig
    return factors


# ===========================================================================
# D1: Quadratic-Field Normality Equivalence & Counterexamples
# ===========================================================================

def verify_d1():
    # 1. Exact periodic rational counterexamples showing simple normality and D_inf
    # are NOT preserved under rational multiplication or rational addition.
    orb_third = periodic_orbit_base2(Fraction(1, 3))
    check(orb_third == [Fraction(1, 3), Fraction(2, 3)], "D1: orbit of 1/3")
    f1_third = Fraction(sum(1 for x in orb_third if x >= Fraction(1, 2)), len(orb_third))
    D_third = exact_discrepancy_finite(orb_third)
    check(f1_third == Fraction(1, 2), "D1: 1/3 is base-2 simply normal")
    check(D_third == Fraction(2, 3), "D1: D_inf(1/3; 2) = 2/3")

    # Multiply by 3 -> integer 1: orbit {0}, f1 = 0, D_inf = 1
    orb_one = periodic_orbit_base2(Fraction(3, 3))
    check(orb_one == [Fraction(0)], "D1: orbit of 3*(1/3)")
    check(exact_discrepancy_finite(orb_one) == Fraction(1), "D1: D_inf(1; 2) = 1")

    # Add 1/7: 1/3 + 1/7 = 10/21
    orb_10_21 = periodic_orbit_base2(Fraction(10, 21))
    check(len(orb_10_21) == 6, "D1: ord_21(2) = 6")
    f1_10_21 = Fraction(sum(1 for x in orb_10_21 if x >= Fraction(1, 2)), len(orb_10_21))
    D_10_21 = exact_discrepancy_finite(orb_10_21)
    check(f1_10_21 == Fraction(2, 3), "D1: 10/21 = 1/3 + 1/7 has f_1 = 2/3 != 1/2")
    check(D_10_21 == Fraction(5, 14), f"D1: D_inf(10/21; 2) = {D_10_21}")

    # 1/7 itself: orbit {1/7, 2/7, 4/7}, f_1 = 1/3, D_inf = 4/7
    orb_seventh = periodic_orbit_base2(Fraction(1, 7))
    f1_seventh = Fraction(sum(1 for x in orb_seventh if x >= Fraction(1, 2)), len(orb_seventh))
    D_seventh = exact_discrepancy_finite(orb_seventh)
    check(f1_seventh == Fraction(1, 3), "D1: f_1(1/7; 2) = 1/3")
    check(D_seventh == Fraction(4, 7), "D1: D_inf(1/7; 2) = 4/7")

    # 2. Irrational Kempner-perturbed counterexample: x = 1/3 + Lambda,
    # where Lambda = BC-45 - 1/2 = sum_{k>=1} 2^{-2^k}
    # Check exact binary digits on prefix N = 1024 (k <= 10, tail < 2^{-2047})
    N = 1024
    # Exact scaled value 2^N * (1/3 + Lambda_N)
    # Use 1/3 = (2^N - 1)/3 / 2^N + 1/(3*2^N) for even N
    third_int = (2**N - 1) // 3
    lam_int = sum(2 ** (N - (1 << k)) for k in range(1, 11))  # 2^1..2^10 = 2..1024
    # Tail of Lambda after 2^10 is < 2^{-2047}, while 1/(3*2^N) + tail < 1/2^N, so floor is exact!
    x_int = third_int + lam_int
    # Compare bit-by-bit with 1/3: differs in at most O(log N) carry bursts
    diff_bits = s2(x_int ^ third_int)
    check(diff_bits <= 30, f"D1: x = 1/3 + Lambda agrees with 1/3 off sparse carries ({diff_bits} bits)")
    # Now multiply by 3: 3*x = 1 + 3*Lambda -> floor(2^N * 3 * Lambda) = 3 * lam_int
    y3_int = 3 * lam_int
    check(s2(y3_int) == 20, f"D1: 3*(1/3 + Lambda) has only {s2(y3_int)} ones in 1024 bits")
    # Add 2/3: x + 2/3 = 1 + Lambda -> floor(2^N * Lambda) = lam_int
    check(s2(lam_int) == 10, f"D1: (1/3 + Lambda) + 2/3 has only {s2(lam_int)} ones in 1024 bits")

    # 3. Representative search across Q(sqrt(2)), Q(sqrt(3)), Q(sqrt(5)):
    # Verify exact minimal polynomial A*x^2 + B*x + C = 0 and Z[1/2]-integrality
    # y = a + c*sqrt(D) satisfies (y - a)^2 = c^2 D => y^2 - 2a y + (a^2 - c^2 D) = 0
    reps = [
        # (name, D, a, c, expected_Z12_integral, expected_kaneko_prime)
        ("sqrt(2)", 2, Fraction(0), Fraction(1), True, None),
        ("1+sqrt(2)", 2, Fraction(1), Fraction(1), True, None),
        ("sqrt(2)-1", 2, Fraction(-1), Fraction(1), True, None),
        ("1/sqrt(2)", 2, Fraction(0), Fraction(1, 2), True, None),
        ("sqrt(2)/3", 2, Fraction(0), Fraction(1, 3), False, 3),
        ("sqrt(2)+1/3", 2, Fraction(1, 3), Fraction(1), False, 3),
        ("(1+sqrt(2))/3", 2, Fraction(1, 3), Fraction(1, 3), False, 3),
        ("sqrt(2)/5", 2, Fraction(0), Fraction(1, 5), False, 5),
        ("sqrt(3)", 3, Fraction(0), Fraction(1), True, None),
        ("2+sqrt(3)", 3, Fraction(2), Fraction(1), True, None),
        ("1/sqrt(3)", 3, Fraction(0), Fraction(1, 3), False, 3),
        ("sqrt(3)+1/3", 3, Fraction(1, 3), Fraction(1), False, 3),
        ("(1+sqrt(3))/2", 3, Fraction(1, 2), Fraction(1, 2), True, None),
        ("sqrt(5)", 5, Fraction(0), Fraction(1), True, None),
        ("phi=(1+sqrt(5))/2", 5, Fraction(1, 2), Fraction(1, 2), True, None),
        ("1/phi=(sqrt(5)-1)/2", 5, Fraction(-1, 2), Fraction(1, 2), True, None),
        ("1/sqrt(5)", 5, Fraction(0), Fraction(1, 5), False, 5),
        ("phi/3", 5, Fraction(1, 6), Fraction(1, 6), False, 3),
        ("phi+1/3", 5, Fraction(5, 6), Fraction(1, 2), False, 3),
    ]
    for name, D, a, c, exp_int, exp_p in reps:
        # Monic minimal polynomial: X^2 - 2a X + (a^2 - c^2 D)
        b_rat = -2 * a
        c_rat = a * a - c * c * D
        L = math.lcm(b_rat.denominator, c_rat.denominator)
        A2 = L
        A1 = int(b_rat * L)
        A0 = int(c_rat * L)
        g = math.gcd(math.gcd(abs(A2), abs(A1)), abs(A0))
        A2, A1, A0 = A2 // g, A1 // g, A0 // g
        # Check primitive and discriminant positive nonsquare
        disc = A1 * A1 - 4 * A2 * A0
        check(disc > 0 and math.isqrt(disc) ** 2 != disc, f"D1: {name} nonsquare disc")
        # Z[1/2]-integral iff A2 is a power of 2
        is_z12 = (odd_part(A2) == 1)
        check(is_z12 == exp_int, f"D1: {name} Z[1/2]-integrality")
        # Check exact p-adic Kaneko criterion: exists odd prime p | gcd(A2, A1) and p nmid A0
        odd_g = odd_part(math.gcd(A2, abs(A1)))
        if exp_p is None:
            check(odd_g == 1, f"D1: {name} has no Kaneko odd prime")
        else:
            check(odd_g % exp_p == 0 and A0 % exp_p != 0, f"D1: {name} satisfies Kaneko at p={exp_p}")


# ===========================================================================
# D2: Complete Pell-Generated Expansion Survey & Barriers
# ===========================================================================

def pell_solutions(D, count):
    """Generate first `count` positive solutions (p_k, q_k, eps_k) to p^2 - D*q^2 = eps in {-1, +1}."""
    a0, per = cf_sqrt(D)
    L = len(per)
    # Fundamental solution comes from convergent index L - 1 (0-based for sqrt(D))
    p_prev, p_cur = 1, a0
    q_prev, q_cur = 0, 1
    for i in range(L - 1):
        ai = per[i]
        p_prev, p_cur = p_cur, ai * p_cur + p_prev
        q_prev, q_cur = q_cur, ai * q_cur + q_prev
    p1, q1 = p_cur, q_cur
    eps1 = p1 * p1 - D * q1 * q1
    assert eps1 in (-1, 1)
    sols = [(p1, q1, eps1)]
    pk, qk, ek = p1, q1, eps1
    for _ in range(1, count):
        pk, qk = pk * p1 + D * qk * q1, pk * q1 + qk * p1
        ek *= eps1
        assert pk * pk - D * qk * qk == ek
        sols.append((pk, qk, ek))
    return sols


def verify_d2():
    # 1. Verify Pell-binomial and Pell-Catalan exact enclosures across D in {2, 3, 5, 6, 7, 10, 11, 13}
    for D in (2, 3, 5, 6, 7, 10, 11, 13):
        sols = pell_solutions(D, 12)
        for idx, (p, q, eps) in enumerate(sols, start=1):
            check(p * p - D * q * q == eps and eps in (-1, 1), f"D2: Pell eq D={D}, k={idx}")

    # Exact rational enclosures [encl] for q*sqrt(D) = p * sum_{n>=0} (-eps)^n C(2n,n) / (4 D q^2)^n
    for D in (2, 3, 5):
        sols = pell_solutions(D, 6)
        for k, (p, q, eps) in enumerate(sols, start=1):
            B = 4 * D * q * q
            M = 70 if B < 100 else (25 if B < 10000 else 10)
            s = Fraction(0)
            for n in range(M):
                term = Fraction((-eps) ** n * math.comb(2 * n, n), B ** n)
                s += term
            # Exact tail bound: |sum_{n>=M} (-eps)^n C(2n,n) / B^n| <= sum_{n>=M} 4^n / B^n = (4/B)^M / (1 - 4/B)
            # Even sharper: for eps == -1 (all positive), tail > 0 and <= C(2M,M)/B^M / (1 - 4/B);
            # for eps == +1 (alternating decreasing), partial sum alternates around true value!
            tail_bound = Fraction(math.comb(2 * M, M), B ** M) * Fraction(B, B - 4)
            if eps == -1:
                lo = p * s
                hi = p * (s + tail_bound)
            else:
                next_term = Fraction((-eps) ** M * math.comb(2 * M, M), B ** M)
                s_next = s + next_term
                lo = p * min(s, s_next)
                hi = p * max(s, s_next)
            # Certify lo < q*sqrt(D) < hi by exact squaring: lo^2 < D*q^2 < hi^2
            check(lo > 0 and lo * lo < D * q * q < hi * hi,
                  f"D2: Pell-binomial enclosure D={D}, k={k}, B={B}", kind="encl")
            # Also verify precision exceeds 100 bits for k=1..3 (or 50 bits for all)
            width = hi - lo
            check(width * (1 << 50) < 1, f"D2: Pell-binomial width < 2^-50 D={D}, k={k}", kind="encl")

            # Companion Pell-Catalan series (valid for p >= 2):
            # q*sqrt(D) = p * (1 - 2 * sum_{n>=1} eps^n C_{n-1} / (4 p^2)^n)
            if p >= 2:
                Bc = 4 * p * p
                Mc = 35 if Bc < 100 else (18 if Bc < 10000 else 10)
                sc = Fraction(1)
                for n in range(1, Mc):
                    cat = math.comb(2 * (n - 1), n - 1) // n
                    sc -= Fraction(2 * (eps ** n) * cat, Bc ** n)
                cat_M = math.comb(2 * (Mc - 1), Mc - 1) // Mc
                if eps == 1:
                    # All subtracted terms positive => sc is upper bound, tail <= 2*cat_M / Bc^Mc / (1 - 4/Bc)
                    tb = Fraction(2 * cat_M, Bc ** Mc) * Fraction(Bc, Bc - 4)
                    lo_c = p * (sc - tb)
                    hi_c = p * sc
                else:
                    # Alternating
                    sc2 = sc - Fraction(2 * (eps ** Mc) * cat_M, Bc ** Mc)
                    lo_c = p * min(sc, sc2)
                    hi_c = p * max(sc, sc2)
                check(lo_c > 0 and lo_c * lo_c < D * q * q < hi_c * hi_c,
                      f"D2: Pell-Catalan enclosure D={D}, k={k}, Bc={Bc}", kind="encl")
                width_c = hi_c - lo_c
                check(width_c * (1 << 50) < 1,
                      f"D2: Pell-Catalan width < 2^-50 D={D}, k={k}", kind="encl")

    # 2. Exact power-of-2 base classification for D in {2, 3, 5}:
    # Check first 40 Pell solutions: ONLY (1,1), (3,2) for D=2 inverse, (2,1) for D=3,5 Catalan
    sols2 = pell_solutions(2, 40)
    pow2_inv_2 = [(p, q) for (p, q, _) in sols2 if odd_part(4 * 2 * q * q) == 1]
    pow2_cat_2 = [(p, q) for (p, q, _) in sols2 if p >= 2 and odd_part(4 * p * p) == 1]
    check(pow2_inv_2 == [(1, 1), (3, 2)], f"D2: D=2 pow2 inverse bases = {pow2_inv_2}")
    check(pow2_cat_2 == [], f"D2: D=2 pow2 Catalan bases = {pow2_cat_2}")

    sols3 = pell_solutions(3, 40)
    pow2_cat_3 = [(p, q) for (p, q, _) in sols3 if p >= 2 and odd_part(4 * p * p) == 1]
    check(pow2_cat_3 == [(2, 1)], f"D2: D=3 pow2 Catalan bases = {pow2_cat_3}")

    sols5 = pell_solutions(5, 50)
    pow2_cat_5 = [(p, q) for (p, q, _) in sols5 if p >= 2 and odd_part(4 * p * p) == 1]
    check(pow2_cat_5 == [(2, 1)], f"D2: D=5 pow2 Catalan bases = {pow2_cat_5}")
    # Verify elementary mod-4 invariant for D=5: p_{2m+1} ≡ 2 (mod 4), p_{2m} odd
    for idx, (p, q, eps) in enumerate(sols5, start=1):
        if idx % 2 == 1:
            check(p % 4 == 2 and eps == -1, f"D2: D=5 odd k={idx} has v_2(p_k)=1")
        else:
            check(p % 2 == 1 and eps == 1, f"D2: D=5 even k={idx} has p_k odd")

    # 3. Exact Kummer valuation and base-B_k displaced width check across k=1..4 for D=2
    for n in range(1, 251):
        cb = math.comb(2 * n, n)
        check(vp_int(cb, 2) == s2(n), f"D2: Kummer v_2(C(2n,n)) = s_2(n) at n={n}")

    for k in range(1, 5):
        p, q, eps = sols2[k - 1]
        B = 8 * q * q
        v2B = vp_int(B, 2)
        N_w = 120
        W_B = 0
        for n in range(1, N_w + 1):
            a_n = p * math.comb(2 * n, n)
            # Strip complete powers of B
            vB = 0
            u = a_n
            while u % B == 0:
                u //= B
                vB += 1
            check(vB <= (vp_int(p, 2) + s2(n)) // v2B, f"D2: v_B bound D=2 k={k} n={n}")
            # Base-B digit length of u: floor(log_B(u)) + 1
            dlen = 0
            tmp = u
            while tmp > 0:
                tmp //= B
                dlen += 1
            W_B += dlen
        # Check W_B is quadratic: compare against exact lower bound
        # Since u >= C(2n,n) / B^{vB} >= 4^n / ((2n+1) B^{vB}), verify W_B > 0 and grows quadratically
        # Specifically compare W_B(120) vs 3 * W_B(60)
        W_half = 0
        for n in range(1, N_w // 2 + 1):
            u = p * math.comb(2 * n, n)
            while u % B == 0:
                u //= B
            dlen = 0
            while u > 0:
                u //= B
                dlen += 1
            W_half += dlen
        check(W_B > 3 * W_half, f"D2: quadratic width growth D=2 k={k} ({W_B} vs {W_half})")

    # 4. Exact Euler / Mobius transform coefficients:
    # (a) Euler transform of (1 + 4z)^{-1/2} at z = w/(1 - w) gives (1 - w)^{1/2} (1 + 3w)^{-1/2}
    # Check exact power series identity through w^40: F(w)^2 * (1 + 3w) = 1 - w
    deg = 40
    # Compute exact Taylor coefficients of (1-w)^{1/2} and (1+3w)^{-1/2} in Q[[w]]
    c_pos = [Fraction(1)]
    for n in range(1, deg + 1):
        # coeff of w^n in (1 - w)^{1/2} is (-1)^n C(1/2, n) = -2 C_{n-1} / 4^n
        cat = math.comb(2 * (n - 1), n - 1) // n
        c_pos.append(Fraction(-2 * cat, 4 ** n))
    c_neg3 = [Fraction((-3) ** n * math.comb(2 * n, n), 4 ** n) for n in range(deg + 1)]
    # Multiply F = c_pos * c_neg3
    F_euler = [Fraction(0)] * (deg + 1)
    for i in range(deg + 1):
        for j in range(deg + 1 - i):
            F_euler[i + j] += c_pos[i] * c_neg3[j]
    # Check F_euler(w)^2 * (1 + 3w) == 1 - w up to w^deg
    F2 = [Fraction(0)] * (deg + 1)
    for i in range(deg + 1):
        for j in range(deg + 1 - i):
            F2[i + j] += F_euler[i] * F_euler[j]
    for n in range(deg + 1):
        lhs = F2[n] + (3 * F2[n - 1] if n >= 1 else 0)
        rhs = Fraction(1) if n == 0 else (Fraction(-1) if n == 1 else Fraction(0))
        check(lhs == rhs, f"D2: Euler transform algebra coeff n={n}")
    # Verify exact exponential growth of |F_euler[n]| at base 3 (vs 4):
    # Specifically, |F_euler[40]| > 3^35 / 4^40? No, F_euler is series in w where (1+3w)^{-1/2} has radius 1/3,
    # so |F_euler[n]| ~ c * 3^n / sqrt(n)! Check |F_euler[40]| > 3^35!
    check(abs(F_euler[40]) > Fraction(3 ** 35), "D2: Euler transform still grows exponentially like 3^n")
    # Also check optimal balanced integer Mobius transform z = w/(1 - 2w):
    # (1 + 4z)^{-1/2} = (1 - 2w)^{1/2} (1 + 2w)^{-1/2} = (1 - 2w)(1 - 4w^2)^{-1/2}
    # = sum_{m>=0} C(2m,m) w^{2m} - 2 sum_{m>=0} C(2m,m) w^{2m+1} (exact integer coefficients growing as 2^n!)
    F_bal = []
    for n in range(deg + 1):
        if n % 2 == 0:
            F_bal.append(Fraction(math.comb(n, n // 2)))
        else:
            F_bal.append(Fraction(-2 * math.comb(n - 1, (n - 1) // 2)))
    # Verify F_bal(w)^2 * (1 + 2w) == 1 - 2w
    Fb2 = [Fraction(0)] * (deg + 1)
    for i in range(deg + 1):
        for j in range(deg + 1 - i):
            Fb2[i + j] += F_bal[i] * F_bal[j]
    for n in range(deg + 1):
        lhs = Fb2[n] + (2 * Fb2[n - 1] if n >= 1 else 0)
        rhs = Fraction(1) if n == 0 else (Fraction(-2) if n == 1 else Fraction(0))
        check(lhs == rhs, f"D2: balanced Mobius coeff n={n}")
    check(abs(F_bal[40]) == math.comb(40, 20) > 2 ** 36, "D2: balanced Mobius grows as 2^n (optimal R=1/2)")


# ===========================================================================
# D3: Positive-Moment Representations, Hankel Determinants, Chebyshev-Padé
# ===========================================================================

def chebyshev_T_poly(n):
    """Exact polynomial coefficients of T_n(x) in Z[x], index = degree."""
    if n == 0:
        return [1]
    if n == 1:
        return [0, 1]
    t0, t1 = [1], [0, 1]
    for _ in range(2, n + 1):
        t2 = [0] * (len(t1) + 1)
        for i, c in enumerate(t1):
            t2[i + 1] += 2 * c
        for i, c in enumerate(t0):
            t2[i] -= c
        t0, t1 = t1, t2
    return t1


def chebyshev_U_poly(n):
    """Exact polynomial coefficients of U_n(x) in Z[x], index = degree."""
    if n == 0:
        return [1]
    if n == 1:
        return [0, 2]
    u0, u1 = [1], [0, 2]
    for _ in range(2, n + 1):
        u2 = [0] * (len(u1) + 1)
        for i, c in enumerate(u1):
            u2[i + 1] += 2 * c
        for i, c in enumerate(u0):
            u2[i] -= c
        u0, u1 = u1, u2
    return u1


def poly_eval_int(coeffs, x):
    acc = 0
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


def compose_2t_minus_1(coeffs):
    """Given P(x) in Z[x], return exact polynomial coefficients of P(2t - 1) in Z[t]."""
    deg = len(coeffs) - 1
    res = [0] * (deg + 1)
    # pow_poly = (2t - 1)^k
    pow_poly = [1]
    for k, c in enumerate(coeffs):
        for i, pc in enumerate(pow_poly):
            res[i] += c * pc
        if k < deg:
            nxt = [0] * (len(pow_poly) + 1)
            for i, pc in enumerate(pow_poly):
                nxt[i] -= pc
                nxt[i + 1] += 2 * pc
            pow_poly = nxt
    return res


def verify_d3():
    # 1. Central binomial moments m_n = C(2n,n) / 4^n: exact 2-power denominators (zero odd primes!)
    M_max = 40
    moments = [Fraction(math.comb(2 * n, n), 4 ** n) for n in range(M_max + 1)]
    for n, mn in enumerate(moments):
        check(mn.denominator == 2 ** (2 * n - s2(n)), f"D3: den(m_{n}) = 2^(2n-s2(n))")
        check(odd_part(mn.denominator) == 1, f"D3: m_{n} has zero odd prime denominators")

    # 2. Exact Hankel determinants det H_r, det H_r^{(1)}, and Catalan-Chebyshev II
    for r in range(1, 13):
        H_r = [[moments[i + j] for j in range(r)] for i in range(r)]
        d_r = exact_det_frac(H_r)
        exp_r = Fraction(1, 2 ** ((2 * r - 1) * (r - 1)))
        check(d_r == exp_r, f"D3: det H_{r} = 2^(-(2r-1)(r-1))")
        check(odd_part(d_r.denominator) == 1 and d_r.numerator == 1,
              f"D3: det H_{r} has numerator 1 and pure 2-power denominator")

        H1_r = [[moments[i + j + 1] for j in range(r)] for i in range(r)]
        d1_r = exact_det_frac(H1_r)
        exp1_r = Fraction(1, 2 ** (r * (2 * r - 1)))
        check(d1_r == exp1_r, f"D3: det H_{r}^(1) = 2^(-r(2r-1))")

        # Catalan-Chebyshev II moments: C_{n+1}/4^n
        cat_m = [Fraction(math.comb(2 * (n + 1), n + 1) // (n + 2), 4 ** n) for n in range(2 * r)]
        Hc_r = [[cat_m[i + j] for j in range(r)] for i in range(r)]
        dc_r = exact_det_frac(Hc_r)
        check(dc_r == Fraction(1, 2 ** (2 * r * (r - 1))), f"D3: det Catalan/4^n Hankel r={r}")

        # Unscaled Catalan Hankel det(C_{i+j+1}) = 1
        Hcu_r = [[Fraction(math.comb(2 * (i + j + 1), i + j + 1) // (i + j + 2)) for j in range(r)]
                 for i in range(r)]
        check(exact_det_frac(Hcu_r) == Fraction(1), f"D3: det(C_{{i+j+1}}) = 1 at r={r}")

    # 3. Exact Chebyshev orthogonality on [0, 1] under arcsine linear functional L(t^n) = m_n
    def arc_L(poly):
        return sum(Fraction(c) * moments[i] for i, c in enumerate(poly))

    shifted_T = [compose_2t_minus_1(chebyshev_T_poly(k)) for k in range(11)]
    for j in range(11):
        for k in range(j, 11):
            # Multiply polynomials shifted_T[j] * shifted_T[k]
            prod = [0] * (len(shifted_T[j]) + len(shifted_T[k]) - 1)
            for a, ca in enumerate(shifted_T[j]):
                for b, cb in enumerate(shifted_T[k]):
                    prod[a + b] += ca * cb
            val = arc_L(prod)
            exp = Fraction(1) if (j == 0 and k == 0) else (Fraction(1, 2) if j == k else Fraction(0))
            check(val == exp, f"D3: orthogonality <T_{j}(2t-1), T_{k}(2t-1)> = {exp}")

    # 4. Exact second-kind polynomial Q_{r-1}(z) = L_t[(P_r(z) - P_r(t))/(z - t)] == 2 U_{r-1}(2z - 1)
    for r in range(1, 11):
        Pr = shifted_T[r]  # polynomial in t of degree r
        # Compute Q_{r-1}(z) = sum_{d=1}^r Pr[d] * sum_{a=0}^{d-1} z^a * L(t^{d-1-a})
        Qr = [Fraction(0)] * r
        for d in range(1, r + 1):
            cd = Pr[d]
            for a in range(d):
                Qr[a] += Fraction(cd) * moments[d - 1 - a]
        target = [Fraction(2 * c) for c in compose_2t_minus_1(chebyshev_U_poly(r - 1))]
        check(Qr == target, f"D3: Q_{r-1}(z) == 2 U_{r-1}(2z-1)")

    # 5. Exact Padé-Pell recovery across D in {2, 3, 5}
    for D in (2, 3, 5):
        sols = pell_solutions(D, 24)
        p1, q1, eps1 = sols[0]
        x_eval = p1 * p1 + D * q1 * q1  # = (eta^2 + eta_bar^2)/2
        for r in range(1, 13):
            Tr_val = poly_eval_int(chebyshev_T_poly(r), x_eval)
            Ur_val = poly_eval_int(chebyshev_U_poly(r - 1), x_eval)
            p2r, q2r, eps2r = sols[2 * r - 1]  # 1-indexed 2r
            check(eps2r == 1, f"D3: eps_{2*r} == +1 for D={D}")
            check(Tr_val == p2r, f"D3: T_{r}(p1^2+D q1^2) == p_{2*r} for D={D}")
            check(2 * p1 * q1 * Ur_val == q2r, f"D3: 2 p1 q1 U_{r-1} == q_{2*r} for D={D}")
            # Verify dual Padé approximant D * q_{2r} / p_{2r} satisfies exact Pell norm identity:
            # p_{2r}^2 * D - (D q_{2r})^2 = D (p_{2r}^2 - D q_{2r}^2) = D
            check(p2r * p2r * D - (D * q2r) ** 2 == D, f"D3: exact Padé-Pell norm D={D}, r={r}")
        # Check D=2 specific identity: T_r(3) * sqrt(2) - 4 U_{r-1}(3) == sqrt(2) * (3 - 2 sqrt(2))^r
        if D == 2:
            # Maintain exact (u, v) = (3 - 2 sqrt(2))^r = u + v sqrt(2)
            u, v = 1, 0
            for r in range(1, 13):
                u, v = 3 * u - 4 * v, -2 * u + 3 * v
                # sqrt(2) * (u + v sqrt(2)) = 2v + u sqrt(2)
                Tr3 = poly_eval_int(chebyshev_T_poly(r), 3)
                Ur3 = poly_eval_int(chebyshev_U_poly(r - 1), 3)
                check(Tr3 == u and -4 * Ur3 == 2 * v,
                      f"D3: T_{r}(3)*sqrt(2) - 4 U_{r-1}(3) == sqrt(2)*(3-2sqrt(2))^{r}")

    # 6. Direct prime-local contrast vs ln 2 (GF-50):
    # For odd primes p = 3..29 and r = 1..min(6, p), arcsine moment Hankel H_r has v_p = 0,
    # whereas ln 2 prime-centered Hankel has v_p = -r!
    odd_primes = [p for p in SMALL_PRIMES if 3 <= p <= 29]
    # Precompute ln 2 BBP prefixes s_n = sum_{j=1}^n 2^{n-j}/j up to n = 60
    s_ln2 = [Fraction(0)]
    for n in range(1, 61):
        s_ln2.append(2 * s_ln2[-1] + Fraction(1, n))
    for p in odd_primes:
        r = min(5, p)
        M = p - r + 1
        H_ln2 = [[s_ln2[M + i + j] for j in range(r)] for i in range(r)]
        det_ln2 = exact_det_frac(H_ln2)
        vp_ln2 = vp_int(det_ln2.numerator, p) - vp_int(det_ln2.denominator, p)
        check(vp_ln2 == -r, f"D3: GF-50 ln 2 Hankel has v_{p} = -{r}")
        H_arc = [[moments[M + i + j] for j in range(r)] for i in range(r)]
        det_arc = exact_det_frac(H_arc)
        check(det_arc.denominator % p != 0, f"D3: arcsine Hankel is {p}-integral (no pole)")

    # 7. Verify exact arcsine tail moments T_M^{(arc)}(1/2) = 2^M (sqrt(2) - sum_{j<M} m_j 2^{-j})
    # Satisfy T_0 = sqrt(2), T_{M+1} = 2 T_M - 2 m_M (in Q + Q*sqrt(2)), and det K^{(arc)}(0, r) > 0
    # Wait: T_M = (1/pi) int_0^1 t^M / (1 - t/2) dt/sqrt(t(1-t)):
    # Since t^M/(1-t/2) = 2(t^{M-1}/(1-t/2) - t^{M-1}), we have T_M = 2 T_{M-1} - 2 m_{M-1}!
    # Check: M=0: T_0 = sqrt(2); M=1: T_1 = 2 sqrt(2) - 2*1 = 2(sqrt(2) - 1) > 0;
    # M=2: T_2 = 4 sqrt(2) - 4 - 2*(1/2) = 4 sqrt(2) - 5 > 0.
    T_arc = [(Fraction(0), Fraction(1))]  # T_0 = 0 + 1*sqrt(2)
    for M in range(1, 21):
        u_prev, v_prev = T_arc[-1]
        u_cur = 2 * u_prev - 2 * moments[M - 1]
        v_cur = 2 * v_prev
        # Cross-check against direct formula 2^M * (sqrt(2) - sum_{j<M} m_j 2^{-j})
        psum = sum(moments[j] * Fraction(1, 2 ** j) for j in range(M))
        check(u_cur == -(2 ** M) * psum and v_cur == Fraction(2 ** M),
              f"D3: exact arcsine tail recurrence T_{M}")
        # Verify strictly positive and bounded by 2 * m_M (since 1 <= 1/(1 - t/2) <= 2 on [0,1])
        check(quad_gt(u_cur, v_cur, moments[M], Fraction(0), 2), f"D3: T_{M} > m_{M}")
        check(quad_lt(u_cur, v_cur, 2 * moments[M], Fraction(0), 2), f"D3: T_{M} < 2 m_{M}")
        # Verify denominator of rational part u_cur is a pure power of 2 (ZERO odd prime poles!)
        check(odd_part(u_cur.denominator) == 1, f"D3: T_{M} rational part has zero odd prime poles")
        T_arc.append((u_cur, v_cur))


# ===========================================================================
# D4: Signed-Digit Orbit Formula, Two-Sided Sandwich, Self-Contained Kaneko Bound
# ===========================================================================

def orbit_density_I2(r):
    """Exact GF-44 orbit density c(r) = #{j < T : {2^{e+j} r} in [1/3, 2/3)} / T."""
    r = r - math.floor(r)
    q = r.denominator
    e = vp_int(q, 2)
    q_odd = q // (2 ** e)
    assert q_odd >= 3
    r_per = (r * (2 ** e)) % 1
    orb = periodic_orbit_base2(r_per)
    hits = sum(1 for x in orb if Fraction(1, 3) <= x < Fraction(2, 3))
    return Fraction(hits, len(orb))


def verify_d4():
    # 1. Exact GF-44 orbit density c(A/D) for all odd 3 <= D <= 55 and coprime 1 <= A < D
    for D in range(3, 56, 2):
        for A in range(1, D):
            if math.gcd(A, D) != 1:
                continue
            c = orbit_density_I2(Fraction(A, D))
            check(Fraction(0) < c <= Fraction(1, 2), f"D4: 0 < c({A}/{D}) <= 1/2")

    # Key explicit values
    check(orbit_density_I2(Fraction(1, 3)) == Fraction(1, 2), "D4: c(1/3) = 1/2")
    check(orbit_density_I2(Fraction(2, 3)) == Fraction(1, 2), "D4: c(2/3) = 1/2")
    check(orbit_density_I2(Fraction(1, 5)) == Fraction(1, 2), "D4: c(1/5) = 1/2")
    check(orbit_density_I2(Fraction(2, 9)) == Fraction(1, 3), "D4: c(2/9) = 1/3")
    check(orbit_density_I2(Fraction(2, 25)) == Fraction(3, 10), "D4: c(2/25) = 3/10")
    check(orbit_density_I2(Fraction(2, 49)) == Fraction(1, 3), "D4: c(2/49) = 1/3")
    check(orbit_density_I2(Fraction(2, 289)) == Fraction(23, 68), "D4: c(2/289) = 23/68 > 1/3")

    # Find best c(2/D^2) for odd D <= 99 (all yield sqrt(2)/D in Q(sqrt(2)) with alpha^2 = 2/D^2!)
    best_c = Fraction(0)
    best_D = None
    for D in range(3, 100, 2):
        c = orbit_density_I2(Fraction(2, D * D))
        if c > best_c:
            best_c = c
            best_D = D
    check(best_c >= Fraction(23, 68), f"D4: best c(2/D^2) = {best_c} at D={best_D}")

    # 2. Verify sharp squaring & cubing NAF weight inequalities across integers 1..2000
    for x in range(1, 2001):
        w = naf_weight(x)
        check(naf_weight(x * x) <= w * (w + 1) // 2, f"D4: w_pm(x^2) <= w(w+1)/2 at x={x}")
    for x in range(1, 501):
        w = naf_weight(x)
        check(naf_weight(x ** 3) <= (w ** 3 + 3 * w * w - w) // 3,
              f"D4: w_pm(x^3) <= (w^3+3w^2-w)/3 at x={x}")

    # 3. Verify GF-44 sigma_1(r; M) >= K_{I_2}(r; M) - 1 exactly via tail-constrained DP
    for r in (Fraction(1, 3), Fraction(2, 3), Fraction(1, 5), Fraction(2, 9), Fraction(2, 25)):
        for M in range(1, 31):
            sig = sigma1_exact_rat(r, M)
            k_i2 = sum(1 for n in range(M) if Fraction(1, 3) <= ((2 ** n) * r) % 1 < Fraction(2, 3))
            k_j = sum(1 for n in range(M) if Fraction(1, 6) <= ((2 ** n) * r) % 1 < Fraction(5, 6))
            check(k_i2 - 1 <= sig <= k_i2, f"D4: K_I2 - 1 <= sigma_1 <= K_I2 at r={r}, M={M}")
            check(-2 <= 2 * sig - k_j <= 1, f"D4: GF-44 -2 <= 2*sigma_1 - K_J <= 1 at r={r}, M={M}")

    # 4. Verify our new Two-Sided Signed-Digit Discrepancy Sandwich:
    # 2*|sigma_1/N - 1/3| - 2/N <= D_N(x; 2) <= max(2/3, 1 - (sigma_1 - 1)/N)
    for q in range(3, 28, 2):
        for a in range(1, q):
            if math.gcd(a, q) != 1:
                continue
            r = Fraction(a, q)
            for N in (6, 12, 20):
                pts = [((2 ** n) * r) % 1 for n in range(N)]
                dn = exact_discrepancy_finite(pts)
                sig = sigma1_exact_rat(r, N)
                lo_b = 2 * abs(Fraction(sig, N) - Fraction(1, 3)) - Fraction(2, N)
                hi_b = max(Fraction(2, 3), Fraction(1) - Fraction(sig - 1, N))
                check(lo_b <= dn <= hi_b, f"D4: two-sided sandwich at r={r}, N={N}")

    # 5. Verify exact all-N self-contained signed-digit & transition lower bounds on
    # 1/sqrt(3), 1/sqrt(5), sqrt(2)/3, sqrt(2)/5, sqrt(2)+1/3 using exact binary prefixes
    def exact_prefix_bits_of_quad(D, a_num, a_den, c_num, c_den, N):
        """Exact first N fractional binary bits of a + c*sqrt(D) (c > 0) and exact sigma_1 / chi_N."""
        # floor(2^n * (a + c*sqrt(D))) = floor((2^n a_num * c_den + 2^n c_num * a_den * sqrt(D)) / (a_den * c_den))
        # Compute floor(2^N * alpha) directly by isqrt, then read bits!
        den = a_den * c_den
        # Want m = floor(2^N * (a_num/a_den + c_num/c_den * sqrt(D)))
        # i.e. m * den <= 2^N a_num c_den + 2^N c_num a_den sqrt(D) < (m+1) * den
        # Let S = floor(2^N * c_num * a_den * sqrt(D)) = isqrt(4^N * c_num^2 * a_den^2 * D)
        assert c_num > 0 and a_den > 0 and c_den > 0
        S = math.isqrt((1 << (2 * N)) * (c_num * c_num) * (a_den * a_den) * D)
        num_floor = (1 << N) * a_num * c_den + S
        xN = num_floor // den
        # Note: since alpha is irrational, S < 2^N c_num a_den sqrt(D) < S + 1,
        # so num_floor < den * 2^N alpha < num_floor + 1, hence floor(2^N alpha) == num_floor // den EXACTLY!
        # Double-check with exact quadratic inequality: xN < 2^N alpha < xN + 1
        # i.e. (xN * den - 2^N a_num c_den)^2 < 4^N c_num^2 a_den^2 D < ((xN+1)*den - 2^N a_num c_den)^2
        lhs_v = xN * den - (1 << N) * a_num * c_den
        rhs_v = (xN + 1) * den - (1 << N) * a_num * c_den
        rad = (1 << (2 * N)) * (c_num * c_num) * (a_den * a_den) * D
        check((lhs_v <= 0 or lhs_v * lhs_v < rad) and rhs_v > 0 and rhs_v * rhs_v > rad,
              f"D4: exact floor certification D={D} N={N}")
        # Extract bits d_1..d_N (fractional bits of xN = floor(2^N alpha))
        bits = [(xN >> (N - 1 - i)) & 1 for i in range(N)]
        # Exact chi_N = #{1 <= m < N : d_m != d_{m+1}}
        chi = sum(1 for i in range(N - 1) if bits[i] != bits[i + 1])
        # Exact sigma_1(alpha; N) via DP (since alpha irrational, t_n in (0, 1), valid c in {0, 1})
        INF = 10**9
        dp = {0: 0, 1: 0}
        for d in bits:
            ndp = {0: INF, 1: INF}
            for c_prev, cost in dp.items():
                for a in (-1, 0, 1):
                    c_next = 2 * c_prev + a - d
                    if c_next in (0, 1):
                        nc = cost + (1 if a != 0 else 0)
                        if nc < ndp[c_next]:
                            ndp[c_next] = nc
            dp = ndp
        sig = min(dp.values())
        return bits, sig, chi

    # Check exact inequalities for our 6 non-integral quadratic algebraic targets:
    # (1) 1/sqrt(3) = 0 + (1/3)*sqrt(3): alpha^2 = 1/3, c(1/3) = 1/2, explicit Thm 4.2 bound (sig+1)(sig+2) >= N-5
    # (2) 1/sqrt(5) = 0 + (1/5)*sqrt(5): alpha^2 = 1/5, c(1/5) = 1/2
    # (3) sqrt(2)/3: alpha^2 = 2/9, c(2/9) = 1/3
    # (4) sqrt(2)/5: alpha^2 = 2/25, c(2/25) = 3/10
    # (5) sqrt(2)/17: alpha^2 = 2/289, c(2/289) = 23/68
    # (6) sqrt(2) + 1/3: 3 alpha^2 - 2 alpha = 17/3, c(2/3) = 1/2
    # First certify the sharp M2 estimate (2/sqrt(3) + 2^{-N} < 2) and displayed explicit Thm 4.2
    # bound (sig + 1)*(sig + 2) >= N - 5 for 1/sqrt(3) across all 5 <= N <= 64 and N in {128, 256, 512}.
    for N in list(range(5, 65)) + [128, 256, 512]:
        # Exact equivalent of 2/sqrt(3) + 2^{-N} < 2: 3 * (2^{N+1} - 1)^2 > 4 * 4^N
        check(3 * ((1 << (N + 1)) - 1) ** 2 > 4 * (1 << (2 * N)),
              f"D4: exact M2 estimate 2/sqrt(3) + 2^-{N} < 2")
        _, sig, chi = exact_prefix_bits_of_quad(3, 0, 1, 1, 3, N)
        check(sig <= chi and chi <= 3 * sig + 1, f"D4: 1/sqrt(3) GF-47 sig <= chi <= 3*sig+1 (N={N})")
        check((sig + 1) * (sig + 2) >= N - 5,
              f"D4: explicit Thm 4.2 bound (sig+1)(sig+2) >= N-5 for 1/sqrt(3) (N={N}, sig={sig})")

    targets = [
        ("1/sqrt(3)", 3, 0, 1, 1, 3, Fraction(1, 2), 1),
        ("1/sqrt(5)", 5, 0, 1, 1, 5, Fraction(1, 2), 1),
        ("sqrt(2)/3", 2, 0, 1, 1, 3, Fraction(1, 3), 1),
        ("sqrt(2)/5", 2, 0, 1, 1, 5, Fraction(3, 10), 1),
        ("sqrt(2)/17", 2, 0, 1, 1, 17, Fraction(23, 68), 1),
        ("sqrt(2)+1/3", 2, 1, 3, 1, 1, Fraction(1, 2), 2),  # w_pm(3) = 2
    ]
    for name, D, an, ad, cn, cd, cr, w_lead in targets:
        for N in (64, 128, 256, 512):
            bits, sig, chi = exact_prefix_bits_of_quad(D, an, ad, cn, cd, N)
            check(sig <= chi and chi <= 3 * sig + 1, f"D4: GF-47 sig <= chi <= 3*sig+1 ({name}, N={N})")
            # Check our exact proven lower bound holds cleanly:
            # w = sig + O(1), w_lead * w*(w+1)/2 (+ w for linear term) >= cr * (N - 10)
            w_eff = sig + 3
            lhs_poly = w_lead * (w_eff * (w_eff + 1) // 2) + (w_eff if name == "sqrt(2)+1/3" else 0)
            check(Fraction(lhs_poly) >= cr * (N - 10), f"D4: self-contained Kaneko bound ({name}, N={N})")

    # 5b. Exact cubic case: alpha = 1 / cbrt(3), alpha^3 = 1/3, c(1/3) = 1/2
    # Certify exact floor(2^N / cbrt(3)) via exact integer cube root, verify
    # (w^3 + 3 w^2 - w)/3 >= (1/2) * (N - 10) for N in (64, 128, 256)!
    def exact_icbrt(n):
        assert n >= 0
        if n == 0:
            return 0
        x = 1 << ((n.bit_length() + 2) // 3)
        while True:
            y = (2 * x + n // (x * x)) // 3
            if y >= x:
                break
            x = y
        while (x + 1) ** 3 <= n:
            x += 1
        while x ** 3 > n:
            x -= 1
        return x

    for N in (64, 128, 256):
        # floor(2^N / cbrt(3)) = floor(cbrt(8^N / 3)) = icbrt((1 << (3*N)) // 3)
        xN = exact_icbrt((1 << (3 * N)) // 3)
        check(3 * (xN ** 3) < (1 << (3 * N)) < 3 * ((xN + 1) ** 3),
              f"D4: exact floor(2^{N} / cbrt(3))")
        bits = [(xN >> (N - 1 - i)) & 1 for i in range(N)]
        chi = sum(1 for i in range(N - 1) if bits[i] != bits[i + 1])
        INF = 10**9
        dp = {0: 0, 1: 0}
        for d in bits:
            ndp = {0: INF, 1: INF}
            for c_prev, cost in dp.items():
                for a in (-1, 0, 1):
                    c_next = 2 * c_prev + a - d
                    if c_next in (0, 1):
                        nc = cost + (1 if a != 0 else 0)
                        if nc < ndp[c_next]:
                            ndp[c_next] = nc
            dp = ndp
        sig = min(dp.values())
        check(sig <= chi, f"D4: cubic 1/cbrt(3) sig <= chi at N={N}")
        w_eff = sig + 2
        check(Fraction(w_eff ** 3 + 3 * w_eff * w_eff - w_eff, 3) >= Fraction(N - 10, 2),
              f"D4: cubic self-contained Kaneko bound for 1/cbrt(3) at N={N}")

    # 6. Verify all 7 benchmark algebraic constants BC-01..BC-07 are algebraic integers (leading coeff 1)
    # Minimal polynomials [A_0, A_1, ..., A_d]
    bc_polys = {
        "BC-01 sqrt(2)": [-2, 0, 1],
        "BC-02 sqrt(3)": [-3, 0, 1],
        "BC-03 sqrt(5)": [-5, 0, 1],
        "BC-04 phi": [-1, -1, 1],
        "BC-05 cbrt(2)": [-2, 0, 0, 1],
        "BC-06 plastic rho": [-1, -1, 0, 1],
        "BC-07 sqrt(2)+sqrt(3)": [1, 0, -10, 0, 1],
    }
    for label, coeffs in bc_polys.items():
        check(coeffs[-1] == 1, f"D4: {label} is an algebraic integer (A_d = 1)")
        # No odd prime divides all A_1..A_d
        g_pos = 0
        for c in coeffs[1:]:
            g_pos = math.gcd(g_pos, abs(c))
        check(odd_part(g_pos) == 1, f"D4: {label} fails p-adic polynomial forcing at every odd prime")


# ===========================================================================
# D5: Exact Remainder Dynamical System E_{N+1} = 4 E_N - d_{N+1}(4 A_N + d_{N+1})
# ===========================================================================

def verify_d5():
    # 1. Verify exact dynamical system for D in {2, 3, 5, 6, 7, 10}
    for D in (2, 3, 5, 6, 7, 10):
        N_max = 1000 if D in (2, 3, 5) else 300
        A = math.isqrt(D)
        E = D - A * A
        A_hist = [A]
        E_hist = [E]
        d_hist = []
        z_run = 0
        seen_one_ge2 = False
        branch0_hits = 0
        branch1_hits = 0
        for n in range(N_max):
            # Verify A_n = floor(2^n sqrt(D)) and E_n = D 4^n - A_n^2 in [1, 2*A_n]
            check(E == D * (1 << (2 * n)) - A * A, f"D5: E_{n} = D 4^n - A_n^2 (D={D})")
            check(1 <= E <= 2 * A, f"D5: 1 <= E_{n} <= 2 A_{n} (D={D})")
            # Verify bit-decision rule: d_{n+1} == 1 iff E_n > A_n
            d = 1 if E > A else 0
            A_next = 2 * A + d
            E_next = 4 * E - d * (4 * A + d)
            # Exact Fraction check of BOTH branches of Thm 5.1(3) perturbed doubling map for n < 300:
            # xi_n = E_n / (2 A_n):
            #   if xi_n <= 1/2: xi_{n+1} == 2 xi_n
            #   if xi_n >  1/2: xi_{n+1} == (2 xi_n - 1) - (2 xi_n - 1/2) / (2 A_n + 1)
            if n < 300:
                xi = Fraction(E, 2 * A)
                xi_next = Fraction(E_next, 2 * A_next)
                if xi <= Fraction(1, 2):
                    branch0_hits += 1
                    check(d == 0 and xi_next == 2 * xi,
                          f"D5: Thm 5.1(3) xi<=1/2 branch exact (D={D}, n={n})")
                else:
                    branch1_hits += 1
                    xi_pred = (2 * xi - 1) - (2 * xi - Fraction(1, 2)) * Fraction(1, 2 * A + 1)
                    check(d == 1 and xi_next == xi_pred,
                          f"D5: Thm 5.1(3) xi>1/2 branch exact (D={D}, n={n})")
            # Cross-check against direct isqrt
            if n < 250:
                A_direct = math.isqrt(D * (1 << (2 * (n + 1))))
                check(A_next == A_direct, f"D5: A_{n+1} matches isqrt (D={D})")
            d_hist.append(d)
            A, E = A_next, E_next
            A_hist.append(A)
            E_hist.append(E)

            # Exact 2-adic valuation law & odd(E) ≡ 7 (mod 8)
            if d == 1:
                z_run = 0
                check(E % 4 == 3, f"D5: d_{n+1}=1 => E_{n+1} ≡ 3 mod 4 (D={D})")
                if n + 1 >= 2:
                    seen_one_ge2 = True
                    check(E % 8 == 7, f"D5: n>=2, d_n=1 => E_n ≡ 7 mod 8 (D={D}, n={n+1})")
            else:
                z_run += 1
            if seen_one_ge2:
                check(vp_int(E, 2) == 2 * z_run, f"D5: v_2(E_{n+1}) == 2*z_run (D={D})")
                check(odd_part(E) % 8 == 7, f"D5: odd(E_{n+1}) ≡ 7 mod 8 (D={D})")

            # Verify exact squarefree prime dividing D has v_p(E) in {0, 1}
            for p_div in (3, 5, 7):
                if D % p_div == 0:
                    check(vp_int(E, p_div) in (0, 1), f"D5: v_{p_div}(E_{n+1}) in {{0,1}} (D={D})")

        check(branch0_hits >= 100 and branch1_hits >= 100,
              f"D5: both Thm 5.1(3) branches thoroughly exercised for D={D} ({branch0_hits}, {branch1_hits})")

        # Verify k-step block identity E_{n+k} = 4^k E_n - 2^{k+1} A_n T_{n,k} - T_{n,k}^2
        for n in range(0, 100, 5):
            for k in range(1, 9):
                T_nk = A_hist[n + k] - (A_hist[n] << k)
                check(0 <= T_nk < (1 << k), f"D5: T_{n},{k} range (D={D})")
                lhs = E_hist[n + k]
                rhs = (E_hist[n] << (2 * k)) - ((A_hist[n] * T_nk) << (k + 1)) - T_nk * T_nk
                check(lhs == rhs, f"D5: k-step block identity D={D}, n={n}, k={k}")

        # Exact odd-prime factorization & quadratic reciprocity check for n <= 55 (E_n < 2^58)
        for n in range(1, 56):
            En = E_hist[n]
            odd_E = odd_part(En)
            facs = factor_int_exact(odd_E)
            count_7_mod_8 = 0
            for p, e in facs.items():
                if D % p != 0:
                    check(legendre_symbol(D, p) == 1,
                          f"D5: QR constraint ({D}/{p}) = +1 for p|E_{n}")
                    if D == 2:
                        check(p % 8 in (1, 7), f"D5: D=2 odd prime p={p} ≡ ±1 mod 8")
                        if p % 8 == 7:
                            count_7_mod_8 += e
                else:
                    check(e == 1, f"D5: ramified prime {p} || E_{n} (D={D})")
            if D == 2 and n >= 2:
                check(count_7_mod_8 % 2 == 1, f"D5: D=2 odd count of p≡7 mod 8 at n={n}")

        # Ramanujan-Nagell check for D = 2: E_n == 7 iff n in {2, 3, 7} for n <= 1000
        if D == 2:
            hits_7 = [n for n in range(N_max + 1) if E_hist[n] == 7]
            check(hits_7 == [2, 3, 7], f"D5: E_n(sqrt(2)) == 7 hits = {hits_7}")
            check(min(E_hist[2:]) == 7, "D5: min_{n>=2} E_n(sqrt(2)) == 7")
            check(min(E_hist[8:]) > 7, "D5: E_n(sqrt(2)) > 7 for 8 <= n <= 1000")

    # 2. Verify Local-Law Universality Barrier on 3 non-sqrt(2) sequences:
    # (a) periodic 1/3 (0101...), (b) sparse K_2 (1 at 2^k), (c) Champernowne-like bits
    N_bar = 45
    seq_third = [(i % 2) for i in range(1, N_bar + 1)]
    pow2_set = {1 << k for k in range(1, 10)}
    seq_sparse = [1 if i in pow2_set else 0 for i in range(1, N_bar + 1)]
    champ_str = "".join(bin(k)[2:] for k in range(1, 30))
    seq_champ = [int(ch) for ch in champ_str[:N_bar]]

    for label, seq in (("periodic_1/3", seq_third), ("sparse_K2", seq_sparse), ("champernowne", seq_champ)):
        A_t = 1
        E_t = 2 - A_t * A_t
        z_run = 0
        seen1 = False
        for n, d in enumerate(seq, start=1):
            A_next = 2 * A_t + d
            E_next = 4 * E_t - d * (4 * A_t + d)
            check(E_next == 2 * (1 << (2 * n)) - A_next * A_next,
                  f"D5 barrier: exact polynomial identity ({label}, n={n})")
            if d == 1:
                z_run = 0
                if n >= 2:
                    seen1 = True
            else:
                z_run += 1
            if seen1 and E_next != 0:
                check(vp_int(E_next, 2) == 2 * z_run, f"D5 barrier: v_2 law ({label}, n={n})")
                # Note E_next can be negative, so odd_part_signed = E_next / 2^{v_2} ≡ 7 (mod 8)!
                signed_odd = E_next >> vp_int(E_next, 2)
                check(signed_odd % 8 == 7, f"D5 barrier: signed odd ≡ 7 mod 8 ({label}, n={n})")
                facs = factor_int_exact(abs(signed_odd))
                for p in facs:
                    check(legendre_symbol(2, p) == 1,
                          f"D5 barrier: QR (2/{p}) = +1 ({label}, n={n})")
            A_t, E_t = A_next, E_next


# ===========================================================================
# D6: Pell-Ostrowski Criterion for sqrt(2) & Universal Ostrowski for sqrt(D)
# ===========================================================================

def verify_d6():
    # 1. Exact Pell-Ostrowski verification for sqrt(2):
    # P_0 = 0, P_1 = 1, P_{j+1} = 2 P_j + P_{j-1}; H_0 = 1, H_1 = 3, H_{j+1} = 2 H_j + H_{j-1}
    # Note: in alpha = sqrt(2) - 1 = [0; 2, 2, ...] notation, q_j = P_{j+1} and p_j = P_j,
    # H_j = p_j + q_j = P_j + P_{j+1}, and H_{j-1} - P_j sqrt(2) = (1 - sqrt(2))^j = (-delta^{-1})^j.
    L_pell = 700
    P = [0, 1]
    H = [1, 3]
    for _ in range(2, L_pell + 2):
        P.append(2 * P[-1] + P[-2])
        H.append(2 * H[-1] + H[-2])
    # Exact powers of delta^{-1} = sqrt(2) - 1 = (-1) + (1)*sqrt(2)
    # Store inv_delta_pow[m] = (u_m, v_m) so delta^{-m} = u_m + v_m * sqrt(2)
    inv_d = [(Fraction(1), Fraction(0))]
    for _ in range(1, L_pell + 2):
        u, v = inv_d[-1]
        # (u + v sqrt(2)) * (-1 + sqrt(2)) = (-u + 2v) + (u - v) sqrt(2)
        inv_d.append((-u + 2 * v, u - v))
    # Verify H_{j-1} - P_j sqrt(2) == (-1)^j * delta^{-j} for j = 1..100
    for j in range(1, 101):
        u, v = inv_d[j]
        sgn = -1 if (j % 2 == 1) else 1
        check(Fraction(H[j - 1]) == sgn * u and Fraction(-P[j]) == sgn * v,
              f"D6: Binet error H_{j-1} - P_{j} sqrt(2) = (-1)^{j} delta^-{j}")
        check(H[j - 1] % 2 == 1, f"D6: H_{j-1} is always odd")

    a_list_2, p_list_2, q_list_2 = cf_convergents_fract_sqrt(2, L_pell)
    for j in range(100):
        check(q_list_2[j] == P[j + 1] and p_list_2[j] == P[j], f"D6: q_{j}=P_{j+1} match")

    # Verify exact Pell-Ostrowski sandwich, disjoint sub-bands, and floor formula for ALL 1 <= M <= 2000
    for M in range(1, 2001):
        c = ostrowski_encode(M, a_list_2, q_list_2)
        # Reconstruct sum c_j P_j (here c[i] is coefficient of q_i = P_{i+1})
        check(sum(c[i] * P[i + 1] for i in range(len(c))) == M, f"D6: Pell sum M={M}")
        # Least nonzero Pell index k_pell >= 1 (1-based on P_1, P_2, ...)
        k_alpha = next(i for i, ci in enumerate(c) if ci != 0)
        k_pell = k_alpha + 1
        c_k = c[k_alpha]

        # Exact ||M sqrt(2)|| = (du, dv)
        du, dv = quad_turn_dist(M, 2)
        # Universal Pell sandwich: delta^{-(k_pell + 1)} < ||M sqrt(2)|| < delta^{-(k_pell - 1)}
        lo_u, lo_v = inv_d[k_pell + 1]
        hi_u, hi_v = inv_d[k_pell - 1]
        check(quad_gt(du, dv, lo_u, lo_v, 2), f"D6: delta^-(k+1) < ||M sqrt(2)|| M={M}")
        check(quad_lt(du, dv, hi_u, hi_v, 2), f"D6: ||M sqrt(2)|| < delta^-(k-1) M={M}")

        # Disjoint sub-bands at sqrt(2) * delta^{-k_pell} for k_pell >= 2:
        # sqrt(2) * (u_k + v_k sqrt(2)) = 2 v_k + u_k sqrt(2)
        if k_pell >= 2:
            uk, vk = inv_d[k_pell]
            mid_u, mid_v = 2 * vk, uk
            if c_k == 1:
                check(quad_lt(du, dv, mid_u, mid_v, 2), f"D6: c_k=1 sub-band M={M}")
            else:
                check(c_k == 2 and quad_gt(du, dv, mid_u, mid_v, 2), f"D6: c_k=2 sub-band M={M}")

        # Exact floor formula: floor(M sqrt(2)) == sum c_j H_{j-1} - 1_{k_pell even}
        Z_M = sum(c[i] * H[i] for i in range(len(c)))
        fl_pred = Z_M - (1 if k_pell % 2 == 0 else 0)
        check(fl_pred == quad_floor_mul(M, 2), f"D6: Pell floor formula M={M}")

    # Verify exact binary digit parity formula & K_min = 2 transition implication for 2^n (0 <= n <= 400)
    trans_k2_hits = 0
    for n in range(401):
        M = 1 << n
        c = ostrowski_encode(M, a_list_2, q_list_2)
        k_pell = next(i for i, ci in enumerate(c) if ci != 0) + 1
        # Check parity formula for bit d_n = floor(2^n sqrt(2)) mod 2 (n >= 1)
        if n >= 1:
            bit_true = quad_floor_mul(M, 2) & 1
            bit_pred = (sum(c) + (1 if k_pell % 2 == 0 else 0)) & 1
            check(bit_true == bit_pred, f"D6: Pell parity readout at n={n}")
        # Check K_min = 2: if ||2^n sqrt(2)|| >= 1/4 then k_pell <= 2!
        du, dv = quad_turn_dist(M, 2)
        if quad_gt(du, dv, Fraction(1, 4), Fraction(0), 2):
            check(k_pell <= 2, f"D6: transition at n={n} forces k_pell <= 2 (got {k_pell})")
            if k_pell == 2:
                trans_k2_hits += 1
    check(trans_k2_hits > 0,
          f"D6: transitions with k_pell == 2 occur ({trans_k2_hits} hits in n <= 400)")

    # 2. Universal Ostrowski verification for EVERY quadratic irrational sqrt(D), D in {2,3,5,6,7,10,11,13}
    # and golden ratio phi = (1 + sqrt(5))/2!
    for D in (2, 3, 5, 6, 7, 10, 11, 13):
        a0, per = cf_sqrt(D)
        a_list, p_list, q_list = cf_convergents_fract_sqrt(D, 350)
        # Precompute exact |theta_k| = |q_k * (sqrt(D) - a0) - p_k| = (-1)^k * (q_k * sqrt(D) - (q_k * a0 + p_k))
        # Store abs_theta[k] = (u, v) representing |theta_k| = u + v * sqrt(D) > 0
        # Also abs_theta[-1] = (1, 0)
        abs_theta = {}
        abs_theta[-1] = (Fraction(1), Fraction(0))
        for k in range(340):
            sgn = 1 if (k % 2 == 0) else -1
            uk = Fraction(-sgn * (q_list[k] * a0 + p_list[k]))
            vk = Fraction(sgn * q_list[k])
            check(quad_cmp_zero(uk, vk, D) > 0, f"D6: |theta_{k}| > 0 for D={D}")
            abs_theta[k] = (uk, vk)

        # Compute exact K_min(D) = max{k >= 0 : |theta_{k-1}| > 1/4}
        k_min = 0
        while quad_gt(abs_theta[k_min][0], abs_theta[k_min][1], Fraction(1, 4), Fraction(0), D):
            k_min += 1
        # Wait: condition is |theta_{k-1}| > 1/4, so max k is the largest k with |theta_{k-1}| > 1/4.
        # Loop stopped at first j with |theta_j| <= 1/4, so |theta_{j-1}| > 1/4 => max k is j!
        if D == 2:
            check(k_min == 1, f"D6: K_min(sqrt(2)) = {k_min}")
        elif D == 3:
            check(k_min == 2, f"D6: K_min(sqrt(3)) = {k_min}")
        elif D == 5:
            check(k_min == 0, f"D6: K_min(sqrt(5)) = {k_min}")

        # Verify universal sandwich and floor formula for ALL 1 <= M <= 300
        for M in range(1, 301):
            c = ostrowski_encode(M, a_list, q_list)
            k_a = next(i for i, ci in enumerate(c) if ci != 0)
            du, dv = quad_turn_dist(M, D)
            lo_u, lo_v = abs_theta[k_a + 1]
            hi_u, hi_v = abs_theta[k_a - 1]
            check(quad_gt(du, dv, lo_u, lo_v, D), f"D6: |theta_{{k+1}}| < ||M sqrt({D})|| M={M}")
            check(quad_lt(du, dv, hi_u, hi_v, D), f"D6: ||M sqrt({D})|| < |theta_{{k-1}}| M={M}")
            # Floor formula for {sqrt(D)} = sqrt(D) - a0:
            # floor(M * {sqrt(D)}) = sum c_{j+1} p_j - 1_{k_a odd}
            fl_fract_pred = sum(c[i] * p_list[i] for i in range(len(c))) - (1 if k_a % 2 == 1 else 0)
            fl_fract_true = quad_floor_mul(M, D) - M * a0
            check(fl_fract_pred == fl_fract_true, f"D6: universal Ostrowski floor D={D}, M={M}")

        # Verify K_min transition implication on 2^n for 0 <= n <= 150
        for n in range(151):
            M = 1 << n
            c = ostrowski_encode(M, a_list, q_list)
            k_a = next(i for i, ci in enumerate(c) if ci != 0)
            du, dv = quad_turn_dist(M, D)
            if quad_gt(du, dv, Fraction(1, 4), Fraction(0), D):
                check(k_a <= k_min, f"D6: transition at n={n} forces k_a <= {k_min} (D={D})")

    # 3. Verify CC-07 Fibonacci/Zeckendorf exact match for phi = (1 + sqrt(5))/2:
    # {phi} = (sqrt(5) - 1)/2 = [0; 1, 1, 1, ...], q_0 = 1 = F_2, q_1 = 1 = F_2? Wait:
    # Careful! For [0; 1, 1, 1, ...]: a_1 = 1, so c_1 < a_1 = 1 forces c_1 = 0 ALWAYS!
    # Thus Ostrowski representation of M uses q_1 = 1 = F_2, q_2 = 2 = F_3, q_3 = 3 = F_4, ...,
    # i.e. q_j = F_{j+1} for j >= 1, with k_alpha(M) >= 1 and k_Zeck(M) = k_alpha(M) + 1!
    a_phi = [1] * 250
    p_phi = [0, 1]
    q_phi = [1, 1]
    for _ in range(2, 251):
        p_phi.append(p_phi[-1] + p_phi[-2])
        q_phi.append(q_phi[-1] + q_phi[-2])
    # Exact |theta_k(phi)| = phi^{-(k+1)}? Check:
    # q_0*phi_f - p_0 = phi^{-1}; q_1*phi_f - p_1 = phi^{-1} - 1 = -phi^{-2};
    # q_2*phi_f - p_2 = 2 phi^{-1} - 1 = phi^{-3}! So |theta_k| = phi^{-(k+1)} for ALL k >= 0!
    # Check k_alpha(M) >= 1 (since a_1 = 1 => c_1 = 0 always), so k_Zeck = k_alpha + 1 >= 2,
    # and our universal sandwich |theta_{k_a+1}| < ||M phi|| < |theta_{k_a-1}| reads:
    # phi^{-(k_a + 2)} = phi^{-(k_Zeck + 1)} < ||M phi|| < phi^{-k_a} = phi^{1 - k_Zeck} —
    # RECOVERING CC-07 EXACTLY TO THE EXPONENT!
    inv_phi = [(Fraction(1), Fraction(0))]  # phi^{-m} = u + v*sqrt(5), phi^{-1} = -1/2 + 1/2 sqrt(5)
    for _ in range(1, 252):
        u, v = inv_phi[-1]
        inv_phi.append((Fraction(-1, 2) * u + Fraction(5, 2) * v, Fraction(1, 2) * u - Fraction(1, 2) * v))
    for M in range(1, 301):
        c = ostrowski_encode(M, a_phi, q_phi)
        check(c[0] == 0, f"D6: phi Ostrowski has c_1 = 0 (a_1 = 1) M={M}")
        k_a = next(i for i, ci in enumerate(c) if ci != 0)
        k_zeck = k_a + 1
        check(k_zeck >= 2, f"D6: k_Zeck >= 2 M={M}")
        # ||M * phi|| = ||M * (1/2 + 1/2 sqrt(5))||
        # floor(M * phi) = (M + isqrt(5 M^2)) // 2
        fl_phi = (M + math.isqrt(5 * M * M)) // 2
        # Compare M*phi - fl_phi < 1/2 iff M*sqrt(5) < 2*fl_phi + 1 - M
        rhs_int = 2 * fl_phi + 1 - M
        if rhs_int > 0 and 5 * M * M < rhs_int * rhs_int:
            du, dv = Fraction(M, 2) - fl_phi, Fraction(M, 2)
        else:
            du, dv = fl_phi + 1 - Fraction(M, 2), Fraction(-M, 2)
        lo_u, lo_v = inv_phi[k_zeck + 1]
        hi_u, hi_v = inv_phi[k_zeck - 1]
        check(quad_gt(du, dv, lo_u, lo_v, 5), f"D6: CC-07 lower bound phi^-(k+1) < ||M phi|| M={M}")
        check(quad_lt(du, dv, hi_u, hi_v, 5), f"D6: CC-07 upper bound ||M phi|| < phi^(1-k) M={M}")

    # 4. Base-3 fixed-point Ostrowski check for sqrt(2):
    # F_3 = {0, 1/2}. Check Ostrowski sandwich for BOTH alpha_0 = {sqrt(2)} and alpha_1 = {sqrt(2) - 1/2}!
    # Note: sqrt(2) - 1/2 = (2*sqrt(2) - 1)/2 = [0; 1, 10, 1, 1, 2, ...] (periodic CF of (sqrt(8) - 1)/2).
    # Compute exact periodic CF of alpha_1 = (sqrt(8) - 1)/2 = sqrt(2) - 1/2:
    # (sqrt(8) - 1)/2: P_0 = -1, Q_0 = 2, D_cf = 8 (note Q_0 | D_cf - P_0^2? 2 nmid 7! Scale by 2: (sqrt(32)-2)/4, Q=4 | 32-4=28!)
    P_cf, Q_cf, D_cf = -2, 4, 32
    a_b3 = []
    for _ in range(120):
        # floor((P_cf + sqrt(D_cf)) / Q_cf)
        num = P_cf + math.isqrt(D_cf)
        a_i = num // Q_cf
        a_b3.append(a_i)
        P_cf = a_i * Q_cf - P_cf
        Q_cf = (D_cf - P_cf * P_cf) // Q_cf
    check(a_b3[0] == 0, "D6: alpha_1 = sqrt(2) - 1/2 in (0, 1)")
    a_b3_frac = a_b3[1:]
    p_b3 = [0, 1]
    q_b3 = [1, a_b3_frac[0]]
    for k in range(1, len(a_b3_frac)):
        p_b3.append(a_b3_frac[k] * p_b3[-1] + p_b3[-2])
        q_b3.append(a_b3_frac[k] * q_b3[-1] + q_b3[-2])
    # Exact |theta_k(alpha_1)| = |q_k*(sqrt(2) - 1/2) - p_k| = (-1)^k * (q_k*sqrt(2) - (q_k/2 + p_k))
    th_b3 = {-1: (Fraction(1), Fraction(0))}
    for k in range(len(a_b3_frac) - 1):
        sgn = 1 if (k % 2 == 0) else -1
        uk = -sgn * (Fraction(q_b3[k], 2) + p_b3[k])
        vk = Fraction(sgn * q_b3[k])
        check(quad_cmp_zero(uk, vk, 2) > 0, f"D6: base-3 |theta_{k}(sqrt(2)-1/2)| > 0")
        th_b3[k] = (uk, vk)
    # Check Ostrowski sandwich for M = 3^n (0 <= n <= 50)
    for n in range(51):
        M = 3 ** n
        c = ostrowski_encode(M, a_b3_frac, q_b3)
        k_a = next(i for i, ci in enumerate(c) if ci != 0)
        # ||M * (sqrt(2) - 1/2)||:
        # M*(sqrt(2) - 1/2) = (-M/2) + M*sqrt(2). floor = (isqrt(4*M^2*2) - M) // 2
        fl_1 = (math.isqrt(8 * M * M) - M) // 2
        # Compare M*(sqrt(2) - 1/2) - fl_1 < 1/2 iff 2*M*sqrt(2) < 2*fl_1 + M + 1
        rhs_1 = 2 * fl_1 + M + 1
        if rhs_1 > 0 and 8 * M * M < rhs_1 * rhs_1:
            du, dv = Fraction(-M, 2) - fl_1, Fraction(M)
        else:
            du, dv = fl_1 + 1 + Fraction(M, 2), Fraction(-M)
        check(quad_gt(du, dv, th_b3[k_a + 1][0], th_b3[k_a + 1][1], 2),
              f"D6: base-3 lower Ostrowski sandwich for sqrt(2)-1/2 at 3^{n}")
        check(quad_lt(du, dv, th_b3[k_a - 1][0], th_b3[k_a - 1][1], 2),
              f"D6: base-3 upper Ostrowski sandwich for sqrt(2)-1/2 at 3^{n}")


# ===========================================================================
# AST Self-Audit: Zero floats in all [exact] / [encl] code above!
# ===========================================================================

def verify_ast_zero_floats():
    """Verify via AST that no float/complex literal, true-division, or float call occurs outside isolated finite measurements."""
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    # Audit module-level statements (excluding run_isolated_finite_measurements) and all other top-level functions.
    forbidden_funcs = {"float", "complex", "round"}
    allowed_math = {"floor", "isqrt", "comb", "gcd", "lcm"}
    checked_fns = 0
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            if node.name == "run_isolated_finite_measurements":
                continue
            checked_fns += 1
            scope_label = node.name
        else:
            scope_label = "<module>"
        for sub in ast.walk(node):
            if isinstance(sub, ast.Constant) and isinstance(sub.value, (float, complex)):
                raise AssertionError(f"AST float/complex literal {sub.value} in {scope_label}:{sub.lineno}")
            if isinstance(sub, (ast.BinOp, ast.AugAssign)) and isinstance(sub.op, ast.Div):
                raise AssertionError(f"AST true-division `/` in {scope_label}:{sub.lineno}")
            if isinstance(sub, ast.BinOp) and isinstance(sub.op, ast.Pow):
                if isinstance(sub.right, ast.UnaryOp) and isinstance(sub.right.op, ast.USub):
                    raise AssertionError(f"AST negative exponent `**` in {scope_label}:{sub.lineno}")
            if isinstance(sub, ast.Call):
                if isinstance(sub.func, ast.Name) and sub.func.id in forbidden_funcs:
                    raise AssertionError(f"AST {sub.func.id}() call in {scope_label}:{sub.lineno}")
                if isinstance(sub.func, ast.Name) and sub.func.id == "pow" and len(sub.args) == 2:
                    raise AssertionError(f"AST 2-arg pow() call in {scope_label}:{sub.lineno}")
            if (isinstance(sub, ast.Attribute)
                    and isinstance(sub.value, ast.Name)
                    and sub.value.id == "math"
                    and sub.attr not in allowed_math):
                raise AssertionError(f"AST math.{sub.attr} in {scope_label}:{sub.lineno}")
    check(checked_fns == 36, f"AST self-audit checked all {checked_fns} exact top-level functions with zero floats")
    return checked_fns


# ===========================================================================
# Isolated [finite] / [float] measurements (BEARS ON NO ASYMPTOTIC LIMIT!)
# ===========================================================================

def run_isolated_finite_measurements():
    print("\n--- [finite] / [float] measurements (bear on NO asymptotic limit) ---")
    # 1. Pell-Ostrowski least-index frequencies for sqrt(2) on n < 2000
    a_list_2, _, q_list_2 = cf_convergents_fract_sqrt(2, 1800)
    N_m = 2000
    k_pells = []
    for n in range(N_m):
        c = ostrowski_encode(1 << n, a_list_2, q_list_2)
        k_pells.append(next(i for i, ci in enumerate(c) if ci != 0) + 1)
    for K in (1, 2, 3, 4, 6, 8):
        cnt = sum(1 for k in k_pells if k <= K)
        print(f"  [finite] sqrt(2) P(k_Pell(2^n) <= {K} | n < {N_m}) = {cnt}/{N_m} = {cnt / N_m:.4f}")
    print(f"  [finite] sqrt(2) max k_Pell(2^n) for n < {N_m} = {max(k_pells)}")

    # 2. Best c(2/D^2) for odd D <= 99 (exact fractions printed as float for readability)
    best_pairs = []
    for D in (3, 5, 7, 9, 11, 13, 15, 17):
        c = orbit_density_I2(Fraction(2, D * D))
        best_pairs.append((D, c, math.sqrt(2 * float(c))))
    print("  [finite] Exact D4 constants sqrt(2*c(2/D^2)) for sqrt(2)/D:")
    for D, c, coeff in best_pairs:
        print(f"    D={D:2d}: c(2/{D*D:3d}) = {str(c):>6s}, coeff = {coeff:.4f}")

    # 3. Finite measurements of sigma_1/N, chi_N/N, f_1 on N = 2048 for sqrt(2), sqrt(2)/3, 1/sqrt(3), 1/sqrt(5)
    N_dig = 2048
    for name, D, an, ad, cn, cd in [
        ("sqrt(2)", 2, 0, 1, 1, 1),
        ("sqrt(2)/3", 2, 0, 1, 1, 3),
        ("sqrt(2)+1/3", 2, 1, 3, 1, 1),
        ("1/sqrt(3)", 3, 0, 1, 1, 3),
        ("1/sqrt(5)", 5, 0, 1, 1, 5),
    ]:
        den = ad * cd
        S = math.isqrt((1 << (2 * N_dig)) * cn * cn * ad * ad * D)
        xN = ((1 << N_dig) * an * cd + S) // den
        bits = [(xN >> (N_dig - 1 - i)) & 1 for i in range(N_dig)]
        f1 = sum(bits) / N_dig
        chi = sum(1 for i in range(N_dig - 1) if bits[i] != bits[i + 1])
        # DP for sigma_1
        INF = 10**9
        dp = {0: 0, 1: 0}
        for d in bits:
            ndp = {0: INF, 1: INF}
            for c_prev, cost in dp.items():
                for a in (-1, 0, 1):
                    c_next = 2 * c_prev + a - d
                    if c_next in (0, 1):
                        nc = cost + (1 if a != 0 else 0)
                        if nc < ndp[c_next]:
                            ndp[c_next] = nc
            dp = ndp
        sig = min(dp.values())
        print(f"  [finite] {name:12s} (N={N_dig}): f1={f1:.4f}, chi/N={chi/N_dig:.4f}, sigma1/N={sig/N_dig:.4f}")


def main():
    verify_d1()
    c1 = (EXACT_CHECKS, ENCL_CHECKS)
    verify_d2()
    c2 = (EXACT_CHECKS - c1[0], ENCL_CHECKS - c1[1])
    verify_d3()
    c3 = (EXACT_CHECKS - c1[0] - c2[0], ENCL_CHECKS - c1[1] - c2[1])
    verify_d4()
    c4 = (EXACT_CHECKS - c1[0] - c2[0] - c3[0], ENCL_CHECKS - c1[1] - c2[1] - c3[1])
    verify_d5()
    c5 = (EXACT_CHECKS - c1[0] - c2[0] - c3[0] - c4[0], ENCL_CHECKS - c1[1] - c2[1] - c3[1] - c4[1])
    verify_d6()
    c6 = (EXACT_CHECKS - c1[0] - c2[0] - c3[0] - c4[0] - c5[0],
          ENCL_CHECKS - c1[1] - c2[1] - c3[1] - c4[1] - c5[1])
    checked_fns = verify_ast_zero_floats()
    c_ast = (EXACT_CHECKS - c1[0] - c2[0] - c3[0] - c4[0] - c5[0] - c6[0],
             ENCL_CHECKS - c1[1] - c2[1] - c3[1] - c4[1] - c5[1] - c6[1])
    print("Phase 27 Track D exact verification summary:")
    print(f"  D1:  exact={c1[0]}, encl={c1[1]}")
    print(f"  D2:  exact={c2[0]}, encl={c2[1]}")
    print(f"  D3:  exact={c3[0]}, encl={c3[1]}")
    print(f"  D4:  exact={c4[0]}, encl={c4[1]}")
    print(f"  D5:  exact={c5[0]}, encl={c5[1]}")
    print(f"  D6:  exact={c6[0]}, encl={c6[1]}")
    print(f"  AST: exact={c_ast[0]}, encl={c_ast[1]} ({checked_fns} audited top-level functions)")
    print(f"  TOTAL: {CHECKS} checks (exact={EXACT_CHECKS}, encl={ENCL_CHECKS}); AST zero-float CLEAN.")
    run_isolated_finite_measurements()
    print("\nAll Phase 27 Track D checks passed.")


if __name__ == "__main__":
    main()
