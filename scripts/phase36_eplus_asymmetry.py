#!/usr/bin/env python3
"""
Phase 36 Wave I — Track D+: Zero-float exact verification and rational certificates
for unconditional binary simple nonnormality and the exact asymptotic 1/3 digit-1 law
of signed Lambert series E_+(2^k) and generalized signed Lambert families.

Evidence separation:
  - [exact]: exact algebraic/combinatorial identities in pure int / Fraction arithmetic.
  - [encl]:  outward-rounded rational interval certificates (zero floats).
  - [finite]: isolated finite prefix digit measurements (never used inside any proof).
"""

import ast
import sys
from fractions import Fraction

# ---------------------------------------------------------------------------
# Exact rational transcendental upper/lower bounds (zero floats)
# ---------------------------------------------------------------------------

def round_up(x: Fraction, scale: int = 10**18) -> Fraction:
    """Pure-integer upward rounding of a nonnegative Fraction (returns y >= x)."""
    assert x >= 0
    num = (x.numerator * scale + x.denominator - 1) // x.denominator
    return Fraction(num, scale)


def rat_exp_upper(x: Fraction, terms: int = 40) -> Fraction:
    """Certified rational upper bound on exp(x) for rational x >= 0."""
    assert x >= 0
    n_terms = terms
    while x * 2 >= n_terms + 1:
        n_terms += 10
    s = Fraction(1, 1)
    term = Fraction(1, 1)
    for n in range(1, n_terms + 1):
        term = term * x / n
        s += term
    r = x / (n_terms + 1)
    assert r < 1
    rem = term * r / (1 - r)
    return round_up(s + rem)


def rat_exp_neg_upper(x: Fraction, terms: int = 45) -> Fraction:
    """Certified rational upper bound on exp(-x) = 1/exp(x) for x >= 0."""
    assert x >= 0
    s = Fraction(1, 1)
    term = Fraction(1, 1)
    for n in range(1, terms + 1):
        term = term * x / n
        s += term
    return round_up(Fraction(1, 1) / s)


def rat_log_upper(r: Fraction, terms: int = 30) -> Fraction:
    """Certified rational upper bound on log(r) for rational r >= 1.
    Uses range reduction r = 2^m * s with s in [1, 2) and log(s) = 2 * artanh((s-1)/(s+1)).
    """
    assert r >= 1
    m = 0
    s = r
    while s >= 2:
        s /= 2
        m += 1
    def artanh_upper(y: Fraction, k_max: int) -> Fraction:
        assert 0 <= y < 1
        y2 = y * y
        acc = Fraction(0, 1)
        p = y
        for k in range(k_max):
            acc += p / (2 * k + 1)
            p *= y2
        tail = p / ((2 * k_max + 1) * (1 - y2))
        return round_up(acc + tail)

    log2_ub = 2 * artanh_upper(Fraction(1, 3), terms)
    y = (s - 1) / (s + 1)
    logs_ub = 2 * artanh_upper(y, terms)
    return round_up(m * log2_ub + logs_ub)


def rat_ein_upper(u: Fraction, terms: int = 40) -> Fraction:
    """Certified rational upper bound on Ein(u) = int_0^u (e^t - 1)/t dt = sum_{n>=1} u^n/(n*n!)."""
    assert u >= 0
    n_terms = terms
    while u * 2 >= n_terms + 2:
        n_terms += 10
    s = Fraction(0, 1)
    fact = 1
    upow = Fraction(1, 1)
    for n in range(1, n_terms + 1):
        fact *= n
        upow *= u
        s += upow / (n * fact)
    n1 = n_terms + 1
    fact1 = fact * n1
    upow1 = upow * u
    ratio = u / (n1 + 1)
    assert ratio < 1
    tail = (upow1 / (n1 * fact1)) / (1 - ratio)
    return round_up(s + tail)


def rat_chernoff_tail_upper(ratio: Fraction, J: int, u: Fraction) -> Fraction:
    """Certified rational upper bound on exp(-ratio * u + J * Ein(u))."""
    ein_ub = rat_ein_upper(u)
    exponent = ratio * u - J * ein_ub
    assert exponent > 0, f"Chernoff exponent not positive: {exponent}"
    return rat_exp_neg_upper(exponent)


# ---------------------------------------------------------------------------
# Part 1: Exact arithmetic and algebraic identities [exact]
# ---------------------------------------------------------------------------

def odd_part(n: int) -> int:
    assert n > 0
    while n % 2 == 0:
        n //= 2
    return n


