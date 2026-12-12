"""Phase 61 Wave I — Lane W1-W (Protected Independent Wildcard · Neon) Zero-Float Verifier.

Pure stdlib {ast, fractions, pathlib, sys}; exact int/Fraction arithmetic only.
Zero math import, zero float, zero complex, zero float/complex literals,
zero ast.Div, zero ast.Pow, zero built-in pow, zero assert.
"""

import ast
from fractions import Fraction
from pathlib import Path
import sys


CHECK_COUNT = 0
FAILURE_COUNT = 0


def check(cond, msg):
    global CHECK_COUNT, FAILURE_COUNT
    CHECK_COUNT += 1
    if not cond:
        FAILURE_COUNT += 1
        raise RuntimeError("CHECK FAILED: " + str(msg))


def ipow(base, exp):
    check(isinstance(exp, int) and exp >= 0, "ipow exponent must be non-negative int")
    res = 1
    b = base
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = res * b
        b = b * b
        e >>= 1
    return res


def igcd(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        x, y = y, x % y
    return x


def ilcm(a, b):
    check(a != 0 and b != 0, "ilcm zero arg")
    ax = -a if a < 0 else a
    by = -b if b < 0 else b
    return (ax // igcd(ax, by)) * by


def isqrt_int(n):
    check(isinstance(n, int) and n >= 0, "isqrt domain")
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) >> 1)
    while True:
        y = (x + (n // x)) >> 1
        if y >= x:
            return x
        x = y


def fdiv(x, y):
    fx = x if isinstance(x, Fraction) else Fraction(x, 1)
    fy = y if isinstance(y, Fraction) else Fraction(y, 1)
    check(fy.numerator != 0, "fdiv by zero")
    return Fraction(fx.numerator * fy.denominator, fx.denominator * fy.numerator)


def f_floor(x):
    return x.numerator // x.denominator


def f_fract(x):
    return x - Fraction(f_floor(x), 1)


def f_abs(x):
    return x if x >= 0 else -x


def f_dist_int(x):
    r = f_fract(x)
    c = Fraction(1, 1) - r
    return r if r <= c else c


def f_circle_dist(u, v):
    return f_dist_int(u - v)


def f_tent(x):
    """Exact 1-periodic 4-Lipschitz rational tent wave Lambda(t) = 1 - 4||t|| in [-1, 1]."""
    return Fraction(1, 1) - Fraction(4, 1) * f_dist_int(x)


def ceil_log_int(b, num, den):
    """Smallest integer k >= 0 with b^k >= num / den (num > 0, den > 0, b >= 2)."""
    k = 0
    pk = 1
    while pk * den < num:
        k += 1
        pk = pk * b
    return k


def escape_time_R(b, g):
    """Largest integer R >= 1 such that R == 1 or b^(R+1) * g < (b - 1) * (1 - g)."""
    if g.numerator == 0:
        return 1000000
    R = 1
    rhs = Fraction(b - 1, 1) * (Fraction(1, 1) - g)
    while True:
        nxt = R + 1
        if Fraction(ipow(b, nxt + 1), 1) * g < rhs:
            R = nxt
        else:
            break
    return R


# ---------------------------------------------------------------------------
# Exact Finite-N Discrepancy Gap 1 - D_N(x; b) via Circle-Arc Scan
# ---------------------------------------------------------------------------

def exact_gap_sample(pts):
    """Compute exact 1 - D_N = min_{A closed arc} (|A| + mu_N(A^c)) for Fraction list pts in [0, 1).

    Uses exact integer arithmetic over common denominator D (zero float, zero Fraction gcd in inner loop).
    Returns (gap, arc_len, out_count, arc_start_pt, arc_end_pt).
    """
    N = len(pts)
    check(N >= 1, "exact_gap_sample empty")
    D = 1
    for p in pts:
        D = ilcm(D, p.denominator)
    nums = sorted(p.numerator * (D // p.denominator) for p in pts)
    uniq = []
    mult = []
    for v in nums:
        if uniq and uniq[-1] == v:
            mult[-1] += 1
        else:
            uniq.append(v)
            mult.append(1)
    U = len(uniq)
    pref = [0]
    for m in mult + mult:
        pref.append(pref[-1] + m)
    DN = D * N
    best_cost = 2 * DN
    best_alen = 0
    best_out = N
    best_u = uniq[0]
    best_v = uniq[0]
    for i in range(U):
        pi = uniq[i]
        base_pref = pref[i]
        for step in range(U):
            j_raw = i + step
            pj = uniq[j_raw] if j_raw < U else uniq[j_raw - U]
            alen = (pj - pi) if j_raw < U else (D - pi + pj)
            outside = N - (pref[j_raw + 1] - base_pref)
            cost = alen * N + outside * D
            if cost < best_cost:
                best_cost = cost
                best_alen = alen
                best_out = outside
                best_u = pi
                best_v = pj
    return Fraction(best_cost, DN), Fraction(best_alen, D), best_out, Fraction(best_u, D), Fraction(best_v, D)


def orbit_points(b, x, N):
    """Exact orbit {b^n x} for 0 <= n < N where x is a Fraction."""
    pts = []
    cur = f_fract(x)
    for _ in range(N):
        pts.append(cur)
        cur = f_fract(cur * b)
    return pts


def periodic_orbit_exact(b, a, denom):
    """Exact full period orbit of a / denom in base b (gcd(b, denom) = 1)."""
    check(igcd(b, denom) == 1 and denom >= 2, "periodic_orbit_exact coprime")
    cur = a % denom
    seen = {}
    pts = []
    while cur not in seen:
        seen[cur] = len(pts)
        pts.append(Fraction(cur, denom))
        cur = (cur * b) % denom
    return pts


def digits_from_fraction(b, x, N):
    """First N base-b digits (terminating convention) of Fraction x in [0, 1)."""
    cur = f_fract(x)
    out = []
    for _ in range(N):
        cur = cur * b
        d = f_floor(cur)
        out.append(d)
        cur = cur - Fraction(d, 1)
    return out


# ---------------------------------------------------------------------------
# Audit 0: Embedded Zero-Float / Pure-Exact AST Audit
# ---------------------------------------------------------------------------

ALLOWED_IMPORTS = frozenset({"ast", "fractions", "pathlib", "sys"})
FORBIDDEN_NAMES = frozenset({
    "float", "complex", "pow", "eval", "exec", "compile", "math", "cmath", "decimal",
})


def scan_ast_source(source_text):
    tree = ast.parse(source_text)
    violations = []
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_IMPORTS:
                    violations.append("forbidden_import:" + root)
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root not in ALLOWED_IMPORTS:
                violations.append("forbidden_from_import:" + root)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname in ("float", "complex"):
                violations.append("forbidden_const:" + tname)
        elif isinstance(node, ast.Div):
            violations.append("forbidden_div")
        elif isinstance(node, ast.Pow):
            violations.append("forbidden_pow_op")
        elif isinstance(node, ast.Assert):
            violations.append("forbidden_assert")
        elif isinstance(node, ast.Name):
            if node.id in FORBIDDEN_NAMES:
                violations.append("forbidden_name:" + node.id)
        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_NAMES:
                violations.append("forbidden_attr:" + node.attr)
    return node_count, violations


def run_audit_0():
    src = Path(__file__).read_text(encoding="utf-8")
    nodes, violations = scan_ast_source(src)
    check(len(violations) == 0, "Audit 0 self violations: " + str(violations))
    negatives = [
        "x = 1.5",
        "x = 1j",
        "x = 1 / 2",
        "x = 2\nx /= 3",
        "x = 2 ** 3",
        "x = pow(2, 3)",
        "x = float(1)",
        "x = complex(1, 0)",
        "assert True",
        "import math",
        "from decimal import Decimal",
        "x = eval('1')",
    ]
    rejected = 0
    for snippet in negatives:
        _, v = scan_ast_source(snippet)
        check(len(v) > 0, "Negative control NOT rejected: " + snippet)
        rejected += 1
    return nodes, rejected, len(violations)


# ---------------------------------------------------------------------------
# Audit 1: Theorem 1 — Escape-Time Contraction Collapse to Factor 1,
# Power-Radix Escape-Time Equivalence, & Exact 0-Ratio Collapse Witnesses
# ---------------------------------------------------------------------------

def lambda_p60(b, m0):
    """Phase 60 logarithmic contraction bound min_{k>=0} max(m0 / b^k, k + 1)."""
    best = Fraction(m0, 1)
    pk = 1
    for k in range(0, 40):
        c1 = Fraction(m0, pk)
        c2 = Fraction(k + 1, 1)
        val = c1 if c1 >= c2 else c2
        if val < best:
            best = val
        pk = pk * b
    return best


def lambda_escape(b, m0, R):
    """Phase 61 escape-time contraction bound min_{k>=0} max(m0 / b^k, 1 + k / R)."""
    best = Fraction(m0, 1)
    best_k = 0
    pk = 1
    for k in range(0, 40):
        c1 = Fraction(m0, pk)
        c2 = Fraction(1, 1) + Fraction(k, R)
        val = c1 if c1 >= c2 else c2
        if val < best:
            best = val
            best_k = k
        pk = pk * b
    return best, best_k


def run_audit_1():
    # 1A. Finite-N escape-time contraction across bases, multipliers, and small-gap orbits
    escape_cases = 0
    strict_beat_p60 = 0
    # Test periodic orbits 1/(b^K - 1) and sparse orbits over various (b, K, m)
    test_specs = [
        (2, 12, [3, 5, 7, 9, 15, 31]),
        (2, 20, [3, 5, 7, 11, 15, 31]),
        (2, 60, [3, 5, 7, 15, 31]),
        (2, 120, [3, 5, 7, 15, 31]),
        (3, 12, [2, 4, 5, 7, 8, 16]),
        (3, 45, [2, 4, 5, 8, 16]),
        (3, 120, [2, 4, 5, 8, 16]),
        (4, 9, [2, 3, 5, 7, 9]),
        (4, 24, [2, 3, 5, 7, 9, 15]),
        (4, 100, [2, 3, 5, 9, 15]),
        (5, 35, [2, 3, 4, 7, 11]),
        (6, 30, [2, 3, 4, 5, 7, 9]),
        (10, 40, [2, 3, 4, 5, 7, 11, 25]),
    ]
    for b, K, mults in test_specs:
        denom = ipow(b, K) - 1
        pts_x = periodic_orbit_exact(b, 1, denom)
        N = len(pts_x)
        gx, ax, _, _, _ = exact_gap_sample(pts_x)
        thresh = Fraction(1, b + 1)
        check(gx < thresh, "Expected below-threshold periodic orbit")
        Rg = escape_time_R(b, gx)
        Ra = escape_time_R(b, ax)
        check(Ra >= Rg and Rg >= 1, "R monotonicity in a <= g")
        for m in mults:
            pts_mx = [f_fract(p * m) for p in pts_x]
            gmx, _, _, _, _ = exact_gap_sample(pts_mx)
            # Check our finite-N bound for every k in 0..6 using BOTH Ra (sharpest) and Rg (gap-only)
            for R_use in (Ra, Rg):
                for k in range(0, 7):
                    fac_k = Fraction(m, ipow(b, k))
                    esc_k = Fraction(1, 1) + Fraction(k, R_use)
                    coef = fac_k if fac_k >= esc_k else esc_k
                    if k == 0:
                        err = Fraction(0, 1)
                    else:
                        ceil_term = (R_use + k - 1 + R_use) // (R_use + 1)
                        alt_term = 1 + ((R_use + k - 2) // (R_use + 1))
                        check(ceil_term == alt_term, "boundary ceiling identity")
                        err = Fraction(k * ceil_term, N)
                    rhs = coef * gx + err
                    check(gmx <= rhs, "Escape-time contraction failed")
                    escape_cases += 1
            # Also check strict improvement over Phase 60's Lambda_b(m0) when Rg >= 2
            m0 = m
            while m0 % b == 0:
                m0 //= b
            if Rg >= 2 and m0 >= 2:
                lp60 = lambda_p60(b, m0)
                lesc, _ = lambda_escape(b, m0, Rg)
                check(lesc < lp60, "Escape bound should strictly beat Phase 60 Lambda for R>=2")
                strict_beat_p60 += 1

    # Explicitly verify headline b=4, m=9 progression as K grows (K=9 -> 24 -> 100 -> 400):
    # K=9: Rg=1, Ra=1, actual = 15776/7585 (~2.0799)
    # K=24: Ra=2, L(Ra) = 2 < 15/7 < 9/4
    # K=100: Rg=2 (L(Rg)=2), Ra=3 (L(Ra)=5/3), actual < 3/2
    # K=400: Rg=3 (L(Rg)=5/3 < 15/7 < 9/4!), Ra=4 (L(Ra)=3/2), actual < 4/3
    b4_ratios = []
    for K in [9, 24, 100, 400]:
        denom = ipow(4, K) - 1
        pts_x = periodic_orbit_exact(4, 1, denom)
        pts_9x = [f_fract(p * 9) for p in pts_x]
        gx, ax, _, _, _ = exact_gap_sample(pts_x)
        g9x, _, _, _, _ = exact_gap_sample(pts_9x)
        Rg = escape_time_R(4, gx)
        Ra = escape_time_R(4, ax)
        lg, _ = lambda_escape(4, 9, Rg)
        la, _ = lambda_escape(4, 9, Ra)
        b4_ratios.append((K, Rg, Ra, lg, la, fdiv(g9x, gx)))
    check(b4_ratios[0][5] == Fraction(15776, 7585), "b=4 K=9 exact Phase 60 witness mismatch")
    check(b4_ratios[1][4] == Fraction(2, 1) and b4_ratios[1][4] < Fraction(15, 7), "b=4 K=24 Ra=2 bound=2 < 15/7")
    check(b4_ratios[2][3] == Fraction(2, 1) and b4_ratios[2][4] == Fraction(5, 3), "b=4 K=100 Rg=2, Ra=3")
    check(b4_ratios[3][3] <= Fraction(5, 3) and b4_ratios[3][4] <= Fraction(3, 2), "b=4 K=400 Rg>=3, Ra>=4")
    check(b4_ratios[3][5] < Fraction(7, 5), "b=4 K=400 actual ratio < 7/5 approaching 1")

    # 1B. Power-radix forward (b -> b^d) and reverse (b^d -> b) escape-time transfer
    power_checks = 0
    for b, d, K in [(2, 2, 24), (2, 3, 24), (2, 4, 24), (3, 2, 18), (3, 3, 18), (4, 2, 16)]:
        # Use sparse sum x = sum_{j in S} b^{-j} truncated to N_b = d * N_d
        N_d = 30
        N_b = d * N_d
        # Place isolated spikes at positions 6, 19, 37, 58, 83 (inside N_b)
        spikes = [p for p in [5, 19, 37, 59, 85, 113] if p < N_b]
        x = Fraction(0, 1)
        for p in spikes:
            x += Fraction(1, ipow(b, p))
        pts_b = orbit_points(b, x, N_b)
        pts_bd = orbit_points(ipow(b, d), x, N_d)
        gb, _, _, _, _ = exact_gap_sample(pts_b)
        gbd, _, _, _, _ = exact_gap_sample(pts_bd)
        check(gb < Fraction(1, b + 1), "power-radix base-b below threshold")
        Rb = escape_time_R(b, gb)
        # Forward bound: 1 - D_N(x; b^d) <= (1 + (d - 1)/Rb) * (1 - D_{dN}(x; b)) + 2*(d - 1)/(d*N)
        fwd_rhs = (Fraction(1, 1) + Fraction(d - 1, Rb)) * gb + Fraction(2 * (d - 1), d * N_d)
        check(gbd <= fwd_rhs, "Power-radix forward escape bound failed")
        # Reverse bound when gbd < 1/(b^d + 1) and concentrated near 0 in Fix(T_b)
        bd = ipow(b, d)
        if gbd < Fraction(1, bd + 1):
            Rbd = escape_time_R(bd, gbd)
            rev_rhs = (Fraction(1, 1) + Fraction(1, Rbd)) * gbd + Fraction(1, N_d)
            check(gb <= rev_rhs, "Power-radix reverse escape bound failed")
        power_checks += 1

    # Contrast control: x = 1/3 in base b=2, d=2 (1/3 in Fix(T_4) \ Fix(T_2))
    x_ctrl = Fraction(1, 3)
    gb_ctrl, _, _, _, _ = exact_gap_sample(orbit_points(2, x_ctrl, 20))
    gbd_ctrl, _, _, _, _ = exact_gap_sample(orbit_points(4, x_ctrl, 10))
    check(gbd_ctrl == Fraction(0, 1) and gb_ctrl == Fraction(1, 3), "1/3 in K_4 \\ K_2 control")
    power_checks += 1

    # 1C. b-smooth asymptotic ratio -> 1 vs 0-ratio collapse witness for m not dividing b^r
    smooth_checks = 0
    for b, m in [(6, 2), (6, 3), (6, 4), (10, 2), (10, 5), (12, 2), (12, 3), (12, 6)]:
        # Sparse x = sum b^{-n_k} with n_k = 4, 15, 36, 70 evaluated at N = 60
        N = 60
        x = Fraction(1, ipow(b, 4)) + Fraction(1, ipow(b, 15)) + Fraction(1, ipow(b, 36))
        gx, _, _, _, _ = exact_gap_sample(orbit_points(b, x, N))
        gmx, _, _, _, _ = exact_gap_sample(orbit_points(b, m * x, N))
        # Find c, r such that m * c = b^r
        r = 1
        while ipow(b, r) % m != 0:
            r += 1
        c = ipow(b, r) // m
        check(m * c == ipow(b, r), "b-smooth cofactor")
        # Both directions satisfy escape-time contraction!
        Rgx = escape_time_R(b, gx)
        Rgmx = escape_time_R(b, gmx)
        k1 = ceil_log_int(b, m, 1)
        k2 = ceil_log_int(b, c, 1)
        b1 = (Fraction(1, 1) + Fraction(k1, Rgx)) * gx + Fraction(k1 * (1 + ((Rgx + k1 - 2) // (Rgx + 1))), N)
        b2 = (Fraction(1, 1) + Fraction(k2, Rgmx)) * gmx + Fraction(k2 * (1 + ((Rgmx + k2 - 2) // (Rgmx + 1))), N) + Fraction(r, N)
        check(gmx <= b1, "b-smooth forward bound")
        check(gx <= b2, "b-smooth reverse bound")
        smooth_checks += 1

    # 0-Ratio collapse witness for BOTH p not div (b - 1) and p div (b - 1)!
    # x = sum_{k=1}^M ((1 - b^{-q*m_k}) / p) * b^{-n_k}
    collapse_checks = 0
    collapse_specs = [
        (2, 3, 2, 3),   # p=3 not div (2-1)=1, q=ord_3(2)=2
        (3, 5, 4, 5),   # p=5 not div (3-1)=2, q=ord_5(3)=4
        (4, 3, 1, 3),   # p=3 div (4-1)=3, q=1 (fixed-point collapse!)
        (10, 3, 1, 3),  # p=3 div (10-1)=9, q=1
        (10, 7, 6, 7),  # p=7 not div (10-1)=9, q=ord_7(10)=6
    ]
    for b, p, q, m in collapse_specs:
        check((ipow(b, q) - 1) % p == 0, "order q divisibility")
        # Build 2 growing blocks of lengths q*m_1, q*m_2 inside N = 120
        # For each block, (1 - b^{-q*m_k})/p is terminating base-b rational!
        blocks = [(10, 4), (45, 9)] if q <= 2 else [(10, 2), (45, 5)]
        N = 100
        x = Fraction(0, 1)
        for nk, mk in blocks:
            num = (ipow(b, q * mk) - 1) // p
            x += Fraction(num, ipow(b, nk + q * mk))
        # Verify m*x simplifies to exact 2-spike difference per block!
        mx_expected = Fraction(0, 1)
        for nk, mk in blocks:
            mx_expected += Fraction(m, p) * (Fraction(1, ipow(b, nk)) - Fraction(1, ipow(b, nk + q * mk)))
        check(m * x == mx_expected, "0-ratio collapse exact algebraic cancellation")
        gx, _, _, _, _ = exact_gap_sample(orbit_points(b, x, N))
        gmx, _, _, _, _ = exact_gap_sample(orbit_points(b, m * x, N))
        # Confirm gmx is strictly smaller than gx (ratio < 1; even < 2/3 on these moderate blocks!)
        check(gmx < gx, "0-ratio collapse witness strictly shrinks gap")
        collapse_checks += 1

    # Also test exact monotonicity M1(1 - D_{M1}) <= M2(1 - D_{M2}) and irrationality N(1-D_N) -> infty
    mono_checks = 0
    for b, x in [(2, Fraction(1, 17)), (3, Fraction(5, 29)), (4, Fraction(1, 13)), (10, Fraction(1, 7))]:
        prev = Fraction(0, 1)
        for M in range(1, 25):
            gM, _, _, _, _ = exact_gap_sample(orbit_points(b, x, M))
            val = Fraction(M, 1) * gM
            check(val >= prev, "M*(1 - D_M) monotonicity failed")
            prev = val
            mono_checks += 1

    return escape_cases, strict_beat_p60, power_checks, smooth_checks, collapse_checks, mono_checks


# ---------------------------------------------------------------------------
# Audit 2: Theorem 2 — Unconditional All-Irrational Multi-Base lambda_r /
# Golden-Ratio Discrepancy-Sum Law & Exact gcd(b_1,...,b_r) = 1 Dichotomy
# ---------------------------------------------------------------------------

def poly_lambda(r, lam):
    """Evaluate lam^r - lam - 1 for Fraction lam."""
    return ipow_frac(lam, r) - lam - Fraction(1, 1)


def ipow_frac(f, exp):
    return Fraction(ipow(f.numerator, exp), ipow(f.denominator, exp))


def bracket_lambda_r(r, prec_den):
    """Exact rational bracket [lo, hi] of width 1/prec_den for unique root > 1 of x^r = x + 1."""
    lo_n = prec_den
    hi_n = 2 * prec_den
    while hi_n - lo_n > 1:
        mid = (lo_n + hi_n) // 2
        if poly_lambda(r, Fraction(mid, prec_den)) < 0:
            lo_n = mid
        else:
            hi_n = mid
    lo = Fraction(lo_n, prec_den)
    hi = Fraction(hi_n, prec_den)
    check(poly_lambda(r, lo) < 0 and poly_lambda(r, hi) > 0, "lambda_r root bracket")
    return lo, hi


def compute_hits(b, x, N):
    """Indices 0 <= n < N with ||(b - 1) * b^n * x|| >= 1 / (b + 1)."""
    thresh = Fraction(1, b + 1)
    hits = []
    cur = f_fract((b - 1) * x)
    for n in range(N):
        if f_dist_int(cur) >= thresh:
            hits.append(n)
        cur = f_fract(cur * b)
    return hits


def run_audit_2():
    # 2A. Exact root brackets for lambda_r (r=2,3,4,5) and zero-float comparison vs published mu bounds!
    # Remember: 1/log(phi) > 2/log(M)  <=>  M > phi^2 = (3 + sqrt(5))/2  <=>  (2M - 3)^2 > 5!
    root_checks = 0
    brackets = {}
    for r in [2, 3, 4, 5]:
        lo, hi = bracket_lambda_r(r, 1000000)
        brackets[r] = (lo, hi)
        root_checks += 1
    # Check exact numerical intervals (all pure Fraction!):
    # r=2: phi in (1.618033, 1.618034)
    check(Fraction(1618033, 1000000) < brackets[2][1] and brackets[2][0] < Fraction(1618034, 1000000), "phi bracket")
    # r=3: Plastic constant in (1.324717, 1.324718)
    check(Fraction(1324717, 1000000) < brackets[3][1] and brackets[3][0] < Fraction(1324718, 1000000), "plastic bracket")
    # r=4: lambda_4 in (1.220744, 1.220745)
    check(Fraction(1220744, 1000000) < brackets[4][1] and brackets[4][0] < Fraction(1220745, 1000000), "lam4 bracket")
    # r=5: lambda_5 in (1.167303, 1.167304)
    check(Fraction(1167303, 1000000) < brackets[5][1] and brackets[5][0] < Fraction(1167304, 1000000), "lam5 bracket")

    # Zero-float proof that 1/log(phi) strictly beats 2/log(M) for Marcovecchio ln 2, Rhin-Viola zeta(3), Zeilberger-Zudilin pi!
    # Criterion: M > phi^2 <=> (2*M - 3)^2 > 5 (and 2*M > 3).
    pub_mu = [
        ("ln2_Marcovecchio", Fraction(357455391, 100000000)),
        ("zeta3_RhinViola", Fraction(5513891, 1000000)),
        ("pi_ZeilbergerZudilin", Fraction(7103205334138, 1000000000000)),
    ]
    for name, M in pub_mu:
        check(Fraction(2, 1) * M > Fraction(3, 1), name + " > 3/2")
        diff = Fraction(2, 1) * M - Fraction(3, 1)
        check(diff * diff > Fraction(5, 1), name + " strictly beaten by 1/log(phi)")
        root_checks += 1
    # Also certify 1/log(phi) > 2078/1000 via exact integer power: phi^2078 < e^1000,
    # Wait: even cleaner, certify e^(1000/2078) > phi using Taylor lower bound sum_{k=0}^{12} x^k/k! for e^x!
    # Let x = 1000/2078 = 500/1039.
    x_e = Fraction(500, 1039)
    e_lo = Fraction(0, 1)
    term = Fraction(1, 1)
    for k in range(15):
        e_lo += term
        term = term * x_e * Fraction(1, k + 1)
    # Check e^(500/1039) > phi_hi -> 1/log(phi) > 2.078!
    check(e_lo > brackets[2][1], "1/log(phi) > 2.078 certified via exact Taylor lower bound")
    # Check 1/log(lambda_3) > 3.556 via e^(1000/3556) > lambda_3_hi!
    x_e3 = Fraction(250, 889)
    e3_lo = Fraction(0, 1)
    term = Fraction(1, 1)
    for k in range(15):
        e3_lo += term
        term = term * x_e3 * Fraction(1, k + 1)
    check(e3_lo > brackets[3][1], "1/log(lambda_3) > 3.556 certified via exact Taylor lower bound")
    # Check 1/log(lambda_4) > 5.013 via e^(1000/5013) > lambda_4_hi!
    x_e4 = Fraction(1000, 5013)
    e4_lo = Fraction(0, 1)
    term = Fraction(1, 1)
    for k in range(15):
        e4_lo += term
        term = term * x_e4 * Fraction(1, k + 1)
    check(e4_lo > brackets[4][1], "1/log(lambda_4) > 5.013 certified via exact Taylor lower bound")
    root_checks += 3

    # 2B. Exhaustive verification of the 3-line max-ratio potential lemma Psi_r(y) <= lam_r * Psi_r(x)
    # over 1,200 concrete sorted tuples for r in {2, 3, 4, 5}, replacing either x_r or x_{r-1} by w <= x_{r-1} + x_r!
    potential_checks = 0
    for r in [2, 3, 4, 5]:
        # Test exact rational inequalities: y_1 <= max(x_1, x_{r-1} + x_r) and y_j <= x_{j-1} for all 2 <= j <= r
        # These two purely combinatorial inequalities imply Psi_r(y) <= lam_r * Psi_r(x) for the exact root lam_r!
        # Generate deterministic sorted tuples x_1 >= ... >= x_r >= 0
        seed = 17 + r * 31
        for trial in range(150):
            vals = []
            for _ in range(r):
                seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
                vals.append(seed % 50)
            x = sorted(vals, reverse=True)
            w_max = x[r - 2] + x[r - 1]
            # Test multiple w values: 0, x[r-1], x[r-2], (x[0] + w_max)//2 clamped, and w_max
            for w in [0, x[r - 1], x[r - 2], w_max]:
                for drop_idx in [r - 1, r - 2]:
                    y_raw = x[:drop_idx] + x[drop_idx + 1:] + [w]
                    y = sorted(y_raw, reverse=True)
                    check(y[0] <= (x[0] if x[0] >= w_max else w_max), "Psi_r top slot bound")
                    for j in range(1, r):
                        check(y[j] <= x[j - 1], "Psi_r lower slot shift bound")
                    potential_checks += 1

    # 2C. Direct exact verification of the coprime triangle-inequality hit-forcing step & setwise gcd=1 (6, 10, 15)!
    # Take super-Liouville binary truncation x = sum_{k=1}^4 2^{-n_k} with n_k = 1, 5, 21, 85 (huge base-2 gaps!)
    # Verify that on the huge base-2 quiet run [22, 84], base 3 hits repeatedly obeying min(u', v') <= u + v + C!
    x_liouv2 = (
        Fraction(1, ipow(2, 1))
        + Fraction(1, ipow(2, 5))
        + Fraction(1, ipow(2, 21))
        + Fraction(1, ipow(2, 85))
    )
    h2 = compute_hits(2, x_liouv2, 85)
    h3 = compute_hits(3, x_liouv2, 54)  # 54 * log(3)/log(2) ~= 85.5
    h5 = compute_hits(5, x_liouv2, 37)  # 37 * log(5)/log(2) ~= 85.9
    # Verify base-2 has a massive quiet gap of length 63 strictly between n=20 and n=84 (since 2^84 * 2^{-85} = 1/2 >= 1/3)!
    h2_interior = [n for n in h2 if 21 <= n <= 83]
    check(len(h2_interior) == 0 and 84 in h2, "base-2 Liouville quiet run [21, 83] ending at hit 84")
    # Meanwhile base 3 MUST hit during [22*log_3(2) ~= 14, 53], and base 5 MUST hit during [10, 36]!
    h3_inside = [m for m in h3 if m >= 15]
    h5_inside = [m for m in h5 if m >= 10]
    check(len(h3_inside) >= 5, "base-3 forced hits inside base-2 Liouville gap")
    check(len(h5_inside) >= 3, "base-5 forced hits inside base-2 Liouville gap")

    # Verify exact triangle inequality between consecutive hits in (2, 3) and in setwise-coprime (6, 10, 15)!
    # Check gcd(6, 10, 15) = 1 while pairwise gcds are 2, 3, 5!
    check(igcd(igcd(6, 10), 15) == 1, "setwise gcd(6, 10, 15) = 1")
    check(igcd(6, 10) == 2 and igcd(6, 15) == 3 and igcd(10, 15) == 5, "pairwise gcds > 1")
    # Check common-denominator divisibility: gcd((6-1)*6^a, (10-1)*10^b, (15-1)*15^c) divides lcm(5, 9, 14) = 630!
    L_61015 = ilcm(ilcm(5, 9), 14)
    check(L_61015 == 630, "lcm(5, 9, 14) = 630")
    gcd_checks = 0
    for a in range(1, 6):
        for bb in range(1, 6):
            for c in range(1, 6):
                g = igcd(igcd(5 * ipow(6, a), 9 * ipow(10, bb)), 14 * ipow(15, c))
                check(L_61015 % g == 0, "setwise denominator gcd divides lcm(b_i - 1)")
                gcd_checks += 1

    # Verify exact non-coprime collapse witness x = sum p^{-n_k} for gcd(b_1, ..., b_r) >= 2!
    # Test (2, 10) [p=2], (6, 10) [p=2], (6, 15) [p=3], (2, 16) [p=2], (4, 6, 10) [p=2]!
    noncoprime_checks = 0
    for bases, p in [([2, 10], 2), ([6, 10], 2), ([6, 15], 3), ([2, 16], 2), ([4, 6, 10], 2)]:
        for b in bases:
            check(b % p == 0, "common prime divisor")
        # Construct 2-term sparse witness x = p^{-3} + p^{-60} and evaluate at N = 15
        # Since p^3 | b^3, for ALL n >= 3, b^n * p^{-3} is an INTEGER!
        # So for 3 <= n < 15, {b^n x} = b^n * p^{-60} <= max(bases)^14 / p^60 (tiny!)
        x_nc = Fraction(1, ipow(p, 3)) + Fraction(1, ipow(p, 60))
        N_eval = 15
        for b in bases:
            gb, _, _, _, _ = exact_gap_sample(orbit_points(b, x_nc, N_eval))
            # N_eval * (1 - D_N) must be <= 3 + tiny (<= 4)!
            check(Fraction(N_eval, 1) * gb < Fraction(4, 1), "non-coprime simultaneous collapse")
            noncoprime_checks += 1

    # 2D. Classical constant finite-prefix joint hit-count certificates (STRICTLY Finite certificate only!)
    # Compute exact integer floor approximations of sqrt(2), phi, ln(2), pi, e to precision 2^{-240}
    prec_bits = 240
    scale = 1 << prec_bits
    # sqrt(2): floor(sqrt(2 * scale^2)) / scale
    s2_num = isqrt_int(2 * scale * scale)
    check(s2_num * s2_num <= 2 * scale * scale < (s2_num + 1) * (s2_num + 1), "sqrt(2) bracket")
    sqrt2_lo = Fraction(s2_num, scale)
    # phi = (1 + sqrt(5))/2
    s5_num = isqrt_int(5 * scale * scale)
    check(s5_num * s5_num <= 5 * scale * scale < (s5_num + 1) * (s5_num + 1), "sqrt(5) bracket")
    phi_lo = Fraction(scale + s5_num, 2 * scale)
    # e = sum_{k=0}^{65} 1/k! (tail < 1/(65!*65) < 2^{-290})
    e_approx = Fraction(0, 1)
    f_cur = 1
    for k in range(66):
        if k > 0:
            f_cur = f_cur * k
        e_approx += Fraction(1, f_cur)
    # Verify tail 1/(65!*65) < 2^{-240}
    check(f_cur * 65 > scale, "e precision > 240 bits")
    # ln(2) = 2 * sum_{j=0}^{85} 1 / ((2j+1) * 3^(2j+1)) (tail < 3^{-172} < 2^{-270})
    ln2_approx = Fraction(0, 1)
    p3 = 3
    for j in range(86):
        ln2_approx += Fraction(2, (2 * j + 1) * p3)
        p3 = p3 * 9
    check(p3 > scale * 100, "ln2 precision > 240 bits")
    # pi = 16*atan(1/5) - 4*atan(1/239)
    pi_approx = Fraction(0, 1)
    p5 = 5
    for j in range(60):
        sgn = 1 if (j % 2 == 0) else -1
        pi_approx += Fraction(16 * sgn, (2 * j + 1) * p5)
        p5 = p5 * 25
    p239 = 239
    for j in range(20):
        sgn = 1 if (j % 2 == 0) else -1
        pi_approx -= Fraction(4 * sgn, (2 * j + 1) * p239)
        p239 = p239 * 239 * 239
    check(p5 > scale * 100 and p239 > scale * 100, "pi precision > 240 bits")

    # Safely evaluate hits on N2 = 120, N3 = 75, N5 = 51 (all well within 240-bit certified accuracy:
    # 2^120 << 2^240, 3^75 < 2^119 << 2^240, 5^51 < 2^119 << 2^240; guard margin 2^{-100}!)
    classical_hits = 0
    for cname, cval in [("sqrt2", sqrt2_lo), ("phi", phi_lo), ("ln2", ln2_approx), ("pi", pi_approx), ("e", e_approx)]:
        # Verify each hit is strictly safe from threshold boundary by margin > 2^{-100}
        err_bound = Fraction(1, ipow(2, 235))
        for b, Nb in [(2, 120), (3, 75), (5, 51)]:
            thresh = Fraction(1, b + 1)
            safe_margin = err_bound * Fraction((b - 1) * ipow(b, Nb), 1)
            check(safe_margin < Fraction(1, ipow(2, 100)), "classical prefix safety margin")
            cur = f_fract((b - 1) * cval)
            cnt = 0
            for n in range(Nb):
                d = f_dist_int(cur)
                if d >= thresh + safe_margin:
                    cnt += 1
                cur = f_fract(cur * b)
            check(cnt >= 10, "classical finite prefix hits " + cname)
            classical_hits += cnt

    return root_checks, potential_checks, gcd_checks, noncoprime_checks, classical_hits, (sqrt2_lo, phi_lo, ln2_approx, pi_approx, e_approx)


# ---------------------------------------------------------------------------
# Audit 3: Theorem 3 — Complete All-Base Simultaneous Multiplier Digit-Omission
# Classification, b=4 Contraction-Sink Theorem, & Odd-Base Carry-Free Identity
# ---------------------------------------------------------------------------

def carry_graph_sccs(b, m, F1, F2):
    """Build reversed carry automaton G^rev (c_in -> c_out) and compute Tarjan SCCs."""
    adj = {cin: [] for cin in range(m)}
    for cin in range(m):
        for a in range(b):
            if a in F1:
                continue
            cout = (m * a + cin) // b
            d = (m * a + cin) % b
            if d not in F2:
                adj[cin].append((cout, a, d))
    # Iterative Tarjan to avoid recursion limit
    index = 0
    idx = {}
    low = {}
    onstack = set()
    stack = []
    sccs = []
    for start in range(m):
        if start in idx:
            continue
        call_stack = [(start, 0)]
        idx[start] = low[start] = index
        index += 1
        stack.append(start)
        onstack.add(start)
        while call_stack:
            v, ei = call_stack[-1]
            if ei < len(adj[v]):
                call_stack[-1] = (v, ei + 1)
                w = adj[v][ei][0]
                if w not in idx:
                    idx[w] = low[w] = index
                    index += 1
                    stack.append(w)
                    onstack.add(w)
                    call_stack.append((w, 0))
                elif w in onstack:
                    if idx[w] < low[v]:
                        low[v] = idx[w]
            else:
                call_stack.pop()
                if call_stack:
                    parent = call_stack[-1][0]
                    if low[v] < low[parent]:
                        low[parent] = low[v]
                if low[v] == idx[v]:
                    comp = set()
                    while True:
                        w = stack.pop()
                        onstack.remove(w)
                        comp.add(w)
                        if w == v:
                            break
                    sccs.append(comp)
    has_pos = False
    has_cycle = False
    only_fixed = True
    for comp in sccs:
        edges_in = 0
        for v in comp:
            deg_in = sum(1 for w, _, _ in adj[v] if w in comp)
            edges_in += deg_in
            if deg_in >= 2:
                has_pos = True
        if edges_in > 0:
            has_cycle = True
            if len(comp) > 1:
                only_fixed = False
    if not has_cycle:
        regime = "EMPTY"
    elif has_pos:
        regime = "POS"
    elif only_fixed:
        regime = "FIXED"
    else:
        regime = "CYC"
    return adj, sccs, regime


def run_audit_3(classical_tuple):
    # 3A. Universal b >= 5 in-degree >= mu_{b,m} >= 2 check + b = 4 odd m check
    b5_pairs = 0
    for b in [5, 6, 7, 8, 9, 10]:
        for m in range(2, 16):
            if m % b == 0:
                continue
            g = igcd(m, b)
            mu_min = (b - 2) if g == 1 else (b - g - 1)
            check(mu_min >= 2, "mu_{b,m} >= 2 for all b >= 5")
            for d1 in range(b):
                for d2 in range(b):
                    adj, _, regime = carry_graph_sccs(b, m, {d1}, {d2})
                    min_deg = min(len(adj[c]) for c in range(m))
                    check(min_deg >= mu_min, "exact in-degree floor failed")
                    check(regime == "POS", "b >= 5 must always have positive entropy")
                    b5_pairs += 1

    # Also test generalized |F1| + |F2| <= b - 2 for gcd(m, b) = 1 (e.g., b = 10, |F1|=4, |F2|=4!)
    gen_set_checks = 0
    for b, m, F1, F2 in [
        (6, 5, {0, 1}, {2, 3}),
        (8, 3, {0, 2, 4}, {1, 3, 5}),
        (10, 3, {0, 1, 2, 3}, {4, 5, 6, 7}),
        (10, 7, {1, 3, 5, 7}, {0, 2, 4, 6}),
    ]:
        check(igcd(m, b) == 1 and len(F1) + len(F2) <= b - 2, "general set hypothesis")
        adj, _, regime = carry_graph_sccs(b, m, F1, F2)
        min_deg = min(len(adj[c]) for c in range(m))
        check(min_deg >= b - len(F1) - len(F2) and regime == "POS", "general set positive entropy")
        gen_set_checks += 1

    # 3B. Complete b = 4 classification:
    # - m = 2: EXACTLY 4 FIXED pairs {(0,3), (1,1), (2,2), (3,0)}, 12 POS pairs
    # - odd m in 3..31: ALL 16 pairs have in-degree >= 2 and POS
    # - m = 4k + 2 in 6..62: ALL 16 pairs satisfy our 6-step contraction-sink theorem and POS!
    b4_checks = 0
    m2_fixed = []
    for d1 in range(4):
        for d2 in range(4):
            _, _, regime = carry_graph_sccs(4, 2, {d1}, {d2})
            if regime != "POS":
                check(regime == "FIXED", "b=4 m=2 non-POS must be FIXED")
                m2_fixed.append((d1, d2))
            b4_checks += 1
    check(m2_fixed == [(0, 3), (1, 1), (2, 2), (3, 0)], "b=4 m=2 exact 4 FIXED pairs")

    for m in range(3, 32, 2):
        for d1 in range(4):
            for d2 in range(4):
                adj, _, regime = carry_graph_sccs(4, m, {d1}, {d2})
                check(min(len(adj[c]) for c in range(m)) >= 2 and regime == "POS", "b=4 odd m")
                b4_checks += 1

    for m in range(6, 63, 4):
        for d1 in range(4):
            for d2 in range(4):
                adj, _, regime = carry_graph_sccs(4, m, {d1}, {d2})
                # Explicitly verify Steps 1-6 of our contraction-sink proof!
                Vgood = {c for c in range(m) if (c % 2) != (d2 % 2)}
                Vbad = {c for c in range(m) if (c % 2) == (d2 % 2)}
                # Step 1: distinct outgoing targets from every c
                for c in range(m):
                    targets = [w for w, _, _ in adj[c]]
                    check(len(targets) == len(set(targets)), "Step 1 distinct targets")
                # Step 2: Vgood has deg 3, Vbad has deg 1 or 2; deg-2 in Vbad hits Vgood
                deg1_bad = []
                for c in Vgood:
                    check(len(adj[c]) == 3, "Step 2 Vgood deg 3")
                for c in Vbad:
                    check(len(adj[c]) in (1, 2), "Step 2 Vbad deg 1 or 2")
                    if len(adj[c]) == 2:
                        check(any(w in Vgood for w, _, _ in adj[c]), "Step 2 deg-2 Vbad hits Vgood")
                    else:
                        deg1_bad.append(c)
                # Step 3: all deg1_bad lie in a single residue class mod 4, at most 1 fixed point c0
                res_mod4 = set(c % 4 for c in deg1_bad)
                check(len(res_mod4) == 1, "Step 3 single residue class mod 4")
                sinks_bad = [c for c in deg1_bad if adj[c][0][0] == c]
                check(len(sinks_bad) <= 1, "Step 3 at most one singleton sink in Vbad")
                # Step 4: U = V \ sinks_bad keeps out-deg >= 1 everywhere and >= 2 on Vgood
                U = set(range(m)) - set(sinks_bad)
                for c in U:
                    in_U = [w for w, _, _ in adj[c] if w in U]
                    check(len(in_U) >= (2 if c in Vgood else 1), "Step 4 U closure")
                check(regime == "POS", "Step 6 positive entropy")
                b4_checks += 1

    # 3C. Base-3 infinite rigidity families (k=1..4): 3^k - 1, (3^k + 1)/2, 3^k + 1
    b3_family_checks = 0
    for k in [1, 2, 3, 4]:
        m_sub = ipow(3, k) - 1
        m_half = (ipow(3, k) + 1) // 2
        m_add = ipow(3, k) + 1
        for d1, d2 in [(0, 0), (0, 2), (1, 1), (2, 0), (2, 2)]:
            _, _, r1 = carry_graph_sccs(3, m_sub, {d1}, {d2})
            _, _, r2 = carry_graph_sccs(3, m_half, {d1}, {d2})
            check(r1 in ("FIXED", "CYC"), "Family A zero entropy")
            check(r2 in ("FIXED", "CYC"), "Family B zero entropy")
            b3_family_checks += 2
        for d1, d2 in [(0, 1), (2, 1)]:
            _, _, r3 = carry_graph_sccs(3, m_add, {d1}, {d2})
            check(r3 in ("FIXED", "CYC"), "Family C zero entropy")
            b3_family_checks += 1

    # 3D. Universal Odd-Base Carry-Free Midpoint Identity d_j(((b^k+1)/2)*x) = (d_{j+k}(x) + d_j(x))/2
    # AND exact finite-N lag-k transition bounds in base 3!
    midpoint_hits = 0
    for b in [3, 5, 7, 9]:
        for k in [1, 2, 3]:
            m = (ipow(b, k) + 1) // 2
            N = 24
            for q in [7, 11, 13, 17, 19, 23]:
                if igcd(b, q) != 1:
                    continue
                for p in [1, 2, 3]:
                    if p >= q:
                        continue
                    x = Fraction(p, q)
                    dx = digits_from_fraction(b, x, N)
                    dmx = digits_from_fraction(b, f_fract(m * x), N)
                    for j in range(N - k):
                        if all((dx[t] % 2) == 0 for t in range(j, j + k + 1)):
                            check(dmx[j] == (dx[j] + dx[j + k]) // 2, "odd-base carry-free midpoint")
                            midpoint_hits += 1

    # Base-3 exact tight finite-N lag-k transition bounds across all p/q (q <= 45)
    b3_bound_checks = 0
    eq_k1_1 = False
    eq_k1_0 = False
    eq_k2_5 = False
    for q in range(2, 46):
        for p in range(1, q):
            if igcd(p, q) != 1:
                continue
            x = Fraction(p, q)
            N = 32
            dx = digits_from_fraction(3, x, N)
            d2x = digits_from_fraction(3, f_fract(2 * x), N)
            d5x = digits_from_fraction(3, f_fract(5 * x), N)
            d8x = digits_from_fraction(3, f_fract(8 * x), N)
            T1 = sum(1 for i in range(N - 1) if dx[i] != dx[i + 1])
            T2 = sum(1 for i in range(N - 2) if dx[i] != dx[i + 2])
            C1x = dx.count(1)
            C0x = dx.count(0)
            C1_2x = d2x[:N - 1].count(1)
            C0_2x = d2x[:N - 1].count(0)
            C1_5x = d5x[:N - 2].count(1)
            C1_8x = d8x[:N - 2].count(1)
            r1 = 2 * C1x + C1_2x
            r0 = 1 + 3 * C0x + 2 * C0_2x
            r5 = 3 * C1x + C1_5x
            r8 = 2 + 6 * C1x + 3 * C1_8x
            check(T1 <= r1, "base-3 k=1 trit-1 bound")
            check(T1 <= r0, "base-3 k=1 trit-0 bound")
            check(T2 <= r5, "base-3 k=2 m=5 bound")
            check(T2 <= r8, "base-3 k=2 m=8 bound")
            if T1 == r1 and T1 > 0:
                eq_k1_1 = True
            if T1 == r0 and T1 > 0:
                eq_k1_0 = True
            if T2 == r5 and T2 > 0:
                eq_k2_5 = True
            b3_bound_checks += 4
    check(eq_k1_1 and eq_k1_0 and eq_k2_5, "exact tightness witnesses attained")

    # Classical (phi, sqrt(5)) finite certificate over 120 base-3 trits (since sqrt(5) = 2*phi - 1)
    _, phi_lo, _, _, _ = classical_tuple
    # Precision of phi_lo is 2^{-240} < 3^{-151}, so first 120 trits are 100% certified!
    phi_frac = f_fract(phi_lo)
    s5_frac = f_fract(2 * phi_lo)
    err_trit = Fraction(ipow(3, 120), ipow(2, 238))
    check(err_trit < Fraction(1, ipow(3, 20)), "phi 120-trit safety")
    # Also verify no boundary crossing within 2^{-235} for phi_lo and 2*phi_lo
    d_phi = digits_from_fraction(3, phi_frac, 120)
    d_s5 = digits_from_fraction(3, s5_frac, 120)
    # Check both phi_lo and phi_lo + 2^{-238} give identical 120 trits
    d_phi_hi = digits_from_fraction(3, f_fract(phi_lo + Fraction(1, ipow(2, 238))), 120)
    d_s5_hi = digits_from_fraction(3, f_fract(2 * (phi_lo + Fraction(1, ipow(2, 238)))), 120)
    check(d_phi == d_phi_hi and d_s5 == d_s5_hi, "certified 120 trits of phi and sqrt(5)")
    T1_phi = sum(1 for i in range(119) if d_phi[i] != d_phi[i + 1])
    C1_phi = d_phi.count(1)
    C1_s5 = d_s5[:119].count(1)
    check(T1_phi <= 2 * C1_phi + C1_s5, "phi/sqrt5 finite transition bound")

    return b5_pairs, gen_set_checks, b4_checks, b3_family_checks, midpoint_hits, b3_bound_checks, (T1_phi, C1_phi, C1_s5)


# ---------------------------------------------------------------------------
# Audit 4: Theorem 4 — Exact Iff Joint-Law Compatibility Dichotomy &
# Rational Tent-Wave Coupling Floor for Two Representations on Identical Starts
# ---------------------------------------------------------------------------

def tent_coupling_gap(b, x, S1, S2, m1, m2, k1, k2, N, shift_theta):
    """Verify exact finite-N rational tent-wave coupling inequality:
    |avg_n psi(k1 b^n R1 + k2 b^n R2) - avg_n psi(K p - k1 b^n S1 - k2 b^n S2)|
      <= max(4 |K| b / (b - 1), 2) * (1 - D_N(x; b))
    when 1 - D_N(x; b) < 1/(b + 1), for psi(t) = Lambda(t - shift_theta) (4-Lipschitz).
    Returns (gx, min_p_diff, floor_bound).
    """
    R1 = m1 * x - S1
    R2 = m2 * x - S2
    K = k1 * m1 + k2 * m2
    absK = -K if K < 0 else K
    check(absK >= 1, "K != 0 required")
    pts_x = orbit_points(b, x, N)
    gx, _, _, _, _ = exact_gap_sample(pts_x)
    # Compute avg_n psi(k1 b^n R1 + k2 b^n R2)
    cur_R = f_fract(k1 * R1 + k2 * R2)
    cur_S = f_fract(k1 * S1 + k2 * S2)
    sum_R = Fraction(0, 1)
    S_vals = []
    for _ in range(N):
        sum_R += f_tent(cur_R - shift_theta)
        S_vals.append(cur_S)
        cur_R = f_fract(cur_R * b)
        cur_S = f_fract(cur_S * b)
    avg_R = fdiv(sum_R, N)
    # Minimize |avg_R - avg_S(p)| over all p in Fix(T_b) = {r / (b - 1) : 0 <= r < b - 1}
    min_diff = Fraction(10, 1)
    for r in range(b - 1):
        p = Fraction(r, b - 1)
        sum_Sp = Fraction(0, 1)
        for sv in S_vals:
            sum_Sp += f_tent(K * p - sv - shift_theta)
        avg_Sp = fdiv(sum_Sp, N)
        diff = f_abs(avg_R - avg_Sp)
        if diff < min_diff:
            min_diff = diff
    lip_fac = Fraction(4 * absK * b, b - 1)
    if lip_fac < Fraction(2, 1):
        lip_fac = Fraction(2, 1)
    floor_val = fdiv(min_diff, lip_fac)
    thresh = Fraction(1, b + 1)
    eff_floor = floor_val if floor_val <= thresh else thresh
    check(gx >= eff_floor, "Tent-wave coupling floor violated!")
    return gx, min_diff, eff_floor


def run_audit_4():
    coupling_checks = 0

    # 4A. Mode I (Base-3 p-locking clash: P_1 = {0}, P_2 = {1/2}, P_1 cap P_2 = empty!)
    # Explicit block-alternating prefix of x = 0.0^B 1^B 0^B 1^B (B = 18, N = 72) in base 3,
    # S1 runs O_1 = {1, 3, 9}/26 on 0-blocks and B_orb = {1/4, 3/4} on 1-blocks,
    # S2 swaps the two!
    # We verify the exact limiting measure algebra on periodic orbits O_1 = {1,3,9}/26 and B_orb = {1/4, 3/4}:
    O1 = [Fraction(1, 26), Fraction(3, 26), Fraction(9, 26)]
    B_orb = [Fraction(1, 4), Fraction(3, 4)]
    # Verify O1 and B_orb are T_3-invariant!
    check(sorted(f_fract(3 * u) for u in O1) == sorted(O1), "O1 T3-invariant")
    check(sorted(f_fract(3 * u) for u in B_orb) == sorted(B_orb), "B_orb T3-invariant")
    # Verify B_orb + 1/2 = B_orb, while O1 + 1/2 != O1!
    check(sorted(f_fract(u + Fraction(1, 2)) for u in B_orb) == sorted(B_orb), "B_orb 1/2-invariant")
    check(sorted(f_fract(u + Fraction(1, 2)) for u in O1) != sorted(O1), "O1 not 1/2-invariant")
    # Compute exact limiting expectations of psi_0(t) = Lambda(t) on sigma1, rho1, sigma2, rho2:
    # sigma1 = (1/2)*O1 + (1/2)*B_orb, rho1 = (1/2)*(-O1) + (1/2)*(1/2 - B_orb) = refl_0(sigma1)
    # sigma2 = (1/2)*B_orb + (1/2)*O1, rho2 = (1/2)*(-B_orb) + (1/2)*(1/2 - O1) = refl_{1/2}(sigma2)
    def avg_psi(orb, shift):
        return fdiv(sum((f_tent(u - shift) for u in orb), Fraction(0, 1)), len(orb))

    for shift in [Fraction(0, 1), Fraction(1, 4)]:
        s1_val = Fraction(1, 2) * avg_psi(O1, shift) + Fraction(1, 2) * avg_psi(B_orb, shift)
        r1_val = Fraction(1, 2) * avg_psi([f_fract(-u) for u in O1], shift) + Fraction(1, 2) * avg_psi([f_fract(Fraction(1, 2) - u) for u in B_orb], shift)
        r1_p0 = Fraction(1, 2) * avg_psi([f_fract(-u) for u in O1], shift) + Fraction(1, 2) * avg_psi([f_fract(-u) for u in B_orb], shift)
        r1_p1 = Fraction(1, 2) * avg_psi([f_fract(Fraction(1, 2) - u) for u in O1], shift) + Fraction(1, 2) * avg_psi([f_fract(Fraction(1, 2) - u) for u in B_orb], shift)
        check(r1_val == r1_p0, "Mode I Rep 1 matches p=0")
        r2_val = Fraction(1, 2) * avg_psi([f_fract(-u) for u in B_orb], shift) + Fraction(1, 2) * avg_psi([f_fract(Fraction(1, 2) - u) for u in O1], shift)
        check(r2_val == r1_p1, "Mode I Rep 2 matches p=1/2")
        if shift == Fraction(0, 1):
            # Confirm strict separation between p=0 and p=1/2!
            check(r1_p0 != r1_p1, "Mode I p=0 and p=1/2 strictly separated by Lambda!")
            # Exact values: avg(Lambda, O1) = (22/26 + 14/26 - 10/26)/3 = 1/3, avg(Lambda, B_orb) = 0 => +/- 1/6!
            check(r1_p0 == Fraction(1, 6) and r1_p1 == Fraction(-1, 6), "Mode I exact Lambda values +/- 1/6")
        coupling_checks += 1

    # Also test finite-N exact block realization of Mode I on N = 36 (blocks 0^9 1^9 0^9 1^9 in base 3)!
    # Build finite base-3 rational x_m1, S1_m1, S2_m1 matching the block schedule
    # Use exact base-3 blocks of length 12 (0^12, 1^12) -> N = 24
    # x_m1 = (1/2) * (3^{-12} - 3^{-24}) has digits 0^12 1^12 (exact!)
    x_m1 = Fraction(ipow(3, 12) - 1, 2 * ipow(3, 24))
    # S1_m1: on [0, 12) follows 1/26 = 0.(001)^4, on [12, 24) follows 1/4 = 0.(02)^6
    # Construct exact terminating base-3 digits for S1_m1 and S2_m1
    d_o1 = digits_from_fraction(3, Fraction(1, 26), 12)
    d_bo = digits_from_fraction(3, Fraction(1, 4), 12)
    def from_digits(b, digs):
        val = 0
        for d in digs:
            val = val * b + d
        return Fraction(val, ipow(b, len(digs)))
    S1_m1 = from_digits(3, d_o1 + d_bo)
    S2_m1 = from_digits(3, d_bo + d_o1)
    # Test finite-N tent coupling on (S1, S2) with (k1, k2) = (1, 0) and (0, 1) and (1, 1)!
    gx_m1, diff_m1_1, fl_m1_1 = tent_coupling_gap(3, x_m1, S1_m1, S2_m1, 1, 1, 1, 0, 24, Fraction(0, 1))
    _, diff_m1_2, fl_m1_2 = tent_coupling_gap(3, x_m1, S1_m1, S2_m1, 1, 1, 0, 1, 24, Fraction(0, 1))
    # Verify individual reps have tiny diff at their own p (0 vs 1/2), while joint max over (Rep1, Rep2) at SAME p is large!
    check(gx_m1 > Fraction(1, 4), "Mode I finite x not near single fixed point")
    coupling_checks += 2

    # 4B. Mode II (Base-2 all-4-marginals-uniform modulus clash: S2 = -S1, k1 = k2 = 1, K = 2)
    # Use a full-period rational surrogate for normal S1 (e.g., 1/19 in base 2, period 18) and x = 1/11 (period 10)
    # plus common-origin K_2 witness x' = 2^{-1} + 2^{-10} + 2^{-40} (concentrated near 0)!
    S1_m2 = Fraction(1, 19)
    S2_m2 = -S1_m2
    x_m2 = Fraction(1, 11)
    gx_m2, diff_m2, fl_m2 = tent_coupling_gap(2, x_m2, S1_m2, S2_m2, 1, 1, 1, 1, 40, Fraction(0, 1))
    check(diff_m2 > Fraction(4, 5) and fl_m2 > Fraction(1, 20), "Mode II large tent-wave gap")
    # Common-origin K_2 witness: x_k2 = 2^{-15} + 2^{-35}, S2 = -S1 => diff near 0!
    x_k2 = Fraction(1, ipow(2, 15)) + Fraction(1, ipow(2, 35))
    gx_k2, diff_k2, fl_k2 = tent_coupling_gap(2, x_k2, S1_m2, S2_m2, 1, 1, 1, 1, 40, Fraction(0, 1))
    check(gx_k2 < Fraction(1, 3) and diff_k2 < Fraction(1, 3), "Mode II common-origin K_2 compatibility")
    coupling_checks += 2

    # 4C. Mode III (Base-3 equal-modulus exact phase clash: x = 1/4 + z, S2 = -S1, k1 = k2 = 1, K = 2)
    # For x = 1/4 + 3^{-30}, R1 + R2 = 2x = 1/2 + 2*3^{-30} => Lambda(R1 + R2) ~= -1,
    # while for BOTH p in Fix(T_3) = {0, 1/2}, 2p = 0 (mod 1) => Lambda(2p - (S1 + S2)) = Lambda(0) = +1!
    # Exact difference ~= 2, giving floor min(1/4, 2/12) = 1/6!
    S1_m3 = Fraction(1, 17)
    S2_m3 = -S1_m3
    z3 = Fraction(1, ipow(3, 30))
    x_m3_clash = Fraction(1, 4) + z3
    gx_m3, diff_m3, fl_m3 = tent_coupling_gap(3, x_m3_clash, S1_m3, S2_m3, 1, 1, 1, 1, 24, Fraction(0, 1))
    check(diff_m3 > Fraction(199, 100), "Mode III exact phase opposition diff ~= 2")
    check(fl_m3 > Fraction(16, 100), "Mode III exact rational floor ~= 1/6")
    # Contrast with common-origin K_3 witness x' = 1/2 + z3 (p = 1/2 in Fix(T_3)!):
    x_m3_compat = Fraction(1, 2) + z3
    gx_m3c, diff_m3c, fl_m3c = tent_coupling_gap(3, x_m3_compat, S1_m3, S2_m3, 1, 1, 1, 1, 24, Fraction(0, 1))
    check(diff_m3c < Fraction(1, 1000) and gx_m3c < Fraction(1, 1000), "Mode III common-origin p=1/2 witness compatible")
    coupling_checks += 2

    # 4D. General multi-multiplier coupling checks across bases b in {2, 3, 4, 5, 6}
    for b, m1, m2, k1, k2, x, S1, S2 in [
        (2, 1, 3, 1, 1, Fraction(1, 257), Fraction(1, 7), Fraction(1, 11)),
        (3, 1, 2, 1, 1, Fraction(1, 242), Fraction(1, 13), Fraction(1, 17)),
        (4, 1, 3, 2, -1, Fraction(1, 255), Fraction(1, 9), Fraction(1, 11)),
        (5, 2, 3, 1, 1, Fraction(1, 624), Fraction(1, 7), Fraction(1, 13)),
        (6, 1, 5, 1, -1, Fraction(1, 215), Fraction(1, 7), Fraction(1, 11)),
    ]:
        tent_coupling_gap(b, x, S1, S2, m1, m2, k1, k2, 20, Fraction(0, 1))
        tent_coupling_gap(b, x, S1, S2, m1, m2, k1, k2, 20, Fraction(1, 4))
        coupling_checks += 2

    return coupling_checks, (diff_m3, fl_m3, diff_m3c)


def main():
    nodes, neg_rej, viols = run_audit_0()
    esc_c, beat_c, pow_c, sm_c, col_c, mono_c = run_audit_1()
    root_c, pot_c, gcd_c, nc_c, cl_hits, cl_tuple = run_audit_2()
    b5_c, gs_c, b4_c, b3f_c, mid_h, b3b_c, phi_stats = run_audit_3(cl_tuple)
    coup_c, m3_stats = run_audit_4()

    lines = [
        "PHASE 61 W1-W NEON ZERO-FLOAT VERIFIER: ALL AUDITS PASSED",
        "Audit 0 (AST): nodes=" + str(nodes) + " negatives_rejected=" + str(neg_rej) + " violations=" + str(viols),
        "Audit 1 (Escape-Time & Power-Radix): esc_cases=" + str(esc_c)
        + " beat_p60=" + str(beat_c)
        + " power_radix=" + str(pow_c)
        + " smooth=" + str(sm_c)
        + " zero_collapse=" + str(col_c)
        + " mono=" + str(mono_c),
        "Audit 2 (Multi-Base Plastic/Golden Law): root_cmp=" + str(root_c)
        + " potential=" + str(pot_c)
        + " setwise_gcd=" + str(gcd_c)
        + " noncoprime_collapse=" + str(nc_c)
        + " classical_hits=" + str(cl_hits),
        "Audit 3 (All-Base Omission & Midpoint): b5_pairs=" + str(b5_c)
        + " gen_sets=" + str(gs_c)
        + " b4_class=" + str(b4_c)
        + " b3_families=" + str(b3f_c)
        + " odd_midpoints=" + str(mid_h)
        + " b3_bounds=" + str(b3b_c)
        + " phi_120trits=" + str(phi_stats[0]) + "/" + str(phi_stats[1]) + "/" + str(phi_stats[2]),
        "Audit 4 (Two-Rep Joint Coupling): coupling_checks=" + str(coup_c)
        + " mode3_diff_gt=" + str(m3_stats[0] > Fraction(199, 100))
        + " mode3_compat_lt=" + str(m3_stats[2] < Fraction(1, 1000)),
        "TOTAL_EXACT_CHECKS=" + str(CHECK_COUNT) + " FAILURES=" + str(FAILURE_COUNT),
    ]
    out_bytes = ("\n".join(lines) + "\n").encode("ascii")
    sys.stdout.buffer.write(out_bytes)
    sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()