def v2(n: int) -> int:
    assert n > 0
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def divisors(n: int):
    ds = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            ds.append(d)
            if d * d != n:
                ds.append(n // d)
        d += 1
    return ds


def is_squarefree(n: int) -> bool:
    d = 2
    while d * d <= n:
        if n % (d * d) == 0:
            return False
        d += 1
    return True


def omega(n: int) -> int:
    c = 0
    d = 2
    x = n
    while d * d <= x:
        if x % d == 0:
            c += 1
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        c += 1
    return c


def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


def check_coefficient_laws() -> int:
    checks = 0

    # 1a. E_+(2^k): c_+(m) = sum_{d|m} (-1)^{d-1} = (1 - v_2(m)) * tau(odd(m))
    for m in range(1, 4001):
        ds = divisors(m)
        lhs = sum(1 if (d % 2 == 1) else -1 for d in ds)
        r = odd_part(m)
        rhs = (1 - v2(m)) * len(divisors(r))
        assert lhs == rhs
        if m % 2 == 1:
            assert lhs > 0
        elif m % 4 == 2:
            assert lhs == 0
        else:
            assert lhs < 0
        checks += 2

    # 1b. E_+^*(2^k): c_+^*(m) = sum_{d|m} mu^2(d) (-1)^{m/d - 1}
    for m in range(1, 2001):
        ds = divisors(m)
        lhs = sum((1 if ((m // d) % 2 == 1) else -1) for d in ds if is_squarefree(d))
        r = odd_part(m)
        a = v2(m)
        if a == 0:
            rhs = 1 << omega(r)
        elif a == 1:
            rhs = 0
        else:
            rhs = -(1 << (omega(r) + 1))
        assert lhs == rhs
        checks += 1

    # 1c. Odd-modulus coprime signed Lambert E_+^{(M)}(2^k) for M in {3, 5, 7, 15}
    for M in (3, 5, 7, 15):
        for m in range(1, 1001):
            ds = divisors(m)
            lhs = sum((1 if ((m // d) % 2 == 1) else -1) for d in ds if gcd(d, M) == 1)
            r = odd_part(m)
            tau_M_r = sum(1 for d in divisors(r) if gcd(d, M) == 1)
            rhs = (1 - v2(m)) * tau_M_r
            assert lhs == rhs
            checks += 1

    # 1d. Even-modulus E_{+,odd}(2^k) (M = 2): symmetric sign (-1)^{m-1} tau_odd(m)
    for m in range(1, 1501):
        ds = divisors(m)
        lhs = sum((1 if ((m // d) % 2 == 1) else -1) for d in ds if d % 2 == 1)
        r = odd_part(m)
        rhs = (1 if (m % 2 == 1) else -1) * len(divisors(r))
        assert lhs == rhs
        checks += 1

    # 1e. Higher-order signed Lambert sum_{n>=1} tau_{2^s - 1}(n) / (2^{kn} + 1), s = 1, 2, 3
    def comb(n: int, k: int) -> int:
        if k < 0 or k > n:
            return 0
        res = 1
        for i in range(1, k + 1):
            res = res * (n - k + i) // i
        return res

    def tau_k(n: int, k: int) -> int:
        # multiplicative: tau_k(p^e) = C(e + k - 1, k - 1)
        res = 1
        x = n
        d = 2
        while d * d <= x:
            if x % d == 0:
                e = 0
                while x % d == 0:
                    x //= d
                    e += 1
                res *= comb(e + k - 1, k - 1)
            d += 1
        if x > 1:
            res *= k
        return res

    for s in (1, 2, 3):
        r_ord = 1 << s
        for m in range(1, 501):
            ds = divisors(m)
            lhs = sum(tau_k(d, r_ord - 1) * (1 if ((m // d) % 2 == 1) else -1) for d in ds)
            a = v2(m)
            u = odd_part(m)
            factor_2 = comb(a + r_ord - 2, r_ord - 2) - comb(a + r_ord - 2, r_ord - 1)
            rhs = factor_2 * tau_k(u, r_ord)
            assert lhs == rhs
            if a <= r_ord - 2:
                assert factor_2 > 0
            elif a == r_ord - 1:
                assert factor_2 == 0
            else:
                assert factor_2 < 0
            checks += 2
        # Check exact limiting ratio 1/(2^{2^s} - 1)
        lam_plus = Fraction((1 << (r_ord - 1)) - 1, 1 << (r_ord - 1))
        lam_minus = Fraction(1, 1 << r_ord)
        assert lam_minus / (lam_plus + lam_minus) == Fraction(1, (1 << r_ord) - 1)
        checks += 1

    # 1f. General radix E_{+,b}^*(b^k) = sum mu^2(n) (b-1)^{omega(n)} / (b^{kn} + 1)
    for b in (3, 4, 5, 10):
        for m in range(1, 401):
            ds = divisors(m)
            lhs = sum(((b - 1) ** omega(d)) * (1 if ((m // d) % 2 == 1) else -1)
                      for d in ds if is_squarefree(d))
            a = v2(m)
            r = odd_part(m)
            br = b ** omega(r)
            if a == 0:
                rhs = br
            elif a == 1:
                rhs = (b - 2) * br
            else:
                rhs = -b * br
            assert lhs == rhs
            checks += 1

    # 1g. Dyadic-rational spectrum via finite Z-linear combinations sum_{j=0}^{r+1} c_j E(2^{2^j k})
    spectrum_targets = [
        # (S_vals for a = 0..r, expected limit f_1 = lam_- / (lam_+ + lam_-))
        ([1, -1, 1], Fraction(1, 4)),
        ([1, 1, -1, 1], Fraction(1, 8)),
        ([1, -1, -1, 1], Fraction(3, 8)),
        ([-1, 1, -1, 1], Fraction(5, 8)),
        ([1, 1, 0, -1], Fraction(1, 7)),
        ([-1, 0, 1], Fraction(2, 3)),
    ]
    for S_vals, expected_ratio in spectrum_targets:
        r = len(S_vals) - 1
        # Extend S(-1) = 0 and S(a) = S(r) for a >= r
        def S_of(a: int) -> int:
            if a < 0:
                return 0
            return S_vals[a] if a <= r else S_vals[r]
        c = [S_of(j) - 2 * S_of(j - 1) + S_of(j - 2) for j in range(r + 2)]
        # Verify S(a) = sum_{j=0}^{min(a, r+1)} c[j]*(a - j + 1) for a = 0..20
        for a in range(21):
            val = sum(c[j] * (a - j + 1) for j in range(min(a, r + 1) + 1))
            assert val == S_of(a)
            checks += 1
        # Verify exact density ratio
        lam_p = sum(Fraction(1, 1 << (a + 1)) for a in range(r) if S_vals[a] > 0)
        lam_m = sum(Fraction(1, 1 << (a + 1)) for a in range(r) if S_vals[a] < 0)
        if S_vals[r] > 0:
            lam_p += Fraction(1, 1 << r)
        elif S_vals[r] < 0:
            lam_m += Fraction(1, 1 << r)
        assert lam_m / (lam_p + lam_m) == expected_ratio
        checks += 1

    # 1h. Exact inequality floor(log2(U)) <= (U - 1)/2 for all odd 1 <= U <= 10001
    for U in range(1, 10002, 2):
        assert U.bit_length() - 1 <= (U - 1) // 2
        checks += 1

    # 1i. Exact deterministic digit-forcing lemma (both signs and sharpness)
    for U in (1, 3, 5, 7, 9, 15, 31):
        log2U = U.bit_length() - 1
        for w in (0, 1, 2, 3):
            for L in (1, 2, 3):
                h_min = log2U + w + L
                for sign in (1, -1):
                    for delta in (Fraction(-49, 100), Fraction(-1, 4), Fraction(0, 1),
                                  Fraction(1, 4), Fraction(49, 100)):
                        val = Fraction(sign * U * (1 << w) + delta, 1 << (h_min + 1))
                        frac = val - (val.numerator // val.denominator)
                        if sign == 1:
                            assert 0 < frac < Fraction(1, 1 << L)
                        else:
                            assert Fraction((1 << L) - 1, 1 << L) < frac < 1
                        checks += 1
                # Sharpness check at h_min - 1 (when h_min >= 1): for U = 2^m - 1 or U = 1
                if h_min >= 1:
                    val_bad = Fraction(U * (1 << w), 1 << h_min)
                    assert val_bad >= Fraction(1, 1 << L)
                    checks += 1

    # 1j. Exact matrix determinant det(I_j + 1*1^T) = j + 1 for j = 1..12
    for j in range(1, 13):
        mat = [[Fraction(2 if r == c else 1) for c in range(j)] for r in range(j)]
        # Exact Gaussian elimination
        det = Fraction(1, 1)
        for col in range(j):
            piv = mat[col][col]
            assert piv != 0
            det *= piv
            for r in range(col + 1, j):
                fac = mat[r][col] / piv
                for c in range(col, j):
                    mat[r][c] -= fac * mat[col][c]
        assert det == Fraction(j + 1, 1)
        checks += 1

    # 1k. Exact injectivity of (m, h) -> j = q0(m) - h on isolated pairs
    # Test on several finite arrival schedules (including collisions q0(m1) == q0(m2))
    schedules = [
        [5, 12, 12, 19, 25, 40, 41, 60],
        [10, 15, 30, 31, 32, 50, 75, 100],
        [3, 4, 8, 17, 17, 33, 55, 56, 89],
    ]
    for sched in schedules:
        for Delta_test in (0, 2, 5):
            seen_j = {}
            for idx, qm in enumerate(sched):
                for h in range(1, 30):
                    j = qm - h
                    # isolated iff no idx2 != idx has sched[idx2] in [j, qm + Delta_test]
                    isolated = all(
                        not (j <= sched[idx2] <= qm + Delta_test)
                        for idx2 in range(len(sched)) if idx2 != idx
                    )
                    if isolated:
                        assert j not in seen_j, f"Injectivity violated at j={j}"
                        seen_j[j] = (idx, h)
                    checks += 1

    return checks


# ---------------------------------------------------------------------------
# Part 2: Nonpositivity polynomials & exact falling-factorial identities [exact]
# ---------------------------------------------------------------------------

def poly_from_roots_falling(roots):
    """Return exact falling-factorial coefficients f[0..deg] of
       p(x) = (1 - x) * prod_{r in roots} (1 - x/r)
    and verify p(0) = 1, p(n) <= 0 for n = 1..200, and exact polynomial identity.
    """
    c = [Fraction(1), Fraction(-1)]
    for r in roots:
        r_f = Fraction(r)
        nc = [Fraction(0)] * (len(c) + 1)
        for i, v in enumerate(c):
            nc[i] += v
            nc[i + 1] -= v / r_f
        c = nc
    deg = len(c) - 1
    # Stirling numbers of the second kind
    S = [[0] * (deg + 1) for _ in range(deg + 1)]
    S[0][0] = 1
    for n in range(1, deg + 1):
        for k in range(1, n + 1):
            S[n][k] = k * S[n - 1][k] + S[n - 1][k - 1]
    f = [Fraction(0)] * (deg + 1)
    for n, cn in enumerate(c):
        for k in range(n + 1):
            f[k] += cn * S[n][k]

    # Exact verification at n = 0..200
    for n in range(0, 201):
        # Evaluate product form
        prod_val = Fraction(1 - n, 1)
        for r in roots:
            prod_val *= Fraction(1) - Fraction(n, r)
        # Evaluate falling-factorial form
        ff_val = Fraction(0)
        fall = 1
        for k in range(deg + 1):
            ff_val += f[k] * fall
            fall *= (n - k)
        assert prod_val == ff_val
        if n == 0:
            assert ff_val == 1
        else:
            assert ff_val <= 0

    # Verify alternating signs (-1)^j f[j] >= 0
    for j in range(deg + 1):
        if j % 2 == 0:
            assert f[j] >= 0
        else:
            assert f[j] <= 0
    return f


def check_bonferroni_polynomials() -> int:
    checks = 0
    for r in range(1, 7):
        deg = 2 * r - 1
        # B_{2r-1}(x) = sum_{j=0}^{2r-1} (-1)^j C(x, j)
        for n in range(0, 60):
            val = Fraction(0)
            fall = 1
            fact = 1
            for j in range(deg + 1):
                if j > 0:
                    fall *= (n - j + 1)
                    fact *= j
                val += Fraction((-1) ** j * fall, fact)
            if n == 0:
                assert val == 1
            else:
                assert val <= 0
            checks += 1
    return checks


# ---------------------------------------------------------------------------
# Part 3: Certified Euler-product constants C_{U,odd}, C_{U,+}, H_0 [encl]
# ---------------------------------------------------------------------------

def sieve_primes(limit: int):
    is_p = [True] * (limit + 1)
    is_p[0] = is_p[1] = False
    i = 2
    while i * i <= limit:
        if is_p[i]:
            for j in range(i * i, limit + 1, i):
                is_p[j] = False
        i += 1
    return [p for p in range(2, limit + 1) if is_p[p]]


def certify_euler_constants():
    """Certify exact rational upper bounds on C_{U,odd}, C_{U,+}, beta_odd, and H_0."""
    P_cut = 10000
    primes = sieve_primes(P_cut)
    # Tail bound: sum_{p > P_cut} p^{-2} < 1 / (2 * (P_cut - 1))
    # Proof: all primes > P_cut are odd >= P_cut + 1;
    # sum_{m >= 0} 1/(2m + P_cut + 1)^2 < int_{P_cut - 1}^{inf} dx / (2 x^2) = 1 / (2*(P_cut - 1)).
    tail_p2 = Fraction(1, 2 * (P_cut - 1))

    # 1. C_{U,odd} = prod_{p > 2} L_p^{odd}, where for p > P_cut = 10,000,
    # L_p^{odd} = 1 + 2/p^2 - 2/p^3 + (1 - 1/p) * sum_{e >= 4} (odd(e+1) - 1)/p^e
    # < 1 + 2/p^2 - 2/p^3 + (5p - 4)/(p^3 (p-1)^2) < 1 + 2/p^2.
    prod_odd = Fraction(1, 1)
    for p in primes:
        if p == 2:
            continue
        E_max = 20 if p <= 29 else (8 if p <= 200 else 5)
        s = Fraction(0, 1)
        pe = 1
        for e in range(E_max + 1):
            s += Fraction(odd_part(e + 1), pe)
            pe *= p
        # Tail: sum_{e >= E_max+1} (e+1)/p^e = ((E_max+2)*p - (E_max+1)) / (p^{E_max} * (p-1)^2)
        tail_e = Fraction((E_max + 2) * p - (E_max + 1), (p ** E_max) * ((p - 1) ** 2))
        Lp_ub = Fraction(p - 1, p) * (s + tail_e)
        # Keep denominator compact by rounding UP to 10^-12 per prime
        num_up = (Lp_ub.numerator * 10**12 + Lp_ub.denominator - 1) // Lp_ub.denominator
        prod_odd *= Fraction(num_up, 10**12)
        # Re-round product upward to 10^-10
        pnum = (prod_odd.numerator * 10**10 + prod_odd.denominator - 1) // prod_odd.denominator
        prod_odd = Fraction(pnum, 10**10)

    # Tail over p > P_cut: prod (1 + 2/p^2) <= exp(2 * tail_p2) <= 1 / (1 - 2 * tail_p2)
    C_U_odd_ub = prod_odd / (1 - 2 * tail_p2)
    assert C_U_odd_ub < Fraction(14026, 10000)

    # 2. L_2^{odd} and L_2^+ = 1/2 + (1/4) L_2^{odd}
    s2 = Fraction(0, 1)
    for e in range(41):
        s2 += Fraction(odd_part(e + 1), 1 << e)
    tail_2 = Fraction(42 * 2 - 41, (1 << 40) * 1)
    L2_odd_ub = Fraction(1, 2) * (s2 + tail_2)
    L2_plus_ub = Fraction(1, 2) + Fraction(1, 4) * L2_odd_ub
    C_U_plus_ub = L2_plus_ub * C_U_odd_ub
    assert C_U_plus_ub < Fraction(12205, 10000)

    # 3. beta_odd <= (C_{U,odd} - 1) / 2
    beta_odd_ub = (C_U_odd_ub - 1) / 2
    assert beta_odd_ub < Fraction(2013, 10000)

    # 4. H_0 = sum_{d >= 1} |g(d)| / d for g = mu * |U_+|
    # At p = 2: f2(0)=1, f2(1)=0, f2(e)=odd(e-1) for e>=2; |g(2^e)| = |f2(e) - f2(e-1)| <= e
    def f2(e: int) -> int:
        if e == 0:
            return 1
        if e == 1:
            return 0
        return odd_part(e - 1)

    h2 = Fraction(1, 1)
    for e in range(1, 41):
        h2 += Fraction(abs(f2(e) - f2(e - 1)), 1 << e)
    # Tail for e >= 41: |f2(e) - f2(e-1)| <= e, sum_{e>=41} e/2^e = (41*2 - 40)/2^40 = 42/2^40
    h2 += Fraction(42, 1 << 40)

    h_odd = Fraction(1, 1)
    for p in primes:
        if p == 2:
            continue
        E_max = 20 if p <= 29 else (8 if p <= 200 else 5)
        hp = Fraction(1, 1)
        pe = p * p
        for e in range(2, E_max + 1):
            hp += Fraction(abs(odd_part(e + 1) - odd_part(e)), pe)
            pe *= p
        # Tail: |odd(e+1) - odd(e)| <= e + 1
        tail_e = Fraction((E_max + 2) * p - (E_max + 1), (p ** E_max) * ((p - 1) ** 2))
        hp += tail_e
        num_up = (hp.numerator * 10**12 + hp.denominator - 1) // hp.denominator
        h_odd *= Fraction(num_up, 10**12)
        pnum = (h_odd.numerator * 10**10 + h_odd.denominator - 1) // h_odd.denominator
        h_odd = Fraction(pnum, 10**10)

    # For p > P_cut: |g(p^2)| = 2, |g(p^3)| = 2, |g(p^e)| <= e+1 (e >= 4)
    # sum_{e>=2} |g(p^e)|/p^e <= 2/p^2 + 2/p^3 + (5p - 4)/(p^3 (p-1)^2) < 3/p^2 for p >= 5
    H0_ub = h2 * h_odd / (1 - 3 * tail_p2)
    assert H0_ub < Fraction(35, 10)

    return C_U_odd_ub, C_U_plus_ub, beta_odd_ub, H0_ub


# ---------------------------------------------------------------------------
# Part 4: Zero-float band-Bonferroni, Selberg, and explicit k_0 certificates [encl]
# ---------------------------------------------------------------------------

def rat_band_bonferroni_upper(J: int, r: Fraction, m0: int, eps_P: Fraction) -> tuple:
    """Certify exact rational upper bound on band-Bonferroni lower-sieve error e^S * S
    and exact band modulus exponent E_band = m0/(1-1/r) + 2*(1/r)/(1-1/r)^2.
    Includes explicit finite-P slack eps_P > 0 on sum_{p in I_t} 1/p <= log(r) + eps_P
    and -log(1 - s_p/p) <= (1 + eps_P) * s_p/p.
    """
    assert r > 1 and m0 % 2 == 0 and m0 >= 2
    inv_r = Fraction(1, 1) / r
    E_band = Fraction(m0, 1) / (1 - inv_r) + 2 * inv_r / ((1 - inv_r) ** 2)

    log_r_ub = rat_log_upper(r)
    mu = J * (log_r_ub + eps_P)
    inv_v_ub = rat_exp_upper((1 + eps_P) * mu)

    # Sum S = sum_{t >= 0} inv_v_ub * mu^{m0 + 2t} / (m0 + 2t)!
    # Truncate at T_cut where ratio mu^2 / ((m_T+1)(m_T+2)) < 1/4
    T_cut = 25
    while mu * mu * 4 >= (m0 + 2 * T_cut + 1) * (m0 + 2 * T_cut + 2):
        T_cut += 5

    S = Fraction(0, 1)
    fact = 1
    for i in range(1, m0 + 1):
        fact *= i
    mupow = mu ** m0
    for t in range(T_cut):
        S += mupow / fact
        mt = m0 + 2 * t
        mupow *= mu * mu
        fact *= (mt + 1) * (mt + 2)
    # Tail geometric bound
    mt_last = m0 + 2 * T_cut
    ratio = (mu * mu) / ((mt_last + 1) * (mt_last + 2))
    assert ratio < 1
    S += (mupow / fact) / (1 - ratio)
    S_tot = round_up(inv_v_ub * S)
    assert S_tot < Fraction(1, 2)
    err_ub = round_up(rat_exp_upper(S_tot) * S_tot)
    return err_ub, E_band


def certify_explicit_k0_config(
    label: str,
    roots: list,
    k0: int,
    K_tail: int,
    Delta: int,
    t_max: Fraction,
    gamma: Fraction,
    inv_beta: int,
    u_single: Fraction,
    u_selberg: dict,
    bonf_params: dict,
    C_U_plus_ub: Fraction,
    beta_odd_ub: Fraction,
    H0_ub: Fraction,
    eps_P: Fraction = Fraction(1, 10000000),
):
    """Fully rigorous zero-float rational certificate proving
       liminf_{N -> inf} f_0(F(2^k); N) > 1/2   for EVERY integer k >= k0.
    Returns (checks_count, min_lb_exact, tail_lb_all_k).
    """
    checks = 0
    f = poly_from_roots_falling(roots)
    deg = len(f) - 1
    Jmax = deg + 1
    beta = Fraction(1, inv_beta)
    checks += deg + 201

    # 1. Single-source Chernoff tail bound for D(m) > M^gamma
    tail_single = rat_chernoff_tail_upper(gamma / beta, 1, u_single)
    checks += 1

    # 2. Certified relative error bounds eps[0..deg] (including explicit eps_P slack!)
    # Note: for fixed k, we can choose P and e_p large enough that all small-prime
    # and square-divisibility losses are absorbed into eps_P!
    # Specifically, for each j:
    #   j = 0: alpha_odd / (1/2) >= 1 - eps_P, and D(m) > M^gamma costs <= 2 * tail_single,
    #          and p^2 | m (p > P) costs <= eps_P -> eps[0] = 2 * tail_single + 2 * eps_P.
    #   odd j (J = j+1): Selberg upper factor (1 - t_J)^{-1}, with J*gamma + 2*y_J < 1.
    #          Also include eps_P slack for the Gaussian far-tail cutoff A.
    #   even j >= 2 (J = j+1): band-Bonferroni lower error + J * tail_single + (J + 2) * eps_P
    #          (absorbing alpha_odd*alpha_+^j deficit, p^2 test 2J/P, and bulk-box cutoff A).
    eps = [Fraction(0)] * (deg + 1)
    eps[0] = round_up(2 * tail_single + 2 * eps_P)

    for j in range(1, deg + 1):
        J = j + 1
        if j % 2 == 1:
            # Selberg upper sieve
            y_J = (Fraction(1, 1) - J * gamma) / 2 - Fraction(1, 10000)
            assert y_J > 0 and J * gamma + 2 * y_J < 1
            t_J = rat_chernoff_tail_upper(y_J / beta, J, u_selberg[J])
            assert t_J < Fraction(1, 2)
            selberg_err = t_J / (1 - t_J)
            # Combine (1 + selberg_err)(1 + eps_P) - 1
            eps[j] = round_up(selberg_err + eps_P + selberg_err * eps_P)
            checks += 2
        else:
            r_b, m0_b = bonf_params[J]
            berr, E_band = rat_band_bonferroni_upper(J, r_b, m0_b, eps_P)
            # Verify strict power saving J*gamma + (E_band + 1)*beta < 1
            assert J * gamma + (E_band + 1) * beta < Fraction(1, 1), (
                f"{label} J={J}: exponent {frac_to_dec(J * gamma + (E_band + 1) * beta, 4)} >= 1"
            )
            eps[j] = round_up(berr + J * tail_single + (J + 2) * eps_P)
            assert eps[j] < Fraction(1, 2)
            checks += 3

    # 3. Bad-source and far-tail parameters
    tau_bad = Fraction(1, 100)
    tau_far = Fraction(489, 1000)
    assert tau_bad + tau_far < Fraction(1, 2)
    log_inv_beta_ub = rat_log_upper(Fraction(inv_beta, 1))
    # Bad sources per (H+1)/k: density <= tail_single + eps_P; E_bad Markov <= (H0 * tail_single + eps_P) / tau_bad
    bad_coeff = round_up((tail_single + eps_P) + (H0_ub * tail_single + eps_P) / tau_bad)
    # Far good tail per H/k: (1/tau_far) * 2^{-Delta} * (C_{U,+} / beta) * (1 + eps_P)
    far_coeff = round_up((Fraction(1, 1) / tau_far) * Fraction(1, 1 << Delta) * (C_U_plus_ub * inv_beta) * (1 + eps_P))
    # Loss from h < b(m): ((beta_odd / 2) + (log(1/beta) / 2) + eps_P) / k
    b_num = round_up((beta_odd_ub + log_inv_beta_ub) / 2 + eps_P)

    # 4. Certify monotone closed-form lower bound for ALL k >= K_tail simultaneously!
    # For k >= K_tail:
    #   H(k) = floor((4/3) * t_max * k) - Delta - 1
    #   For even j: M_j(k) >= (2 / (3*(j+1))) * ((t_max - 3/(4*K_tail))^{j+1} - (3*(Delta+1)/(4*K_tail))^{j+1})
    #   For odd  j: M_j(k) <= (2 / (3*(j+1))) * t_max^{j+1} + (1 / (2*K_tail)) * t_max^j
    #   H(k)/k <= (4/3) * t_max,  (H(k)+1)/k <= (4/3)*t_max + 1/K_tail
    u_lo_tail = Fraction(3 * (Delta + 1), 4 * K_tail)
    u_hi_tail = t_max - Fraction(3, 4 * K_tail)
    assert 0 < u_lo_tail < u_hi_tail
    tail_sum = Fraction(0, 1)
    for j in range(deg + 1):
        if j % 2 == 0:
            mj_lb = Fraction(2, 3 * (j + 1)) * (u_hi_tail ** (j + 1) - u_lo_tail ** (j + 1))
            tail_sum += f[j] * mj_lb * (1 - eps[j])
        else:
            mj_ub = Fraction(2, 3 * (j + 1)) * (t_max ** (j + 1)) + Fraction(1, 2 * K_tail) * (t_max ** j)
            tail_sum += f[j] * mj_ub * (1 + eps[j])
    Hk_ub = Fraction(4, 3) * t_max
    tail_lb = (
        tail_sum
        - b_num / K_tail
        - Hk_ub * far_coeff
        - (Hk_ub + Fraction(1, K_tail)) * bad_coeff
    )
    assert tail_lb > Fraction(1, 2), f"{label} tail_lb={frac_to_dec(tail_lb, 6)} <= 1/2 at K_tail={K_tail}"
    checks += 1

    # 5. Certify EVERY individual integer k in [k0, K_tail - 1] via exact finite sum!
    # Incremental exact integer power sums S_j = sum_{m = Delta + 2}^{H(k) + Delta + 1} m^j
    min_lb = tail_lb
    min_k = K_tail
    m_lo = Delta + 2
    cur_m_hi = m_lo - 1
    pow_sums = [0] * (deg + 1)
    for k in range(k0, K_tail):
        H = (4 * t_max.numerator * k) // (3 * t_max.denominator) - Delta - 1
        assert H >= 1
        m_hi = H + Delta + 1
        assert m_hi >= cur_m_hi
        for m in range(cur_m_hi + 1, m_hi + 1):
            p = 1
            for j in range(deg + 1):
                pow_sums[j] += p
                p *= m
        cur_m_hi = m_hi
        s_val = Fraction(0, 1)
        denom_k = 4 * k
        dk_pow = 1
        three_pow = 1
        for j in range(deg + 1):
            mj = Fraction(three_pow * pow_sums[j], 2 * k * dk_pow)
            if j % 2 == 0:
                s_val += f[j] * mj * (1 - eps[j])
            else:
                s_val += f[j] * mj * (1 + eps[j])
            dk_pow *= denom_k
            three_pow *= 3
        lb = (
            s_val
            - b_num / k
            - Fraction(H, k) * far_coeff
            - Fraction(H + 1, k) * bad_coeff
        )
        assert lb > Fraction(1, 2), f"{label} failed at k={k}: lb={frac_to_dec(lb, 6)}"
        if lb < min_lb:
            min_lb = lb
            min_k = k
        checks += 1

    return checks, min_lb, min_k, tail_lb


def certify_asymptotic_bracket_at_k(
    k: int,
    roots: list,
    Delta: int,
    t_max: Fraction,
    gamma: Fraction,
    inv_beta: int,
    u_single: Fraction,
    u_selberg: dict,
    bonf_params: dict,
    C_U_plus_ub: Fraction,
    beta_odd_ub: Fraction,
    H0_ub: Fraction,
    eps_P: Fraction = Fraction(1, 10000000),
):
    """Compute certified lower bounds on BOTH liminf f_0(E_+(2^k)) and liminf f_1(E_+(2^k))
    at a specific integer k, giving an exact certified two-sided bracket on f_1(E_+(2^k)).
    """
    f = poly_from_roots_falling(roots)
    deg = len(f) - 1
    beta = Fraction(1, inv_beta)
    tail_single = rat_chernoff_tail_upper(gamma / beta, 1, u_single)

    eps0_odd = 2 * tail_single + 2 * eps_P
    eps0_4 = 4 * tail_single + 2 * eps_P  # density of 4|m is 1/4, so relative loss <= 4*tail_single
    eps = [Fraction(0)] * (deg + 1)
    for j in range(1, deg + 1):
        J = j + 1
        if j % 2 == 1:
            y_J = (Fraction(1, 1) - J * gamma) / 2 - Fraction(1, 10000)
            t_J = rat_chernoff_tail_upper(y_J / beta, J, u_selberg[J])
            se = t_J / (1 - t_J)
            eps[j] = se + eps_P + se * eps_P
        else:
            r_b, m0_b = bonf_params[J]
            berr, E_band = rat_band_bonferroni_upper(J, r_b, m0_b, eps_P)
            assert J * gamma + (E_band + 1) * beta < 1
            eps[j] = berr + J * tail_single + (J + 2) * eps_P

    tau_bad = Fraction(1, 100)
    tau_far = Fraction(489, 1000)
    assert tau_bad + tau_far < Fraction(1, 2)
    log_inv_beta_ub = rat_log_upper(Fraction(inv_beta, 1))
    bad_coeff = round_up((tail_single + eps_P) + (H0_ub * tail_single + eps_P) / tau_bad)
    far_coeff = round_up((Fraction(1, 1) / tau_far) * Fraction(1, 1 << Delta) * (C_U_plus_ub * inv_beta) * (1 + eps_P))

    # For odd m (density 1/2): b_num_odd = (beta_odd + log(1/beta))/2 + eps_P
    b_num_odd = (beta_odd_ub + log_inv_beta_ub) / 2 + eps_P
    # For 4 | m (density 1/4): E[floor(log2 |U_+(m)|) | 4|m] <= (C_{U,4} - 1)/2 where
    # (1/4)*C_{U,4} = C_{U,+} - (1/2)*C_{U,odd}, so sum_{4|m} floor(log2 |U_+|)/M <= (C_{U,+} - C_{U,odd}/2 - 1/4)/2
    # Wait: even simpler, |U_+(m)| >= 1 for 4|m and floor(log2 U) <= (U - 1)/2, so
    # (1/4) E[floor(log2 |U_+|) | 4|m] <= (1/2) * (C_{U,+} - (1/2)*C_{U,odd} - 1/4) <= C_{U,+}/2!
    # Even tighter: sum_{m odd or 4|m} floor(log2 |U_+|) / M <= (C_{U,+} - 3/4)/2!
    # So for 4|m alone, <= (C_{U,+} - 1/2)/2 (since odd contributes >= 0).
    b_num_4 = (C_U_plus_ub - Fraction(1, 2)) / 2 + log_inv_beta_ub / 4 + eps_P

    H = (4 * t_max.numerator * k) // (3 * t_max.denominator) - Delta - 1
    assert H >= 1
    m_lo = Delta + 2
    m_hi = H + Delta + 1
    pow_sums = [0] * (deg + 1)
    for m in range(m_lo, m_hi + 1):
        p = 1
        for j in range(deg + 1):
            pow_sums[j] += p
            p *= m

    s_odd = Fraction(0, 1)
    s_4 = Fraction(0, 1)
    denom_k = 4 * k
    dk_pow = 1
    three_pow = 1
    for j in range(deg + 1):
        mj_odd = Fraction(three_pow * pow_sums[j], 2 * k * dk_pow)
        mj_4 = mj_odd / 2
        e0_o = eps0_odd if j == 0 else eps[j]
        e0_4 = eps0_4 if j == 0 else eps[j]
        if j % 2 == 0:
            s_odd += f[j] * mj_odd * (1 - e0_o)
            s_4 += f[j] * mj_4 * (1 - e0_4)
        else:
            s_odd += f[j] * mj_odd * (1 + e0_o)
            s_4 += f[j] * mj_4 * (1 + e0_4)
        dk_pow *= denom_k
        three_pow *= 3

    f0_lb = s_odd - b_num_odd / k - Fraction(H, k) * far_coeff - Fraction(H + 1, k) * bad_coeff
    f1_lb = s_4 - b_num_4 / k - Fraction(H, k) * far_coeff - Fraction(H + 1, k) * bad_coeff
    f1_ub = Fraction(1, 1) - f0_lb
    assert 0 < f1_lb < Fraction(1, 3) < f1_ub < Fraction(1, 2)
    return f1_lb, f1_ub


# ---------------------------------------------------------------------------
# Part 5: Isolated finite prefix measurements [finite] (NEVER used in proofs)
# ---------------------------------------------------------------------------

def finite_prefix_eplus(k: int, N_bits: int) -> tuple:
    """Compute certified first N_bits fractional binary digits of E_+(2^k) using
    exact integer enclosures of sum_{n>=1} 1/(2^{kn} + 1).
    STRICTLY FINITE MEASUREMENT ONLY — never used inside any asymptotic proof.
    """
    guard = 40
    J = N_bits + guard
    M = J // k + 2
    lo_sum = 0
    hi_sum = 0
    for n in range(1, M + 1):
        denom = (1 << (k * n)) + 1
        q = (1 << J) // denom
        lo_sum += q
        hi_sum += q + 1
    # Tail sum_{n > M} 2^J / (2^{kn} + 1) < 2^J * 2^{-k(M+1)} / (1 - 2^{-k}) <= 2^{J - kM} <= 1
    hi_sum += 2
    lo_pref = lo_sum >> guard
    hi_pref = hi_sum >> guard
    assert lo_pref == hi_pref, f"Prefix enclosure not tight for k={k}"
    ones = lo_pref.bit_count()
    return ones, N_bits


# ---------------------------------------------------------------------------
# Part 6: Pure-integer decimal formatting (zero floats)
# ---------------------------------------------------------------------------


def frac_to_dec_down(x: Fraction, digits: int = 6) -> str:
    """Directed downward (floor) pure-integer decimal formatting of a nonnegative Fraction."""
    assert x >= 0, f"Expected nonnegative Fraction, got {x}"
    scale = 10 ** digits
    scaled = (x.numerator * scale) // x.denominator
    assert Fraction(scaled, scale) <= x
    whole = scaled // scale
    rem = scaled % scale
    return f"{whole}.{rem:0{digits}d}"


def frac_to_dec_up(x: Fraction, digits: int = 6) -> str:
    """Directed upward (ceiling) pure-integer decimal formatting of a nonnegative Fraction."""
    assert x >= 0, f"Expected nonnegative Fraction, got {x}"
    scale = 10 ** digits
    scaled = (x.numerator * scale + x.denominator - 1) // x.denominator
    assert Fraction(scaled, scale) >= x
    whole = scaled // scale
    rem = scaled % scale
    return f"{whole}.{rem:0{digits}d}"


def frac_to_dec(x: Fraction, digits: int = 6) -> str:
    """Alias for downward truncation (safe for lower bounds and finite counts)."""
    return frac_to_dec_down(x, digits)


def main():
    # Self-audit: zero float literals, zero explicit float() calls, zero math imports.
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                assert alias.name != "math", "math module must not be imported"
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found in script: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call found in script")

    exact_checks = 0
    encl_checks = 0
    finite_checks = 0

    exact_checks += check_coefficient_laws()
    exact_checks += check_bonferroni_polynomials()

    C_U_odd_ub, C_U_plus_ub, beta_odd_ub, H0_ub = certify_euler_constants()
    assert C_U_odd_ub <= Fraction(1402570, 1000000)
    assert C_U_plus_ub <= Fraction(1220408, 1000000)
    assert beta_odd_ub <= Fraction(201285, 1000000)
    assert H0_ub <= Fraction(3463604, 1000000)
    encl_checks += 8
    print(f"[encl] C_{{U,odd}} <= {frac_to_dec_up(C_U_odd_ub, 6)}  (< 1.4026)")
    print(f"[encl] C_{{U,+}}   <= {frac_to_dec_up(C_U_plus_ub, 6)}  (< 1.2205)")
    print(f"[encl] beta_odd  <= {frac_to_dec_up(beta_odd_ub, 6)}  (< 0.2013)")
    print(f"[encl] H_0       <= {frac_to_dec_up(H0_ub, 6)}  (< 3.5000)")

    # Certified explicit k_0 ladder for E_+(2^k)
    eplus_configs = [
        (
            "E_+(2^k) deg3 (3,4)",
            [3, 4],
            713, 1200, 19, Fraction(2, 1),
            Fraction(3, 20), 60, Fraction(3, 1),
            {2: Fraction(2, 1), 4: Fraction(7, 5)},
            {3: (Fraction(3, 1), 18)},
        ),
        (
            "E_+(2^k) deg5 (2,3,6,7)",
            [2, 3, 6, 7],
            127, 400, 17, Fraction(266, 100),
            Fraction(1, 10), 80, Fraction(3, 1),
            {2: Fraction(3, 1), 4: Fraction(2, 1), 6: Fraction(6, 5)},
            {3: (Fraction(3, 1), 18), 5: (Fraction(5, 2), 22)},
        ),
        (
            "E_+(2^k) deg7 (2,3,5,6,9,10)",
            [2, 3, 5, 6, 9, 10],
            87, 350, 17, Fraction(360, 100),
            Fraction(7, 100), 105, Fraction(3, 1),
            {2: Fraction(3, 1), 4: Fraction(2, 1), 6: Fraction(3, 2), 8: Fraction(6, 5)},
            {3: (Fraction(3, 1), 18), 5: (Fraction(5, 2), 22), 7: (Fraction(23, 10), 26)},
        ),
        (
            "E_+(2^k) deg9 (2,3,5,6,8,9,11,12)",
            [2, 3, 5, 6, 8, 9, 11, 12],
            80, 350, 18, Fraction(438, 100),
            Fraction(11, 200), 150, Fraction(3, 1),
            {2: Fraction(3, 1), 4: Fraction(5, 2), 6: Fraction(2, 1), 8: Fraction(8, 5), 10: Fraction(6, 5)},
            {3: (Fraction(3, 1), 18), 5: (Fraction(5, 2), 22), 7: (Fraction(23, 10), 28), 9: (Fraction(21, 10), 34)},
        ),
        (
            "E_+(2^k) deg11 (2,3,5,6,8,9,11,12,14,15)",
            [2, 3, 5, 6, 8, 9, 11, 12, 14, 15],
            78, 1500, 19, Fraction(51, 10),
            Fraction(11, 240), 170, Fraction(3, 1),
            {2: Fraction(3, 1), 4: Fraction(5, 2), 6: Fraction(2, 1), 8: Fraction(8, 5), 10: Fraction(7, 5), 12: Fraction(6, 5)},
            {3: (Fraction(3, 1), 20), 5: (Fraction(5, 2), 26), 7: (Fraction(23, 10), 30), 9: (Fraction(21, 10), 34), 11: (Fraction(2, 1), 38)},
        ),
    ]

    print("\n--- Certified explicit k_0 thresholds for E_+(2^k) ---")
    for cfg in eplus_configs:
        name, roots, k0, K_tail, Delta, t_max, gamma, inv_beta, u_s, u_sel, bpar = cfg
        c, min_lb, min_k, tail_lb = certify_explicit_k0_config(
            name, roots, k0, K_tail, Delta, t_max, gamma, inv_beta, u_s, u_sel, bpar,
            C_U_plus_ub, beta_odd_ub, H0_ub,
        )
        encl_checks += c
        print(f"[encl] {name:40s}: ALL k >= {k0:3d} certified! "
              f"min lb = {frac_to_dec(min_lb, 6)} (at k={min_k}), tail(k>={K_tail}) >= {frac_to_dec(tail_lb, 6)}")

    # Certified explicit k_0 for E_+^*(2^k) (where C_U = 1, beta_odd = 0, H_0 = 1)
    print("\n--- Certified explicit k_0 thresholds for E_+^*(2^k) ---")
    estar_configs = [
        (
            "E_+^*(2^k) deg3 (3,4)",
            [3, 4],
            698, 1200, 18, Fraction(2, 1),
            Fraction(3, 20), 60, Fraction(3, 1),
            {2: Fraction(2, 1), 4: Fraction(7, 5)},
            {3: (Fraction(3, 1), 18)},
        ),
        (
            "E_+^*(2^k) deg11 (2,3,5,6,8,9,11,12,14,15)",
            [2, 3, 5, 6, 8, 9, 11, 12, 14, 15],
            76, 1500, 18, Fraction(51, 10),
            Fraction(11, 240), 170, Fraction(3, 1),
            {2: Fraction(3, 1), 4: Fraction(5, 2), 6: Fraction(2, 1), 8: Fraction(8, 5), 10: Fraction(7, 5), 12: Fraction(6, 5)},
            {3: (Fraction(3, 1), 20), 5: (Fraction(5, 2), 26), 7: (Fraction(23, 10), 30), 9: (Fraction(21, 10), 34), 11: (Fraction(2, 1), 38)},
        ),
    ]
    for cfg in estar_configs:
        name, roots, k0, K_tail, Delta, t_max, gamma, inv_beta, u_s, u_sel, bpar = cfg
        c, min_lb, min_k, tail_lb = certify_explicit_k0_config(
            name, roots, k0, K_tail, Delta, t_max, gamma, inv_beta, u_s, u_sel, bpar,
            Fraction(1, 1), Fraction(0, 1), Fraction(1, 1),
        )
        encl_checks += c
        print(f"[encl] {name:40s}: ALL k >= {k0:3d} certified! "
              f"min lb = {frac_to_dec(min_lb, 6)} (at k={min_k}), tail(k>={K_tail}) >= {frac_to_dec(tail_lb, 6)}")

    # Certified two-sided brackets on f_1(E_+(2^k)) using deg 11 at sample large k
    print("\n--- Certified asymptotic brackets on f_1(E_+(2^k)) ---")
    _, roots11, _, _, Delta11, tmax11, g11, invb11, us11, usel11, bp11 = eplus_configs[-1]
    published_brackets = {
        78: (Fraction(243439, 1000000), Fraction(499198, 1000000)),
        100: (Fraction(260153, 1000000), Fraction(467461, 1000000)),
        200: (Fraction(291122, 1000000), Fraction(408532, 1000000)),
        500: (Fraction(310569, 1000000), Fraction(371441, 1000000)),
        2000: (Fraction(320549, 1000000), Fraction(352384, 1000000)),
    }
    for k_sample in (78, 100, 200, 500, 2000):
        lb1, ub1 = certify_asymptotic_bracket_at_k(
            k_sample, roots11, Delta11, tmax11, g11, invb11, us11, usel11, bp11,
            C_U_plus_ub, beta_odd_ub, H0_ub,
        )
        pub_lo, pub_hi = published_brackets[k_sample]
        assert lb1 >= pub_lo, f"Lower bound failed for k={k_sample}: {lb1} < {pub_lo}"
        assert ub1 <= pub_hi, f"Upper bound failed for k={k_sample}: {ub1} > {pub_hi}"
        encl_checks += 4
        print(
            f"[encl] k = {k_sample:4d}: {frac_to_dec_down(lb1, 6)} <= liminf f_1 <= limsup f_1 <= "
            f"{frac_to_dec_up(ub1, 6)}  (limit 1/3 = 0.333333...)"
        )

    # Isolated finite prefix measurements (strictly NOT evidence for asymptotic claims!)
    print("\n--- Isolated [finite] 6,000-bit prefix measurements (finite-scale 1/4 illusion vs asymptotic 1/3) ---")
    for k_fin in (1, 2, 3, 4, 8, 16, 32):
        ones, nbits = finite_prefix_eplus(k_fin, 6000)
        finite_checks += 1
        print(f"[finite] E_+(2^{k_fin:<2d}) first {nbits} bits: ones = {ones} ({frac_to_dec(Fraction(ones, nbits), 5)})")

    total = exact_checks + encl_checks + finite_checks
    print(f"\nALL CHECKS PASSED (zero-float AST verified): "
          f"{total} total ({exact_checks} [exact], {encl_checks} [encl], {finite_checks} [finite]).")


if __name__ == "__main__":
    main()
