"""Phase 63 Wave I -- Lane W1-W (Protected Independent Wildcard, Neon) Zero-Float Verifier.

Pure stdlib {ast, fractions, pathlib, sys}; exact int/Fraction arithmetic only.
Zero math import, zero float, zero complex, zero float/complex literals,
zero ast.Div, zero ast.Pow, zero built-in pow, zero assert, zero eval/exec.

Audits covered:
  Audit 0: Self-AST zero-float / pure-LF audit + 14 negative fixtures + active failure-path test.
  Audit 1 (Theorem 1): Second-harmonic coupling ellipse E(z1,z2;w1,w2) <= D(z1,w1)
      (including N=1 edge case and strict interior certification), automatic base-2 T_2-shift
      ellipse breaking GF-541's |z1|^2+|w1|^2 > 1 barrier on (-1/2, r) vs slice counterexample,
      exact sharp Fourier-to-discrepancy law Psi(|K| D) with exact sharpness normalization &
      quadratic kernel exclusion (with minimum fixed-point phase deficit, wrong-fixed-point
      counterexample, exact 2*pi^2 constant, and exact branch analysis), exact 4-point centered
      realizability vs non-centered circle-constraint gap, actual multi-stage all-4-marginals-Haar
      blind-spot witness cutoffs (M_r and M_r + 8*L_{r+1}), and named-constant transfers
      (BC-33 true mod-3 residue & finite-N mode-5 check, BC-45, BF-04, BF-21).
  Audit 2 (Theorem 2): Exact multi-scale separation capacity Phi_{b,tau}(H; N),
      restricted upper dual Phi_bar (1 <= K <= N) with single-hit/empty-hit/positive-tail fixtures,
      backward-alternating 2-separated thinning & two-sided equivalence, harmonic-spectrum witness
      (upper log enclosure + greedy single-scale comparison), true common-horizon multi-burst
      counterexample across all bases of (2,4,8) and (3,9) (plus old-construction failure check)
      for Wave II Track F exchange, and exact finite-N + tail-certified brackets on BC-33, BC-45, BC-46.
  Audit 3 (Theorem 3): Complete even-base static-vs-dynamical parity-contrast dichotomy:
      base-2 universal excess (Pi_crit(2) = 0), GF-541 Bernoulli small-bias vs finite-bias check,
      closed-form universal 1-step Markov analytic 3-function contraction on endpoint-zero space
      proving exact static equality D(mu) = |Pi|/b for all even b >= 6 and |Pi| <= 1/5, exact
      rational 16-knot contraction certificate (748 inequalities, 36 zero slacks, min positive slack
      1/6000000) proving exact static equality for ergodic 1-step Markov mu_{4, +-1/7} and non-Markov
      interior mixtures (0 < |Pi| < 1/7), plus effective balanced multi-stage Eulerian prefix checks.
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


# ---------------------------------------------------------------------------
# Pure-Integer / Exact-Fraction Primitives (Zero ast.Div, Zero ast.Pow)
# ---------------------------------------------------------------------------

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


def fpow(x, exp):
    check(isinstance(exp, int) and exp >= 0, "fpow exponent")
    fx = x if isinstance(x, Fraction) else Fraction(x, 1)
    return Fraction(ipow(fx.numerator, exp), ipow(fx.denominator, exp))


def f_floor(x):
    return x.numerator // x.denominator


def f_ceil(x):
    return -((-x.numerator) // x.denominator)


def f_fract(x):
    return x - Fraction(f_floor(x), 1)


def f_abs(x):
    return x if x >= 0 else -x


def f_max(a, b):
    return a if a >= b else b


def f_min(a, b):
    return a if a <= b else b


def f_dist_int(x):
    r = f_fract(x)
    c = Fraction(1, 1) - r
    return r if r <= c else c


def iv_outward(lo, hi, scale_bits=60):
    check(lo <= hi, "iv_outward order")
    S = 1 << scale_bits
    lo_r = Fraction(f_floor(lo * S), S)
    hi_r = Fraction(f_ceil(hi * S), S)
    check(lo_r <= lo and hi <= hi_r, "iv_outward soundness")
    return lo_r, hi_r


def f_sqrt_bracket(x, scale_bits=80):
    fx = x if isinstance(x, Fraction) else Fraction(x, 1)
    check(fx >= 0, "f_sqrt_bracket negative")
    if fx.numerator == 0:
        return Fraction(0, 1), Fraction(0, 1)
    S = 1 << scale_bits
    S2 = S * S
    num_scaled = (fx.numerator * S2) // fx.denominator
    k = isqrt_int(num_scaled)
    lo = Fraction(k, S)
    if lo * lo == fx:
        return lo, lo
    hi = Fraction(k + 1, S)
    check(lo * lo <= fx <= hi * hi, "f_sqrt_bracket invariant")
    return lo, hi


def iv_add(a, b):
    return a[0] + b[0], a[1] + b[1]


def iv_sub(a, b):
    return a[0] - b[1], a[1] - b[0]


def iv_mul(a, b):
    p1 = a[0] * b[0]
    p2 = a[0] * b[1]
    p3 = a[1] * b[0]
    p4 = a[1] * b[1]
    return f_min(f_min(p1, p2), f_min(p3, p4)), f_max(f_max(p1, p2), f_max(p3, p4))


def iv_sq(a):
    if a[0] >= 0:
        return a[0] * a[0], a[1] * a[1]
    if a[1] <= 0:
        return a[1] * a[1], a[0] * a[0]
    m = f_max(-a[0], a[1])
    return Fraction(0, 1), m * m


def iv_sqrt(a, scale_bits=64):
    lo_in = a[0] if a[0] > 0 else Fraction(0, 1)
    check(a[1] >= 0, "iv_sqrt upper negative")
    lo, _ = f_sqrt_bracket(lo_in, scale_bits=scale_bits)
    _, hi = f_sqrt_bracket(a[1], scale_bits=scale_bits)
    return lo, hi


def iv_div(a, b):
    check(b[0] > 0 or b[1] < 0, "iv_div straddles zero")
    inv_b = (fdiv(1, b[1]), fdiv(1, b[0]))
    return iv_mul(a, inv_b)


def log_ratio_bracket(r, terms=22):
    fr = r if isinstance(r, Fraction) else Fraction(r, 1)
    check(fr > 1, "log_ratio_bracket domain")
    if fr.denominator > (1 << 70):
        fr_lo, fr_hi = iv_outward(fr, fr, scale_bits=64)
        lo_a, _ = log_ratio_bracket(fr_lo, terms=terms)
        _, hi_b = log_ratio_bracket(fr_hi, terms=terms)
        return lo_a, hi_b
    t = fdiv(fr - Fraction(1, 1), fr + Fraction(1, 1))
    t2 = t * t
    one_minus_t2 = Fraction(1, 1) - t2
    cur = t
    acc = Fraction(0, 1)
    for k in range(terms):
        acc = acc + fdiv(cur, 2 * k + 1)
        cur = cur * t2
    lo = Fraction(2, 1) * acc
    rem_hi = fdiv(Fraction(2, 1) * cur, Fraction(2 * terms + 1, 1) * one_minus_t2)
    hi = lo + rem_hi
    lo, hi = iv_outward(lo, hi, scale_bits=64)
    check(lo < hi, "log_ratio_bracket width")
    return lo, hi


def log_int_bracket(n):
    check(isinstance(n, int) and n >= 2, "log_int_bracket domain")
    lo_2, hi_2 = log_ratio_bracket(Fraction(2, 1), terms=28)
    if n == 2:
        return lo_2, hi_2
    e = n.bit_length() - 1
    p2 = 1 << e
    lo = Fraction(e, 1) * lo_2
    hi = Fraction(e, 1) * hi_2
    if n > p2:
        ql, qh = log_ratio_bracket(Fraction(n, p2), terms=26)
        lo = lo + ql
        hi = hi + qh
    return lo, hi


def arctan_inv_bracket(m, terms=22):
    check(isinstance(m, int) and m >= 2, "arctan_inv_bracket domain")
    inv_m = Fraction(1, m)
    inv_m2 = inv_m * inv_m
    cur = inv_m
    acc = Fraction(0, 1)
    for k in range(terms):
        term = fdiv(cur, 2 * k + 1)
        if (k & 1) == 0:
            acc = acc + term
        else:
            acc = acc - term
        cur = cur * inv_m2
    nxt = fdiv(cur, 2 * terms + 1)
    if (terms & 1) == 0:
        return acc, acc + nxt
    return acc - nxt, acc


def pi_bracket():
    a5_lo, a5_hi = arctan_inv_bracket(5, terms=24)
    a239_lo, a239_hi = arctan_inv_bracket(239, terms=10)
    lo = Fraction(16, 1) * a5_lo - Fraction(4, 1) * a239_hi
    hi = Fraction(16, 1) * a5_hi - Fraction(4, 1) * a239_lo
    lo, hi = iv_outward(lo, hi, scale_bits=96)
    check(Fraction(31415926535, 10000000000) < lo < hi < Fraction(31415926536, 10000000000), "pi_bracket sanity")
    return lo, hi


def cos_sin_2pi_bracket(t_frac, pi_lo, pi_hi, terms=15):
    r = f_fract(t_frac)
    if r == Fraction(0, 1):
        return (Fraction(1, 1), Fraction(1, 1)), (Fraction(0, 1), Fraction(0, 1))
    if r == Fraction(1, 4):
        return (Fraction(0, 1), Fraction(0, 1)), (Fraction(1, 1), Fraction(1, 1))
    if r == Fraction(1, 2):
        return (Fraction(-1, 1), Fraction(-1, 1)), (Fraction(0, 1), Fraction(0, 1))
    if r == Fraction(3, 4):
        return (Fraction(0, 1), Fraction(0, 1)), (Fraction(-1, 1), Fraction(-1, 1))
    if r < Fraction(1, 4):
        u = r
        csign = 1
        ssign = 1
    elif r < Fraction(1, 2):
        u = Fraction(1, 2) - r
        csign = -1
        ssign = 1
    elif r < Fraction(3, 4):
        u = r - Fraction(1, 2)
        csign = -1
        ssign = -1
    else:
        u = Fraction(1, 1) - r
        csign = 1
        ssign = -1
    th_lo, th_hi = iv_outward(Fraction(2, 1) * pi_lo * u, Fraction(2, 1) * pi_hi * u, scale_bits=92)

    def _cos_pt(th):
        th2 = th * th
        cur = Fraction(1, 1)
        acc = Fraction(0, 1)
        for k in range(terms):
            if (k & 1) == 0:
                acc = acc + cur
            else:
                acc = acc - cur
            cur = fdiv(cur * th2, (2 * k + 1) * (2 * k + 2))
        if (terms & 1) == 0:
            return acc, acc + cur
        return acc - cur, acc

    def _sin_pt(th):
        th2 = th * th
        cur = th
        acc = Fraction(0, 1)
        for k in range(terms):
            if (k & 1) == 0:
                acc = acc + cur
            else:
                acc = acc - cur
            cur = fdiv(cur * th2, (2 * k + 2) * (2 * k + 3))
        if (terms & 1) == 0:
            return acc, acc + cur
        return acc - cur, acc

    c_lo_raw, _ = _cos_pt(th_hi)
    _, c_hi_raw = _cos_pt(th_lo)
    s_lo_raw, _ = _sin_pt(th_lo)
    _, s_hi_raw = _sin_pt(th_hi)
    c_lo, c_hi = (c_lo_raw, c_hi_raw) if csign == 1 else (-c_hi_raw, -c_lo_raw)
    s_lo, s_hi = (s_lo_raw, s_hi_raw) if ssign == 1 else (-s_hi_raw, -s_lo_raw)
    c_lo, c_hi = iv_outward(c_lo, c_hi, scale_bits=84)
    s_lo, s_hi = iv_outward(s_lo, s_hi, scale_bits=84)
    check(c_lo <= c_hi and s_lo <= s_hi, "cos_sin_2pi_bracket order")
    return (c_lo, c_hi), (s_lo, s_hi)


def sin_pi_bracket(x_frac, pi_lo, pi_hi):
    check(Fraction(0, 1) <= x_frac <= Fraction(1, 1), "sin_pi_bracket domain")
    _, s_iv = cos_sin_2pi_bracket(fdiv(x_frac, 2), pi_lo, pi_hi, terms=15)
    return s_iv


# ---------------------------------------------------------------------------
# Exact Finite-N Discrepancy D_N(pts) + Independent Arc Scan
# ---------------------------------------------------------------------------

def exact_disc_sample(pts):
    N = len(pts)
    check(N >= 1, "exact_disc_sample empty")
    spts = sorted(pts)
    max_s = Fraction(0, 1)
    min_s = Fraction(0, 1)
    for i, x in enumerate(spts):
        hi_val = Fraction(i + 1, N) - x
        lo_val = Fraction(i, N) - x
        if hi_val > max_s:
            max_s = hi_val
        if lo_val < min_s:
            min_s = lo_val
    return max_s - min_s


def exact_gap_arc_scan(pts):
    N = len(pts)
    check(N >= 1, "exact_gap_arc_scan empty")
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
    for i in range(U):
        pi_v = uniq[i]
        base_pref = pref[i]
        for step in range(U):
            j_raw = i + step
            pj = uniq[j_raw] if j_raw < U else uniq[j_raw - U]
            alen = (pj - pi_v) if j_raw < U else (D - pi_v + pj)
            outside = N - (pref[j_raw + 1] - base_pref)
            cost = alen * N + outside * D
            if cost < best_cost:
                best_cost = cost
    return Fraction(best_cost, DN)


def orbit_points(b, x, N):
    pts = []
    cur = f_fract(x)
    for _ in range(N):
        pts.append(cur)
        cur = f_fract(cur * b)
    return pts


def digits_from_fraction(b, x, N):
    cur = f_fract(x)
    out = []
    for _ in range(N):
        cur = cur * b
        d = f_floor(cur)
        out.append(d)
        cur = cur - Fraction(d, 1)
    return out


# ---------------------------------------------------------------------------
# Audit 0: Embedded Zero-Float / Pure-Exact AST Audit + Negative Fixtures
# ---------------------------------------------------------------------------

ALLOWED_IMPORTS = frozenset(["ast", "fractions", "pathlib", "sys"])
FORBIDDEN_NAMES = frozenset(["float", "complex", "pow", "eval", "exec", "compile", "__import__", "math", "cmath"])


def audit_source_ast(src_text):
    tree = ast.parse(src_text)
    violations = []
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_IMPORTS:
                    violations.append("forbidden_import:" + alias.name)
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            root = mod.split(".")[0]
            if root not in ALLOWED_IMPORTS:
                violations.append("forbidden_importfrom:" + mod)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                violations.append("forbidden_literal:" + tname)
        elif isinstance(node, ast.Div):
            violations.append("forbidden_ast_div")
        elif isinstance(node, ast.Pow):
            violations.append("forbidden_ast_pow")
        elif isinstance(node, ast.Assert):
            violations.append("forbidden_assert")
        elif isinstance(node, ast.Name):
            if node.id in FORBIDDEN_NAMES:
                violations.append("forbidden_name:" + node.id)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_NAMES:
                violations.append("forbidden_call:" + node.func.id)
            elif isinstance(node.func, ast.Attribute) and node.func.attr in FORBIDDEN_NAMES:
                violations.append("forbidden_attr_call:" + node.func.attr)
    return node_count, violations


def run_audit_0():
    src_path = Path(__file__)
    raw_bytes = src_path.read_bytes()
    check(b"\r" not in raw_bytes, "script must be pure LF (zero CR bytes)")
    src_text = raw_bytes.decode("utf-8")
    nodes, violations = audit_source_ast(src_text)
    check(len(violations) == 0, "self AST violations: " + str(violations))

    # 14 negative fixtures covering every forbidden construct
    neg_fixtures = [
        "import math\n",
        "from math import sqrt\n",
        "import cmath\n",
        "import numpy\n",
        "x = 1.5\n",
        "z = 2j\n",
        "y = float(1)\n",
        "w = complex(1, 2)\n",
        "q = 3 / 2\n",
        "p = 2 ** 3\n",
        "r = pow(2, 3)\n",
        "assert True\n",
        "eval('1+1')\n",
        "exec('x=1')\n",
    ]
    rejected = 0
    for sample in neg_fixtures:
        _, vs = audit_source_ast(sample)
        check(len(vs) > 0, "negative fixture not rejected: " + repr(sample))
        rejected += 1

    # Active failure-path verification (confirm check(False, ...) actually raises!)
    global CHECK_COUNT, FAILURE_COUNT
    saved_checks = CHECK_COUNT
    saved_failures = FAILURE_COUNT
    caught = False
    try:
        check(False, "intentional active failure-path test")
    except RuntimeError:
        caught = True
    CHECK_COUNT = saved_checks
    FAILURE_COUNT = saved_failures
    check(caught, "active failure path did not raise RuntimeError")
    return nodes, rejected


# ---------------------------------------------------------------------------
# Audit 1 (Theorem 1): Second-Harmonic Coupling Ellipse, Automatic Base-2
# T_2-Shift Contraction, Sharp Psi(|K| D), Quadratic Kernel Exclusion,
# Centered 4-Point Realizability vs Non-Centered Gap, All-4-Marginals-Haar
# Blind-Spot Witness, and Named-Constant Transfers (BC-33, BC-45, BF-04, BF-21)
# ---------------------------------------------------------------------------

def emp_fourier_iv(pts, k, pi_lo, pi_hi):
    N = len(pts)
    re_lo = Fraction(0, 1)
    re_hi = Fraction(0, 1)
    im_lo = Fraction(0, 1)
    im_hi = Fraction(0, 1)
    for t in pts:
        c_iv, s_iv = cos_sin_2pi_bracket(t * k, pi_lo, pi_hi, terms=15)
        re_lo = re_lo + c_iv[0]
        re_hi = re_hi + c_iv[1]
        im_lo = im_lo + s_iv[0]
        im_hi = im_hi + s_iv[1]
    return (fdiv(re_lo, N), fdiv(re_hi, N)), (fdiv(im_lo, N), fdiv(im_hi, N))


def cplx_iv_mul(a, b):
    # a = (re_iv, im_iv), b = (re_iv, im_iv)
    re = iv_sub(iv_mul(a[0], b[0]), iv_mul(a[1], b[1]))
    im = iv_add(iv_mul(a[0], b[1]), iv_mul(a[1], b[0]))
    return re, im


def cplx_iv_sq(a):
    return cplx_iv_mul(a, a)


def cplx_iv_norm2(a):
    return iv_add(iv_sq(a[0]), iv_sq(a[1]))


def cplx_iv_sub(a, b):
    return iv_sub(a[0], b[0]), iv_sub(a[1], b[1])


def verify_ellipse_support_iv(u_pts, v_pts, mu_pts, K, pi_lo, pi_hi):
    """Verify closed-disk containment AND second-harmonic ellipse support inequalities.

    Here u_pts represent k1*b^n*S1 + k2*b^n*S2, v_pts represent k1*b^n*R1 + k2*b^n*R2,
    so u_pts[n] + v_pts[n] == K * mu_pts[n] (mod 1).
    Checks:
      (1) Closed-disk containment |mu_hat(K) - z1*w1|^2 <= (1-|z1|^2)(1-|w1|^2)
      (2) For rational unit directions (cos phi, sin phi) on the ellipse:
          Re(e^{-i(phi + psi)} (mu_hat(K) - z1*w1)) <= sqrt(R_+^2 cos^2 phi + R_-^2 sin^2 phi)
          using exact algebraic rotation by e^{i*theta_u}, e^{i*theta_w} via 2*psi = theta_u + theta_w!
    """
    N = len(u_pts)
    for n in range(N):
        check(f_dist_int(u_pts[n] + v_pts[n] - K * mu_pts[n]) == 0, "two-rep identity mismatch")
    z1 = emp_fourier_iv(u_pts, 1, pi_lo, pi_hi)
    z2 = emp_fourier_iv(u_pts, 2, pi_lo, pi_hi)
    w1 = emp_fourier_iv(v_pts, 1, pi_lo, pi_hi)
    w2 = emp_fourier_iv(v_pts, 2, pi_lo, pi_hi)
    muK = emp_fourier_iv(mu_pts, K, pi_lo, pi_hi)

    # Disk check
    z1_n2 = cplx_iv_norm2(z1)
    w1_n2 = cplx_iv_norm2(w1)
    su2 = iv_sub((Fraction(1, 1), Fraction(1, 1)), z1_n2)
    sw2 = iv_sub((Fraction(1, 1), Fraction(1, 1)), w1_n2)
    su2 = (f_max(Fraction(0, 1), su2[0]), f_max(Fraction(0, 1), su2[1]))
    sw2 = (f_max(Fraction(0, 1), sw2[0]), f_max(Fraction(0, 1), sw2[1]))
    z1w1 = cplx_iv_mul(z1, w1)
    delta = cplx_iv_sub(muK, z1w1)
    delta_n2 = cplx_iv_norm2(delta)
    r0_sq = iv_mul(su2, sw2)
    check(delta_n2[0] <= r0_sq[1], "closed disk containment violated")

    # Second cumulants kappa_u = z2 - z1^2, kappa_w = w2 - w1^2
    ku = cplx_iv_sub(z2, cplx_iv_sq(z1))
    kw = cplx_iv_sub(w2, cplx_iv_sq(w1))
    ku_n2 = cplx_iv_norm2(ku)
    kw_n2 = cplx_iv_norm2(kw)
    ku_abs = iv_sqrt(ku_n2, scale_bits=80)
    kw_abs = iv_sqrt(kw_n2, scale_bits=80)
    # Caratheodory-Toeplitz: |kappa_u| <= sigma_u^2, |kappa_w| <= sigma_w^2
    check(ku_abs[0] <= su2[1], "Caratheodory bound for u")
    check(kw_abs[0] <= sw2[1], "Caratheodory bound for w")

    # Semi-axes squared R_+^2, R_-^2:
    # R_+^2 = (su2*sw2 + |ku||kw| + sqrt((su2^2 - |ku|^2)(sw2^2 - |kw|^2))) / 2
    # R_-^2 = (su2*sw2 - |ku||kw| + sqrt((su2^2 - |ku|^2)(sw2^2 - |kw|^2))) / 2
    du = iv_sub(iv_sq(su2), ku_n2)
    dw = iv_sub(iv_sq(sw2), kw_n2)
    du = (f_max(Fraction(0, 1), du[0]), f_max(Fraction(0, 1), du[1]))
    dw = (f_max(Fraction(0, 1), dw[0]), f_max(Fraction(0, 1), dw[1]))
    rad = iv_sqrt(iv_mul(du, dw), scale_bits=80)
    prod_k = iv_mul(ku_abs, kw_abs)
    rp2 = iv_div(iv_add(iv_add(r0_sq, prod_k), rad), (Fraction(2, 1), Fraction(2, 1)))
    rm2 = iv_div(iv_add(iv_sub(r0_sq, prod_k), rad), (Fraction(2, 1), Fraction(2, 1)))
    rm2 = (f_max(Fraction(0, 1), rm2[0]), f_max(Fraction(0, 1), rm2[1]))

    # Check R_-^2 <= R_+^2 <= sigma_u^2 * sigma_w^2
    check(rm2[0] <= rp2[1], "R_- <= R_+")
    check(rp2[0] <= r0_sq[1], "R_+ <= R_0 (ellipse inside disk)")

    # Direct major-axis bound: |delta|^2 <= R_+^2
    # Enforce tight interval precision (width < 2^{-36}) so consistency checks have negligible width,
    # and track STRICT interior certification (upper LHS < lower RHS)!
    check(delta_n2[1] - delta_n2[0] < Fraction(1, 1 << 36), "tight delta_n2 enclosure")
    check(rp2[1] - rp2[0] < Fraction(1, 1 << 36), "tight R_+^2 enclosure")
    check(delta_n2[0] <= rp2[1], "ellipse major-axis containment |delta|^2 <= R_+^2")
    is_strict_disk = (delta_n2[1] < r0_sq[0])
    is_strict_major = (delta_n2[1] < rp2[0])

    # Rational shrinkage inequality when su2*sw2 > 0:
    # su2*sw2 - R_+^2 >= (sw2*|ku| - su2*|kw|)^2 / (4 * su2 * sw2)
    if r0_sq[0] > 0:
        lhs_sh = iv_sub(r0_sq, rp2)
        num_sh = iv_sq(iv_sub(iv_mul(sw2, ku_abs), iv_mul(su2, kw_abs)))
        rhs_sh = iv_div(num_sh, iv_mul((Fraction(4, 1), Fraction(4, 1)), r0_sq))
        check(lhs_sh[1] >= rhs_sh[0], "rational ellipse shrinkage inequality")

    # Exact rotated ellipse quadratic check whenever kappa_u * kappa_w != 0:
    # Notice e^{2 i psi} = (ku * kw) / (|ku| * |kw|) = (cx, sy).
    # For any Delta = dx + i dy, let Delta^2 = (dx^2 - dy^2) + i (2 dx dy).
    # In rotated frame (X + i Y) = e^{-i psi} Delta:
    #   X^2 - Y^2 = Re(e^{-2 i psi} Delta^2) = cx*(dx^2 - dy^2) + sy*(2 dx dy)
    #   X^2 + Y^2 = |Delta|^2
    # Therefore X^2 = (|Delta|^2 + Re(e^{-2 i psi} Delta^2)) / 2,
    #           Y^2 = (|Delta|^2 - Re(e^{-2 i psi} Delta^2)) / 2!
    # ZERO square-root angle ambiguity, ZERO atan2!!
    kukw = cplx_iv_mul(ku, kw)
    is_strict_rot = False
    if prod_k[0] > 0:
        cx_iv = iv_div(kukw[0], prod_k)
        sy_iv = iv_div(kukw[1], prod_k)
        d2 = cplx_iv_sq(delta)
        rot_diff = iv_add(iv_mul(cx_iv, d2[0]), iv_mul(sy_iv, d2[1]))
        X2 = iv_div(iv_add(delta_n2, rot_diff), (Fraction(2, 1), Fraction(2, 1)))
        Y2 = iv_div(iv_sub(delta_n2, rot_diff), (Fraction(2, 1), Fraction(2, 1)))
        X2 = (f_max(Fraction(0, 1), X2[0]), f_max(Fraction(0, 1), X2[1]))
        Y2 = (f_max(Fraction(0, 1), Y2[0]), f_max(Fraction(0, 1), Y2[1]))
        # Check axial bounds |X| <= R_+, |Y| <= R_- as well as cleared quadratic!
        check(X2[0] <= rp2[1], "rotated ellipse major axial bound X^2 <= R_+^2")
        check(Y2[0] <= rm2[1], "rotated ellipse minor axial bound Y^2 <= R_-^2")
        # Cleared ellipse inequality: R_-^2 * X^2 + R_+^2 * Y^2 <= R_+^2 * R_-^2
        lhs_el = iv_add(iv_mul(rm2, X2), iv_mul(rp2, Y2))
        rhs_el = iv_mul(rp2, rm2)
        check(lhs_el[1] - lhs_el[0] < Fraction(1, 1 << 32), "tight rotated ellipse LHS enclosure")
        check(lhs_el[0] <= rhs_el[1], "exact rotated ellipse inequality R_-^2 X^2 + R_+^2 Y^2 <= R_+^2 R_-^2")
        is_strict_rot = (lhs_el[1] < rhs_el[0])
    return z1, z2, w1, w2, muK, rp2, rm2, r0_sq, (is_strict_disk, is_strict_major, is_strict_rot)


def run_audit_1(pi_lo, pi_hi):
    # Part 1A/1B: Synchronized two-representation ellipse checks across 12 distinct test fixtures
    # Including:
    #  (a) z1 = w1 = 0 with |z2| != |w2| (breaking GF-541's vacuous unit disk!)
    #  (b) z1 = w1 = 0 with |z2| = |w2| = 1, orthogonal phases (vertical segment i[-1,1])
    #  (c) Base-2 automatic T_2-shift ellipse at (-1/2, 7/10) inside GF-541 blind spot
    #  (d) General base-3, base-4, base-6 orbits
    ellipse_fixtures = 0
    strict_rot_cnt = 0

    # Fixture 0: N = 1 degenerate singleton case (E = D = {z1 * w1}, R_+ = R_- = R_0 = 0)
    u0 = [Fraction(1, 7)]
    v0 = [Fraction(2, 7)]
    m0 = [Fraction(3, 7)]
    _, _, _, _, _, rp2_0, rm2_0, r0_0, _ = verify_ellipse_support_iv(u0, v0, m0, 1, pi_lo, pi_hi)
    check(r0_0[0] == Fraction(0, 1) and r0_0[1] < Fraction(1, 1 << 70), "N=1 singleton R_0^2 = 0")
    check(rp2_0[0] == Fraction(0, 1) and rm2_0[0] == Fraction(0, 1), "N=1 singleton R_+ = R_- = 0")
    ellipse_fixtures += 1

    # Fixture 1: z1 = w1 = 0, z2 = 0 (4-pt uniform on {1/8,3/8,5/8,7/8}), w2 = 1 (on {0, 1/2})
    # Exact R_+ = R_- = 1/sqrt(2), attained with exact equality!
    u1 = [Fraction(1, 8), Fraction(7, 8), Fraction(3, 8), Fraction(5, 8)]
    v1 = [Fraction(0, 1), Fraction(0, 1), Fraction(1, 2), Fraction(1, 2)]
    m1 = [f_fract(u1[i] + v1[i]) for i in range(4)]
    _, _, _, _, muK1, rp2_1, rm2_1, r0_1, _ = verify_ellipse_support_iv(u1, v1, m1, 1, pi_lo, pi_hi)
    # R_0^2 = 1, while R_+^2 = R_-^2 = 1/2 (strict 2x area shrinkage!), and |mu_hat(1)|^2 = 1/2 exact!
    check(r0_1[0] >= Fraction(99, 100), "fixture 1 disk is unit disk")
    check(rp2_1[1] < Fraction(51, 100) and rp2_1[0] > Fraction(49, 100), "fixture 1 R_+^2 = 1/2")
    check(cplx_iv_norm2(muK1)[0] > Fraction(49, 100), "fixture 1 attains 1/sqrt(2) boundary")
    ellipse_fixtures += 1

    # Fixture 2: z1 = w1 = 0, z2 = +1 ({0, 1/2}), w2 = -1 ({1/4, 3/4}) => vertical segment i[-1, 1]!
    u2 = [Fraction(0, 1), Fraction(1, 2), Fraction(0, 1), Fraction(1, 2)]
    v2 = [Fraction(1, 4), Fraction(3, 4), Fraction(1, 4), Fraction(3, 4)]
    m2 = [f_fract(u2[i] + v2[i]) for i in range(4)]
    _, _, _, _, muK2, rp2_2, rm2_2, _, _ = verify_ellipse_support_iv(u2, v2, m2, 1, pi_lo, pi_hi)
    check(rm2_2[1] == Fraction(0, 1), "fixture 2 R_-^2 = 0 exactly")
    check(muK2[0][0] == Fraction(0, 1) and muK2[0][1] == Fraction(0, 1), "fixture 2 Re(mu_hat)=0")
    ellipse_fixtures += 1

    # Fixture 3: z1 = w1 = 0, z2 = 1/2, w2 = 0 (u on {0,1/2} x 3 + {1/4,3/4} x 1 -> z2 = 1/2; v uniform 4-pt)
    u3 = [Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 4), Fraction(3, 4)]
    v3 = [Fraction(0, 1), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(0, 1), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]
    m3 = [f_fract(u3[i] + v3[i]) for i in range(8)]
    _, _, _, _, _, rp2_3, _, _, st3 = verify_ellipse_support_iv(u3, v3, m3, 1, pi_lo, pi_hi)
    # R_+^2 = (1 + sqrt(3)/2)/2 < 0.934 < 1, and rational bound 1 - (1/2)^2/8 = 31/32
    check(rp2_3[1] < Fraction(94, 100), "fixture 3 strictly shrinks below unit disk")
    check(st3[1], "fixture 3 strict interior major-axis certification")
    ellipse_fixtures += 1

    # Fixtures 4..12: Genuine T_b-orbits in bases 2, 3, 4, 6 with synchronized two-representations
    orbit_specs = [
        (2, 1, 1, 1, 1, Fraction(1, 3), Fraction(1, 5), Fraction(1, 7), 40),
        (2, 1, 1, 1, 1, Fraction(1, 3), Fraction(2, 11), Fraction(3, 13), 48),
        (2, 1, 2, 1, 1, Fraction(1, 9), Fraction(1, 7), Fraction(2, 15), 42),
        (2, 1, 1, 1, -2, Fraction(2, 7), Fraction(1, 5), Fraction(3, 17), 36),
        (3, 1, 1, 1, 1, Fraction(1, 4), Fraction(1, 5), Fraction(1, 8), 32),
        (3, 1, 1, 1, 2, Fraction(1, 7), Fraction(2, 5), Fraction(1, 10), 30),
        (4, 1, 1, 1, 1, Fraction(1, 5), Fraction(1, 9), Fraction(2, 7), 30),
        (6, 1, 1, 1, 1, Fraction(1, 5), Fraction(1, 7), Fraction(2, 11), 28),
        # Base-2 orbit with S1+S2 = 1/3 (z1 = -1/2), R1+R2 = -1/5 (w1 = -1/4 over 40 steps), K = 2
        (2, 1, 1, 1, 1, Fraction(1, 15), Fraction(1, 3), Fraction(0, 1), 40),
    ]
    for b, m1_c, m2_c, k1, k2, x_v, s1_v, s2_v, N_v in orbit_specs:
        K = k1 * m1_c + k2 * m2_c
        r1_v = m1_c * x_v - s1_v
        r2_v = m2_c * x_v - s2_v
        A_v = k1 * s1_v + k2 * s2_v
        B_v = k1 * r1_v + k2 * r2_v
        u_pts = orbit_points(b, A_v, N_v)
        v_pts = orbit_points(b, B_v, N_v)
        mu_pts = orbit_points(b, x_v, N_v)
        z1_o, z2_o, w1_o, w2_o, _, _, _, _, st_o = verify_ellipse_support_iv(u_pts, v_pts, mu_pts, K, pi_lo, pi_hi)
        if st_o[2]:
            strict_rot_cnt += 1
        # In base 2, verify BOTH automatic T_2-shift relations |z2 - z1| <= 2/N AND |w2 - w1| <= 2/N,
        # plus exact telescoping identity z2 - z1 = (u_N - u_0)/N and w2 - w1 = (w_N - w_0)/N!
        if b == 2:
            diff_z = cplx_iv_sub(z2_o, z1_o)
            diff_w = cplx_iv_sub(w2_o, w1_o)
            bound_sq = fpow(Fraction(2, N_v), 2)
            check(cplx_iv_norm2(diff_z)[0] <= bound_sq, "base-2 shift |z2-z1| <= 2/N")
            check(cplx_iv_norm2(diff_w)[0] <= bound_sq, "base-2 shift |w2-w1| <= 2/N")
            # Direct telescoping cross-check: u_N = e(2^N * A_v), u_0 = e(A_v)
            uN_iv = cos_sin_2pi_bracket(f_fract(ipow(2, N_v) * A_v), pi_lo, pi_hi, terms=15)
            u0_iv = cos_sin_2pi_bracket(f_fract(A_v), pi_lo, pi_hi, terms=15)
            tele_z = cplx_iv_sub(uN_iv, u0_iv)
            tele_z = (iv_div(tele_z[0], (Fraction(N_v, 1), Fraction(N_v, 1))), iv_div(tele_z[1], (Fraction(N_v, 1), Fraction(N_v, 1))))
            check(diff_z[0][0] <= tele_z[0][1] and tele_z[0][0] <= diff_z[0][1], "base-2 exact telescoping Re(z2-z1)")
            check(diff_z[1][0] <= tele_z[1][1] and tele_z[1][0] <= diff_z[1][1], "base-2 exact telescoping Im(z2-z1)")
            wN_iv = cos_sin_2pi_bracket(f_fract(ipow(2, N_v) * B_v), pi_lo, pi_hi, terms=15)
            w0_iv = cos_sin_2pi_bracket(f_fract(B_v), pi_lo, pi_hi, terms=15)
            tele_w = cplx_iv_sub(wN_iv, w0_iv)
            tele_w = (iv_div(tele_w[0], (Fraction(N_v, 1), Fraction(N_v, 1))), iv_div(tele_w[1], (Fraction(N_v, 1), Fraction(N_v, 1))))
            check(diff_w[0][0] <= tele_w[0][1] and tele_w[0][0] <= diff_w[0][1], "base-2 exact telescoping Re(w2-w1)")
            check(diff_w[1][0] <= tele_w[1][1] and tele_w[1][0] <= diff_w[1][1], "base-2 exact telescoping Im(w2-w1)")
        ellipse_fixtures += 1
    check(strict_rot_cnt >= 6, "at least 6 genuine orbits strictly certified inside rotated ellipse")

    # Part 1B: Exact algebraic check of base-2 automatic T_2-shift threshold (23 - 3*sqrt(33))/8 < 1
    # At z1 = -1/2, w1 = r in (0, 1):
    # |z1*w1|^2 = r^2/4, R_-^2 = 3*(1-r)/8.
    # Strict exclusion: r^2/4 > 3*(1-r)/8 <=> 2*r^2 + 3*r - 3 > 0!
    r_crit_lo = Fraction(68614, 100000)
    r_crit_hi = Fraction(68615, 100000)
    check(2 * r_crit_lo * r_crit_lo + 3 * r_crit_lo - 3 < 0, "r_crit lower bound")
    check(2 * r_crit_hi * r_crit_hi + 3 * r_crit_hi - 3 > 0, "r_crit upper bound")
    # Threshold |z1|^2 + |w1|^2 = 1/4 + r_crit^2 in (0.7207, 0.7209) << 1
    sum_sq_hi = Fraction(1, 4) + r_crit_hi * r_crit_hi
    check(sum_sq_hi < Fraction(721, 1000), "automatic T_2 threshold < 0.721 << 1")
    # Verify exact blind-spot test point (-1/2, 7/10):
    # |z1|^2 + |w1|^2 = 1/4 + 49/100 = 74/100 < 1 (GF-541 blind!)
    # |z1*w1|^2 = 49/400 > 45/400 = R_-^2 (T_2 ellipse triggers!)
    # Exact max |zeta|^2 on E_{T_2}(-1/2, 7/10) = 12/25 = 48/100 < 1!
    r7 = Fraction(7, 10)
    check(Fraction(1, 4) + r7 * r7 == Fraction(74, 100) and Fraction(74, 100) < 1, "(-1/2,7/10) in GF-541 blind spot")
    rp2_bs = Fraction(108, 400)  # (3*sqrt(3)/10)^2 = 27/100 = 108/400
    rm2_bs = Fraction(45, 400)   # (3*sqrt(5)/20)^2 = 45/400
    cx_bs = Fraction(-7, 20)
    check(cx_bs * cx_bs == Fraction(49, 400) and Fraction(49, 400) > rm2_bs, "(-1/2,7/10) excludes 0")
    max_mod2_bs = cx_bs * cx_bs + rp2_bs + fdiv(4 * cx_bs * cx_bs * rm2_bs, 4 * (rp2_bs - rm2_bs))
    check(max_mod2_bs == Fraction(12, 25), "exact max |zeta|^2 = 12/25 on E_{T_2}(-1/2, 7/10)")

    # Verify slice specificity: at z1 = w1 = 5/8 in C_2, |z1|^2 + |w1|^2 = 25/32 > 0.7208,
    # yet psi = 0 (horizontal major axis) and R_+ = sigma^2 = 39/64 > 25/64 = z1*w1, so 0 lies INSIDE E_{T_2}!
    z_sl = Fraction(5, 8)
    check(f_abs(z_sl - z_sl * z_sl) <= 1 - z_sl * z_sl, "(5/8) in C_2")
    check(2 * z_sl * z_sl == Fraction(25, 32) and Fraction(25, 32) > sum_sq_hi, "(5/8, 5/8) exceeds slice threshold")
    check(1 - z_sl * z_sl == Fraction(39, 64) and Fraction(39, 64) > z_sl * z_sl, "0 lies inside E_{T_2}(5/8, 5/8)")

    # Base-2 Caratheodory shift cardioid |z - z^2| <= 1 - |z|^2:
    # Real axis: x >= -1/2 (sharp at -1/2); imaginary axis: |y| <= 1/sqrt(3)
    for num, den in [(-1, 2), (0, 1), (1, 2), (3, 4), (1, 1)]:
        x_c = Fraction(num, den)
        check(f_abs(x_c - x_c * x_c) <= 1 - x_c * x_c, "real cardioid valid")
    x_bad = Fraction(-51, 100)
    check(f_abs(x_bad - x_bad * x_bad) > 1 - x_bad * x_bad, "real cardioid excludes x < -1/2")
    y_ok = Fraction(577, 1000)
    y_bad = Fraction(578, 1000)
    check(y_ok * y_ok * (1 + y_ok * y_ok) <= fpow(1 - y_ok * y_ok, 2), "imag cardioid valid")
    check(y_bad * y_bad * (1 + y_bad * y_bad) > fpow(1 - y_bad * y_bad, 2), "imag cardioid excludes |y| > 1/sqrt(3)")

    # Part 1C: Exact Sharp Fourier-to-Discrepancy Law |mu_hat(K)| <= Psi(|K| D)
    # & Algebraic bound Psi(x) <= 2x - x^3 & Quadratic Kernel-Exclusion Law
    psi_checks = 0
    for q_idx in range(1, 40):
        x_q = Fraction(q_idx, 40)
        s_iv = sin_pi_bracket(x_q, pi_lo, pi_hi)
        psi_iv = iv_add((x_q, x_q), iv_div(s_iv, (pi_lo, pi_hi)))
        # Algebraic upper bound: sin(pi*x)/pi <= x*(1 - x^2), so Psi(x) <= 2*x - x^3
        alg_hi = 2 * x_q - fpow(x_q, 3)
        check(psi_iv[1] <= alg_hi, "Psi(x) <= 2x - x^3")
        # Dual near-1 lower bound: 1 - Psi(1 - u) = u - sin(pi*u)/pi >= u^3
        u_q = Fraction(1, 1) - x_q
        one_minus_psi_lo = Fraction(1, 1) - psi_iv[1]
        check(one_minus_psi_lo >= fpow(u_q, 3) or u_q == 0, "1 - Psi(x) >= (1-x)^3")
        # Check algebraic inversion: if r = psi_iv[0], then r/2 + r^3/16 <= x_q!
        r_lo = psi_iv[0]
        inv1 = fdiv(r_lo, 2) + fdiv(fpow(r_lo, 3), 16)
        check(inv1 <= x_q, "algebraic inversion r/2 + r^3/16 <= Psi^{-1}(r)")
        # And 1 - (1 - r_lo)^{1/3} <= x_q <=> (1 - x_q)^3 <= 1 - r_lo (already checked!)
        psi_checks += 1

    # Part 1C(1) Sharpness normalization verification (Major M1):
    # For k = |K| >= 1 and D in (0, 1/k], mass D at each j/k and open gap of length D centered at (j+1/2)/k
    # has total mass k*D + (1 - k*D) = 1, exact discrepancy D, and pushforward Fourier magnitude Psi(k*D).
    for k_sh, D_sh in [(1, Fraction(1, 3)), (2, Fraction(1, 4)), (2, Fraction(1, 2)), (3, Fraction(1, 6)), (4, Fraction(1, 8))]:
        x_sh = Fraction(k_sh, 1) * D_sh
        check(Fraction(0, 1) < x_sh <= Fraction(1, 1), "sharpness parameter k*D in (0, 1]")
        # Total mass = k * D (atoms) + k * (1/k - D) (Lebesgue density 1 outside gaps) = 1
        check(k_sh * D_sh + k_sh * (Fraction(1, k_sh) - D_sh) == Fraction(1, 1), "sharp measure probability mass == 1")
        # In each period [j/k, (j+1)/k), F(t)-t rises by +D at j/k and drops linearly by -D across gap of length D => D(mu) == D
        # Pushforward by t -> k*t mod 1 puts mass k*D at 0 and gap k*D at 1/2 => Fourier coeff == k*D + sin(pi*k*D)/pi == Psi(k*D)
        s_sh = sin_pi_bracket(x_sh, pi_lo, pi_hi)
        psi_sh = iv_add((x_sh, x_sh), iv_div(s_sh, (pi_lo, pi_hi)))
        # Verify wrong D/k normalization at k=2, D=1/2 yields actual discrepancy D/k = 1/4 and Fourier Psi(1/2) < 1
        if k_sh == 2 and D_sh == Fraction(1, 2):
            check(psi_sh[0] == Fraction(1, 1) and psi_sh[1] == Fraction(1, 1), "k=2, D=1/2 true normalization attains Psi(1)=1")
            s_half = sin_pi_bracket(Fraction(1, 2), pi_lo, pi_hi)
            psi_half = iv_add((Fraction(1, 2), Fraction(1, 2)), iv_div(s_half, (pi_lo, pi_hi)))
            check(psi_half[1] < Fraction(82, 100), "old D/k normalization at k=2, D=1/2 gave Psi(1/2) < 0.82 < 1")
        psi_checks += 1

    # Part 1C(2) Reviewer C1 wrong-fixed-point counterexample:
    kex_checks = 0
    # b = 3, K = 1, x = 0, N = 2, prescribed p = 1/2 => D_N = 1 (g = 0), mu_hat(1) = 1,
    # arbitrary-fixed-point deficit Delta_{p=1/2} = 1 - Re(e(-1/2)*1) = 2 gives positive RHS > 0 = g (FAILS!),
    # whereas minimum fixed-point deficit Delta_fix = min_{a in {0,1}}(1 - Re(e(-a/2)*1)) = 0 and Delta_mod = 0 PASS!
    pts_c1 = orbit_points(3, Fraction(0, 1), 2)
    check(exact_disc_sample(pts_c1) == Fraction(1, 1) and exact_gap_arc_scan(pts_c1) == Fraction(0, 1), "C1 counterexample g=0")
    mu_c1 = emp_fourier_iv(pts_c1, 1, pi_lo, pi_hi)
    check(mu_c1[0] == (Fraction(1, 1), Fraction(1, 1)) and mu_c1[1] == (Fraction(0, 1), Fraction(0, 1)), "C1 counterexample mu_hat=1")
    C_31_hi = Fraction(2, 1) * pi_hi * pi_hi * fpow(Fraction(3, 2), 2)
    delta_bad_c1 = Fraction(2, 1)
    sq_bad_lo, _ = f_sqrt_bracket(fdiv(delta_bad_c1, C_31_hi), scale_bits=56)
    rhs_bad_c1 = f_min(Fraction(1, 4), f_min(fdiv(delta_bad_c1, 2), sq_bad_lo))
    check(rhs_bad_c1 > Fraction(0, 1), "C1 arbitrary fixed point p=1/2 produces strictly positive (invalid) RHS > g=0")
    # Repaired minimum fixed-point deficit over a in {0, 1} (p = a / 2):
    delta_fix_c1_hi = Fraction(2, 1)
    for a_fp in range(2):
        rot_c, rot_s = cos_sin_2pi_bracket(Fraction(-a_fp, 2), pi_lo, pi_hi, terms=15)
        re_rot = iv_sub(iv_mul(rot_c, mu_c1[0]), iv_mul(rot_s, mu_c1[1]))
        df_hi = f_max(Fraction(0, 1), Fraction(1, 1) - re_rot[0])
        if df_hi < delta_fix_c1_hi:
            delta_fix_c1_hi = df_hi
    check(delta_fix_c1_hi == Fraction(0, 1), "C1 repaired min-fixed-point deficit == 0 <= g=0")
    kex_checks += 1

    # Check Psi(|K| D_N) >= |mu_hat(K)| (CERTIFIED upper LHS <= lower RHS, including KD >= 1 plateau)
    # AND repaired quadratic kernel-exclusion bound using minimum fixed-point deficit Delta_fix & exact C_{b,K} = 2*pi^2*K^2*(b/(b-1))^2!
    orbit_test_list = [
        (2, Fraction(1, 3), 24, 1),
        (2, Fraction(1, 3), 24, 2),
        (2, Fraction(1, 5), 32, 1),
        (2, Fraction(1, 7), 30, 1),
        (2, Fraction(1, 7), 30, 3),
        (2, Fraction(3, 17), 34, 2),
        (3, Fraction(1, 4), 24, 1),
        (3, Fraction(1, 5), 28, 2),
        (4, Fraction(1, 5), 24, 1),
        (4, Fraction(2, 9), 27, 2),
        (6, Fraction(1, 5), 25, 1),
        (6, Fraction(2, 11), 26, 2),
    ]
    for b, x_v, N_v, K in orbit_test_list:
        pts = orbit_points(b, x_v, N_v)
        D_N = exact_disc_sample(pts)
        g_arc = exact_gap_arc_scan(pts)
        check(D_N + g_arc == Fraction(1, 1), "D_N + arc_gap == 1 cross-check")
        muK = emp_fourier_iv(pts, K, pi_lo, pi_hi)
        mod_iv = iv_sqrt(cplx_iv_norm2(muK), scale_bits=56)
        KD = Fraction(K, 1) * D_N
        if KD < Fraction(1, 1):
            s_iv = sin_pi_bracket(KD, pi_lo, pi_hi)
            psi_lo = KD + fdiv(s_iv[0], pi_hi)
            check(mod_iv[1] <= psi_lo, "certified sharp bound |mu_hat(K)| <= Psi(|K| D_N)")
        else:
            check(mod_iv[1] - mod_iv[0] < Fraction(1, 1 << 40), "tight plateau modulus enclosure")
            if D_N < Fraction(1, 1):
                check(mod_iv[1] <= Fraction(1, 1), "certified plateau bound |mu_hat(K)| <= 1 when D_N < 1")
            else:
                check(mod_iv[0] <= Fraction(1, 1), "plateau bound |mu_hat(K)| <= 1 at exact fixed point")
        # Compute stronger minimum fixed-point phase deficit directly via exact shifted angles:
        # Delta_fix = min_{0 <= a < b-1} (1/N) * sum_{n=0}^{N-1} (1 - cos(2*pi*K*(u_n - a/(b-1))))
        # (Exact zero with zero rounding noise whenever orbit sits on a fixed point a/(b-1)!)
        delta_fix_hi = Fraction(2, 1)
        delta_fix_lo = Fraction(2, 1)
        for a_fp in range(b - 1):
            p_fp = Fraction(a_fp, b - 1)
            d_lo_acc = Fraction(0, 1)
            d_hi_acc = Fraction(0, 1)
            for u_pt in pts:
                c_iv, _ = cos_sin_2pi_bracket(Fraction(K, 1) * (u_pt - p_fp), pi_lo, pi_hi, terms=15)
                d_lo_acc = d_lo_acc + (Fraction(1, 1) - c_iv[1])
                d_hi_acc = d_hi_acc + (Fraction(1, 1) - c_iv[0])
            d_lo = f_max(Fraction(0, 1), fdiv(d_lo_acc, N_v))
            d_hi = f_max(Fraction(0, 1), fdiv(d_hi_acc, N_v))
            if d_lo < delta_fix_lo:
                delta_fix_lo = d_lo
            if d_hi < delta_fix_hi:
                delta_fix_hi = d_hi
        # Confirm Delta_mod <= Delta_fix
        delta_mod_lo = f_max(Fraction(0, 1), Fraction(1, 1) - mod_iv[1])
        check(delta_mod_lo <= delta_fix_hi, "Delta_mod <= Delta_fix")
        # Exact C_{b,K} = 2 * pi^2 * K^2 * (b/(b-1))^2 enclosed via [pi_lo, pi_hi]
        ratio_sq = Fraction(K * K * b * b, (b - 1) * (b - 1))
        C_bK_lo = Fraction(2, 1) * pi_lo * pi_lo * ratio_sq
        C_bK_hi = Fraction(2, 1) * pi_hi * pi_hi * ratio_sq
        check(C_bK_hi < Fraction(20, 1) * ratio_sq, "exact C_{b,K} < 20 K^2 (b/(b-1))^2")
        # Certify upper enclosure of RHS <= exact g_arc!
        _, sq_hi = f_sqrt_bracket(fdiv(delta_fix_hi, C_bK_lo), scale_bits=56)
        rhs_kex_hi = f_min(Fraction(1, b + 1), f_min(fdiv(delta_fix_hi, 2), sq_hi))
        check(g_arc >= rhs_kex_hi, "certified quadratic kernel-exclusion floor (Delta_fix, exact 2*pi^2)")
        kex_checks += 1

    # Verify exact branch ordering (Major M2) and >11.8x improvement on GF-541 disk bound (b=2, K=2, Delta=9/512):
    # Branch crossover at Delta = 4 / C_{2,2} = 1 / (8 * pi^2) ~ 0.012665:
    #   0 < Delta < 4/C  =>  Delta/2 < sqrt(Delta/C)  (LINEAR branch governs!)
    #   Delta > 4/C      =>  sqrt(Delta/C) < Delta/2  (SQRT branch governs, subject to 1/(b+1) cap!)
    C_22_lo = Fraction(32, 1) * pi_lo * pi_lo
    C_22_hi = Fraction(32, 1) * pi_hi * pi_hi
    d_small = Fraction(1, 1000)
    check(d_small < fdiv(Fraction(4, 1), C_22_hi), "small Delta < 4 / C_{2,2}")
    sq_small_lo, _ = f_sqrt_bracket(fdiv(d_small, C_22_hi), scale_bits=56)
    check(fdiv(d_small, 2) < sq_small_lo, "for 0 < Delta < 4/C, linear branch Delta/2 is smaller (governs)")
    d_gf = Fraction(9, 512)
    check(d_gf > fdiv(Fraction(4, 1), C_22_lo), "Delta = 9/512 > 4 / C_{2,2}")
    gf541_floor = Fraction(9, 14336)  # 9 / (512 * 28), using GF-541 conservative rational divisor 28 > 8*pi+2
    # Conservative C = 320 floor: sqrt((9/512)/320) = 3/(128*sqrt(10)) = 0.007411588... < 0.007415, ratio 11.8058... > 11.8
    cons_lo, cons_hi = f_sqrt_bracket(fdiv(d_gf, 320), scale_bits=56)
    check(cons_hi < fdiv(d_gf, 2), "sqrt term governs at Delta=9/512 (C=320)")
    check(Fraction(7411, 1000000) < cons_lo and cons_hi < Fraction(7412, 1000000), "conservative floor 3/(128*sqrt(10)) in (0.007411, 0.007412)")
    check(cons_lo > fdiv(Fraction(118, 10), 1) * gf541_floor, "conservative quadratic floor > 11.8x GF-541 rational floor")
    # Exact C_{2,2} = 32*pi^2 floor: 3/(128*pi) = 0.00746039... > 0.007460, ratio > 11.88x
    ex_lo, ex_hi = f_sqrt_bracket(fdiv(d_gf, C_22_hi), scale_bits=56)
    check(ex_lo > Fraction(746, 100000), "exact C_{2,2}=32*pi^2 floor > 0.007460")
    check(ex_lo > fdiv(Fraction(1188, 100), 1) * gf541_floor, "exact quadratic floor > 11.88x GF-541 rational floor")
    # Compare also against unrounded GF-541 divisor (8*pi + 2): ratio still > 11.4x conservatively and > 11.5x exactly
    gf541_unrounded_hi = fdiv(d_gf, Fraction(8, 1) * pi_lo + Fraction(2, 1))
    check(cons_lo > fdiv(Fraction(114, 10), 1) * gf541_unrounded_hi, "conservative floor > 11.4x unrounded GF-541 floor")
    # Note GF-541 witness actual limiting weights (7/8, 1/16, 1/16) at (0, 1/3, 2/3) => actual limiting deficit 3/16
    mu_gf_actual = Fraction(7, 8) + Fraction(1, 8) * Fraction(-1, 2)
    check(Fraction(1, 1) - mu_gf_actual == Fraction(3, 16), "GF-541 witness actual limiting modulus deficit == 3/16")

    # Part 1D: Exact zero-residual 4-point centered boundary realizability of E(0, z2; 0, w2)
    # Using Pythagorean triples (a_p, b_p, c_p) so a_1, a_2, b_1, b_2 are ALL EXACT RATIONALS!
    # Wait: if r = (a1^2 - a2^2) with a1^2 + a2^2 = 1 (rational Pythagorean triple!),
    # e.g., (4/5, 3/5) => r = 7/25; (12/13, 5/13) => r = 119/169; (24/25, 7/25) => r = 527/625; (15/17, 8/17) => r = 161/289!
    # AND for ANY rational angle 2*gamma (Pythagorean triple (cg, sg)), solve:
    #   (r - s*cg) cos(2th) = s*sg sin(2th)
    # To keep cos(2th), sin(2th) rational OR check exact quadratic identity:
    # Let D_sq = (r - s*cg)^2 + (s*sg)^2 > 0; check directly in exact Q(sqrt(D_sq)) arithmetic!
    # An element of Q(sqrt(D)) is a pair (q0, q1) representing q0 + q1*sqrt(D)!
    realize_checks = 0
    pyth = [(4, 3, 5), (12, 5, 13), (15, 8, 17), (24, 7, 25)]
    gammas = [(1, 0, 1), (0, 1, 1), (-1, 0, 1), (3, 4, 5), (4, 3, 5), (-3, 4, 5), (5, 12, 13), (8, 15, 17)]
    for a1n, a2n, ad in pyth:
        a1 = Fraction(a1n, ad)
        a2 = Fraction(a2n, ad)
        r_v = a1 * a1 - a2 * a2
        for b1n, b2n, bd in pyth:
            b1 = Fraction(b1n, bd)
            b2 = Fraction(b2n, bd)
            s_v = b1 * b1 - b2 * b2
            # Vertices: gamma = 0 (Delta = R_+ = a1*b1 + a2*b2), gamma = pi/2 (Delta = i*R_- = i*(a1*b2 + a2*b1))
            # Check exact 4-point realization on (e1, e2) in {+1, -1}^2 with prob 1/4 each!
            R_plus = a1 * b1 + a2 * b2
            R_minus = a1 * b2 + a2 * b1
            for sign_mode in (0, 1, 2, 3):
                # 0: +R_+, 1: -R_+, 2: +i R_-, 3: -i R_-
                eu_re = Fraction(0, 1)
                eu_im = Fraction(0, 1)
                eu2_re = Fraction(0, 1)
                eu2_im = Fraction(0, 1)
                ew_re = Fraction(0, 1)
                ew_im = Fraction(0, 1)
                ew2_re = Fraction(0, 1)
                ew2_im = Fraction(0, 1)
                ec_re = Fraction(0, 1)
                ec_im = Fraction(0, 1)
                for e1 in (1, -1):
                    for e2 in (1, -1):
                        ux = a1 * e1
                        uy = a2 * e2
                        check(ux * ux + uy * uy == Fraction(1, 1), "4-pt |u|=1")
                        if sign_mode == 0:
                            f1, f2 = e1, -e2
                        elif sign_mode == 1:
                            f1, f2 = -e1, e2
                        elif sign_mode == 2:
                            f1, f2 = e2, e1
                        else:
                            f1, f2 = -e2, -e1
                        wx = b1 * f1
                        wy = b2 * f2
                        check(wx * wx + wy * wy == Fraction(1, 1), "4-pt |w|=1")
                        eu_re = eu_re + fdiv(ux, 4)
                        eu_im = eu_im + fdiv(uy, 4)
                        eu2_re = eu2_re + fdiv(ux * ux - uy * uy, 4)
                        eu2_im = eu2_im + fdiv(2 * ux * uy, 4)
                        ew_re = ew_re + fdiv(wx, 4)
                        ew_im = ew_im + fdiv(wy, 4)
                        ew2_re = ew2_re + fdiv(wx * wx - wy * wy, 4)
                        ew2_im = ew2_im + fdiv(2 * wx * wy, 4)
                        ec_re = ec_re + fdiv(ux * wx - uy * wy, 4)
                        ec_im = ec_im + fdiv(ux * wy + uy * wx, 4)
                check(eu_re == 0 and eu_im == 0 and ew_re == 0 and ew_im == 0, "centered means 0")
                check(eu2_re == r_v and eu2_im == 0 and ew2_re == s_v and ew2_im == 0, "exact z2=r, w2=s")
                if sign_mode == 0:
                    check(ec_re == R_plus and ec_im == 0, "exact +R_+ vertex")
                elif sign_mode == 1:
                    check(ec_re == -R_plus and ec_im == 0, "exact -R_+ vertex")
                elif sign_mode == 2:
                    check(ec_re == 0 and ec_im == R_minus, "exact +i R_- vertex")
                else:
                    check(ec_re == 0 and ec_im == -R_minus, "exact -i R_- vertex")
                realize_checks += 1

            # General oblique angle 2*gamma = (cg, sg) via exact algebraic check in Q(sqrt(D_sq)):
            # Write A_g = r - s*cg, B_g = s*sg, D_sq = A_g^2 + B_g^2.
            # When D_sq > 0: cos(2th) = B_g / sqrt(D_sq), sin(2th) = A_g / sqrt(D_sq).
            # Check: |r * cos(2th)| = |r * B_g| / sqrt(D_sq) < 1 whenever r^2 * B_g^2 < D_sq!
            for cgn, sgn, gd in gammas:
                cg = Fraction(cgn, gd)
                sg = Fraction(sgn, gd)
                Ag = r_v - s_v * cg
                Bg = s_v * sg
                D_sq = Ag * Ag + Bg * Bg
                if D_sq == 0:
                    continue
                # Verify p = (1 + r*c)/2 in (0, 1) <=> r^2 * Bg^2 < D_sq (strictly since |r| < 1!)
                check(r_v * r_v * Bg * Bg < D_sq, "4-pt weight p in (0, 1) strictly")
                # Verify the exact boundary point (R_+ cos(phi_g), R_- sin(phi_g)) satisfies
                # ellipse equation: here f = Q e where Q = [[cos g, sin g],[sin g, -cos g]],
                # E[e1^2] = E[e2^2] = 1, E[e1 e2] = 0 =>
                #   E[ux*wx - uy*wy] = (a1*b1 + a2*b2) * cos(g) = R_+ * cos(g)
                #   E[ux*wy + uy*wx] = (a1*b2 + a2*b1) * sin(g) = R_- * sin(g)
                # AND check |u|^2 = |v|^2 = 1 identically on the two lines (theta_1, theta_1 + pi/2):
                # On theta_1: (e1^2 - e2^2)/(e1^2 + e2^2) = c, 2*e1*e2/(e1^2 + e2^2) = s_t
                # Check s_v*(c*cg + s_t*sg) == r_v*c identically!
                # Since c = Bg/sqrt(D_sq), s_t = Ag/sqrt(D_sq):
                # s_v*(Bg*cg + Ag*sg) = s_v*(s_v*sg*cg + (r_v - s_v*cg)*sg) = r_v*s_v*sg = r_v*Bg!
                lhs_circ = s_v * (Bg * cg + Ag * sg)
                rhs_circ = r_v * Bg
                check(lhs_circ == rhs_circ, "exact |v|^2 = |u|^2 = 1 identity for oblique 4-pt coupling")
                # Check boundary point lies EXACTLY on ellipse:
                # (R_+ cos g)^2 / R_+^2 + (R_- sin g)^2 / R_-^2 = cos^2 g + sin^2 g = 1!
                check(cg * cg + sg * sg == Fraction(1, 1), "oblique point on exact ellipse boundary")
                realize_checks += 1

    # Non-centered circle-constraint gap counterexample:
    # z1 = w1 = eps in (0, 1), z2 = 2*eps^2 - 1, w2 = 1 =>
    #   ellipse is vertical segment eps^2 + i[-(1-eps^2), 1-eps^2] (half-length 1 - eps^2),
    #   true S^1 x S^1 max |Im| is (1 - eps)*sqrt(1 - eps^2) < 1 - eps^2!
    for eps in [Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(3, 5)]:
        ell_hl_sq = fpow(Fraction(1, 1) - eps * eps, 2)
        true_hl_sq = fpow(Fraction(1, 1) - eps, 2) * (Fraction(1, 1) - eps * eps)
        check(true_hl_sq < ell_hl_sq, "non-centered circle-constraint strict gap")
        # Ratio true^2 / ell^2 = (1 - eps) / (1 + eps)
        check(fdiv(true_hl_sq, ell_hl_sq) == fdiv(Fraction(1, 1) - eps, Fraction(1, 1) + eps), "exact gap ratio")
        # And simultaneously 0 excluded (Re = eps^2 > 0) AND K_b excluded (max |zeta|^2 = eps^4 + (1-eps^2)^2 < 1)!
        max_ell_mod2 = fpow(eps, 4) + ell_hl_sq
        check(max_ell_mod2 < Fraction(1, 1), "non-centered equal-modulus tiny-eps simultaneous pinch")
        realize_checks += 1

    # Part 1E: Actual multi-stage all-4-marginals-Haar blind-spot witness (Critical C2) + Named-Constant Transfers
    witness_checks = 0
    # 1. Exact multi-stage witness with L_r = 2^{r^2}: L_1 = 2, L_2 = 16 => M_1 = 20, M_2 = 180
    #    (Stage 3 begins with 8*L_3 = 4096 zeros, so truncating beta after M_2=180 has error < 2^{-4276} on [0, 180)!)
    L1_w, L2_w = 2, 16
    M1_w = 10 * L1_w          # 20
    M2_w = M1_w + 10 * L2_w   # 180
    N1p_w = M1_w + 8 * L2_w   # 148 = M_1 + 8*L_2 (peak-discrepancy cutoff)
    b_ms = (
        [0] * (8 * L1_w) + [1 - (n % 2) for n in range(2 * L1_w)]
        + [0] * (8 * L2_w) + [1 - (n % 2) for n in range(2 * L2_w)]
    )
    check(len(b_ms) == M2_w, "multi-stage witness exact length M_2 = 180")
    for n in range(M2_w):
        check(((n % 2) + b_ms[n]) in (0, 1), "multi-stage witness zero binary carry at every position")
    # Check alternating-block counts at BOTH repaired cutoffs N_2 = M_2 = 180 and N_1' = M_1 + 8*L_2 = 148
    alt_at_M2 = 2 * L1_w + 2 * L2_w
    alt_at_N1p = 2 * L1_w
    check(Fraction(alt_at_M2, M2_w) == Fraction(1, 5), "repaired cutoff M_2 = 180 has exact 1/5 alternating fraction")
    check(Fraction(alt_at_N1p, N1p_w) == Fraction(1, 37), "repaired cutoff M_1 + 8*L_2 = 148 has 4/148 alternating fraction")
    # Confirm old erroneous cutoff 10*S_2 = 5*M_2 = 900 (inside Stage 3's 4096 zeros) misses blind spot!
    t_old = Fraction(alt_at_M2, 5 * M2_w)
    check(t_old == Fraction(1, 25), "old erroneous cutoff 10*S_r gives alternating fraction 1/25")
    w1_old = Fraction(1, 1) - Fraction(3, 2) * t_old
    check(w1_old == Fraction(47, 50), "old cutoff gives w1 -> 47/50")
    check(Fraction(1, 4) + w1_old * w1_old > Fraction(1, 1), "old cutoff has |z1|^2 + |w1|^2 > 1 (misses blind spot!)")
    check(Fraction(2, 3) - t_old == Fraction(47, 75), "old cutoff gives limit discrepancy 47/75")
    # Build exact Fraction beta_ms and exact alpha = 1/3, y_ms = (alpha + beta_ms)/2
    alpha_ms = Fraction(1, 3)
    beta_ms = Fraction(0, 1)
    p2_inv = Fraction(1, 2)
    for n in range(M2_w):
        if b_ms[n] == 1:
            beta_ms = beta_ms + p2_inv
        p2_inv = fdiv(p2_inv, 2)
    y_ms = fdiv(alpha_ms + beta_ms, 2)
    u_ms = orbit_points(2, alpha_ms, M2_w)
    v_ms = orbit_points(2, beta_ms, M2_w)
    m_ms = orbit_points(2, y_ms, M2_w)
    # Verify actual cutoff N_2 = M_2 = 180 lands inside GF-541 blind spot near (-1/2, 7/10, -1/5) with D near 7/15!
    z1_ms, _, w1_ms, _, mu2_ms, _, _, _, _ = verify_ellipse_support_iv(u_ms, v_ms, m_ms, 2, pi_lo, pi_hi)
    check(f_abs(z1_ms[0][0] - Fraction(-1, 2)) < Fraction(1, 1000), "M_2=180 z1 == -1/2")
    check(f_abs(w1_ms[0][0] - Fraction(7, 10)) < Fraction(1, 20), "M_2=180 w1 near 7/10")
    check(f_abs(mu2_ms[0][0] - Fraction(-1, 5)) < Fraction(1, 20), "M_2=180 mu_hat(2) near -1/5")
    sum_sq_ms = iv_add(cplx_iv_norm2(z1_ms), cplx_iv_norm2(w1_ms))
    check(sum_sq_ms[1] < Fraction(1, 1), "M_2=180 sits strictly inside GF-541 blind spot |z1|^2+|w1|^2 < 1")
    D_M2 = exact_disc_sample(m_ms)
    check(f_abs(D_M2 - Fraction(7, 15)) < Fraction(1, 15), "M_2=180 discrepancy tracks 7/15")
    # Verify actual cutoff N_1' = M_1 + 8*L_2 = 148 tracks w1 -> 1 - 3/74 and D -> 2/3 - 1/37!
    w1_148 = emp_fourier_iv(v_ms[:N1p_w], 1, pi_lo, pi_hi)
    D_148 = exact_disc_sample(m_ms[:N1p_w])
    check(f_abs(w1_148[0][0] - (Fraction(1, 1) - Fraction(3, 74))) < Fraction(1, 20), "M_1+8*L_2=148 w1 tracks 1 - 3/74")
    check(f_abs(D_148 - (Fraction(2, 3) - Fraction(1, 37))) < Fraction(1, 15), "M_1+8*L_2=148 discrepancy tracks 2/3 - 1/37")
    # Exact atomic limit discrepancies: t = 1/5 => D = 7/15; t = 0 => D = 2/3
    for t_lim, exp_D in [(Fraction(1, 5), Fraction(7, 15)), (Fraction(0, 1), Fraction(2, 3))]:
        atoms_y = [
            (Fraction(0, 1), t_lim),
            (Fraction(1, 3), fdiv(Fraction(1, 1) - t_lim, 2)),
            (Fraction(2, 3), fdiv(Fraction(1, 1) - t_lim, 2)),
        ]
        best_arc_y = Fraction(0, 1)
        for i in range(3):
            for j in range(3):
                p_i = atoms_y[i][0]
                p_j = atoms_y[j][0]
                alen = (p_j - p_i) if j >= i else (Fraction(1, 1) - p_i + p_j)
                mass = Fraction(0, 1)
                idx = i
                while True:
                    mass = mass + atoms_y[idx][1]
                    if idx == j:
                        break
                    idx = (idx + 1) % 3
                exc = mass - alen
                if exc > best_arc_y:
                    best_arc_y = exc
        check(best_arc_y == exp_D, "witness exact atomic limit discrepancy")
    witness_checks += 10

    # Named-Constant Transfer 1: BC-45 (K_2 = K_even + K_odd) in bases b = 2^e * u
    # Exact Pythagorean 3-4-5 factorization: 80*lam^2 - 72*lam + 9 = (20*lam - 3)*(4*lam - 3)
    for lam_num in range(1, 10):
        lam = Fraction(lam_num, 20)
        lhs_f = 80 * lam * lam - 72 * lam + 9
        rhs_f = (20 * lam - 3) * (4 * lam - 3)
        check(lhs_f == rhs_f, "BC-45 3-4-5 factorization")
    # Check b = 1536 = 3 * 2^9: lambda = ln(3)/ln(1536) < 3/20 <=> 3^20 < 1536^3
    check(ipow(3, 20) < ipow(1536, 3), "BC-45 b=1536 triggers cofinal |z|^2+|w|^2 > 1")
    check(ipow(3, 20) > ipow(768, 3), "BC-45 b=768 sharp below threshold")
    # Eventual (all N) threshold: 2*(1 - 2*lam)^2 > 1 <=> lam < (1 - 1/sqrt(2))/2
    # Check b = 3072 = 3 * 2^10: lambda = ln(3)/ln(3072) < (1 - 1/sqrt(2))/2!
    ln3_lo, ln3_hi = log_int_bracket(3)
    ln3072_lo, ln3072_hi = log_int_bracket(3072)
    lam_3072_hi = fdiv(ln3_hi, ln3072_lo)
    check(2 * fpow(Fraction(1, 1) - 2 * lam_3072_hi, 2) > Fraction(1, 1), "BC-45 b=3072 triggers eventual |z|^2+|w|^2 > 1")
    witness_checks += 4

    # Named-Constant Transfer 2: BC-33 (Theta_3(1/2)) + BF-21 (K_{2,6}) in GF-541 blind spot!
    # Check shell residues of K_{2,6} = sum_{j>=0} 2^{-6^j} mod 3:
    # j=0: 2^{-1} = 2 mod 3; j>=1: 6^j even => 2^{-6^j} = 1 mod 3 => sum = 2 + k mod 3.
    # At N = 6^{3q+2}, zero-shell (k = 1 mod 3) fraction = (5/6)/(1 - 1/216) = 36/43!
    p0_k26 = fdiv(Fraction(5, 6), Fraction(1, 1) - Fraction(1, 216))
    check(p0_k26 == Fraction(36, 43), "K_{2,6}/3 zero-shell fraction 36/43")
    w1_k26 = p0_k26 * Fraction(1, 1) + (Fraction(1, 1) - p0_k26) * Fraction(-1, 2)
    check(w1_k26 == Fraction(65, 86), "K_{2,6}/3 cofinal w1 = 65/86")
    z1_th = Fraction(-1, 2)
    # Blind spot check: |z1|^2 + |w1|^2 = 6074/7396 < 1
    check(z1_th * z1_th + w1_k26 * w1_k26 == Fraction(6074, 7396) and Fraction(6074, 7396) < 1, "BC-33+BF-21 in GF-541 blind spot")
    # Automatic T_2-shift ellipse check: R_-^2 = 3*(1 - w1)/8 = 63/688 < 4225/29584 = |z1*w1|^2!
    rm2_k26 = fdiv(3 * (Fraction(1, 1) - w1_k26), 8)
    check(rm2_k26 == Fraction(63, 688), "BC-33+BF-21 R_-^2 = 63/688")
    check(rm2_k26 < fpow(z1_th * w1_k26, 2), "BC-33+BF-21 T_2 ellipse certifies nonnormality!")
    # Direct verification of first 12 shells of K_{2,6} mod 3 and TRUE Theta_3(1/2) mod 3 (Critical C3)!
    # Remember BC-33 is Theta_3(1/2) = 2 + sum_{j>=2} 2^{-(j^2 - 1)}, so initial integer part is 2 (NOT 0!)
    # before division by 3: full partial sum residue mod 3 is 1 for even m >= 2 and 2 for odd m >= 1!
    res_k26 = 0
    for j in range(12):
        # 2^{-6^j} mod 3: 6^0=1 -> 2, 6^j even -> 1
        term = 2 if j == 0 else 1
        res_k26 = (res_k26 + term) % 3
        check(res_k26 == (j + 2) % 3, "K_{2,6} mod 3 shell residue")
    res_th = 2  # integer part 2 of Theta_3(1/2) = 2 + sum_{j>=2} 2^{-(j^2 - 1)}
    for j in range(2, 20):
        # 2^{-(j^2 - 1)} mod 3: j even -> j^2-1 odd -> 2; j odd -> j^2-1 even -> 1
        term = 2 if (j % 2 == 0) else 1
        res_th = (res_th + term) % 3
        check(res_th == (1 if (j % 2 == 0) else 2), "true Theta_3(1/2) mod 3 shell residue (1 even, 2 odd)")
    # Direct finite-N orbit check of Theta_3(1/2)/3 at N = 144 (truncated through j = 13):
    # Global prefix Re(mu_hat(5)) = -1/2 + O(1/sqrt(N)) is already < -3/10 (ruling out old +1/4!),
    # while interior of shell m = 12 (indices [143, 159) before next jump at 167) is within 1/20 of -1/2,
    # and D_144(Theta_3(1/2)/3; 2) tracks 2/3 (NOT in K_2!).
    x_th_full = Fraction(2, 1) + rational_from_binary_hits(2, [k * k - 2 for k in range(2, 14)])
    x_th_div3 = fdiv(x_th_full, 3)
    pts_th3 = orbit_points(2, x_th_div3, 160)
    mu5_th3 = emp_fourier_iv(pts_th3[:144], 5, pi_lo, pi_hi)
    check(mu5_th3[0][1] < Fraction(-3, 10), "Theta_3(1/2)/3 mode-5 global prefix Re < -0.30 (tracks -1/2, rules out +1/4)")
    check(f_abs(mu5_th3[1][0]) < Fraction(1, 10), "Theta_3(1/2)/3 mode-5 Im near 0")
    # Shell m = 12 interior [143, 159) (16 consecutive interior steps, >= 8 bits before next jump at 167):
    mu5_shell = emp_fourier_iv(pts_th3[143:159], 5, pi_lo, pi_hi)
    check(f_abs(mu5_shell[0][0] - Fraction(-1, 2)) < Fraction(1, 50), "Theta_3(1/2)/3 shell interior mode-5 Re within 0.02 of -1/2")
    D_th3 = exact_disc_sample(pts_th3[:144])
    check(Fraction(1, 2) < D_th3 < Fraction(3, 4), "Theta_3(1/2)/3 global D_144 in (1/2, 3/4) (tracks 2/3, not in K_2)")
    D_th3_shell = exact_disc_sample(pts_th3[143:159])
    check(f_abs(D_th3_shell - Fraction(2, 3)) < Fraction(1, 50), "Theta_3(1/2)/3 shell interior discrepancy within 0.02 of 2/3")
    witness_checks += 10

    # Named-Constant Transfer 3: BC-33 (Theta_3(1/2)/3) + BC-45 (K_2/5) all-N two-sided pinch!
    # Check shell residues of K_2 mod 5: j=0 -> 3, j=1 -> 4, j>=2 -> 1 => sum = k + 1 mod 5 for k >= 2
    res_k2_5 = 0
    for j in range(15):
        # 2^{-2^j} mod 5: inverse of 2 is 3 mod 5, so 3^{2^j} mod 5
        inv2_pow = 3 if j == 0 else (4 if j == 1 else 1)
        res_k2_5 = (res_k2_5 + inv2_pow) % 5
        if j >= 2:
            check(res_k2_5 == (j + 1) % 5, "K_2 mod 5 shell residue")
    p0_min_5 = Fraction(1, 31)
    p0_max_5 = Fraction(16, 31)
    w_min_5 = p0_min_5 + (Fraction(1, 1) - p0_min_5) * Fraction(-1, 4)
    w_max_5 = p0_max_5 + (Fraction(1, 1) - p0_max_5) * Fraction(-1, 4)
    check(w_min_5 == Fraction(-13, 62) and w_max_5 == Fraction(49, 124), "K_2/5 exact Fourier range")
    witness_checks += 3

    # Named-Constant Transfer 4: Multi-Prime BF-04 Signed Stoneham sums (p = 3, q = 5)
    # Kronecker density of log 5 / log 3 not in Q (since 3^a != 5^b for a,b >= 1):
    # At a >= 8/9, c in [1/2, 3/4]: a^2 + c^2 >= 337/324 > 1, |a - c| >= 5/36 > 0
    a_st = Fraction(8, 9)
    c_st_lo = Fraction(1, 2)
    c_st_hi = Fraction(3, 4)
    check(a_st * a_st + c_st_lo * c_st_lo == Fraction(337, 324) and Fraction(337, 324) > 1, "BF-04 multi-prime nonnormality")
    check(a_st - c_st_hi == Fraction(5, 36) and Fraction(5, 36) > 0, "BF-04 multi-prime kernel exclusion")
    # Also check range overlap theorem for two non-degenerate BF-04 shells: 1/p <= 1/3 < 2/3 <= (q-1)/q
    for p_st in (3, 5, 7, 11):
        for q_st in (3, 5, 7, 11):
            if p_st != q_st:
                check(Fraction(1, p_st) < Fraction(q_st - 1, q_st), "BF-04 range overlap obstruction")
    witness_checks += 3

    return ellipse_fixtures, strict_rot_cnt, psi_checks, kex_checks, realize_checks, witness_checks


# ---------------------------------------------------------------------------
# Audit 2 (Theorem 2): Exact Multi-Scale Separation Capacity, Thinning,
# Harmonic-Spectrum Separation, Globally Spread Multi-Burst Counterexample
# (Wave II Track F Handoff), and Exact Asymptotics on BC-33, BC-45, BC-46
# ---------------------------------------------------------------------------

def gaps_from_hits(H):
    if not H:
        return []
    sh = sorted(H)
    gs = [sh[0] + 1]
    for i in range(1, len(sh)):
        gs.append(sh[i] - sh[i - 1])
    return gs


def volume_V(H, K):
    gs = gaps_from_hits(H)
    return sum(g if g < K else K for g in gs)


def tail_count_E(H, j):
    gs = gaps_from_hits(H)
    return sum(1 for g in gs if g >= j)


def capacity_Phi(H, N, b, tau):
    best = Fraction(0, 1)
    # Check K = 1..N (stopping once N * tau * b^{-K} < 1 and best >= 1)
    bp = b
    for K in range(1, N + 1):
        t1 = fdiv(Fraction(N, 1) * tau, bp)
        t2 = Fraction(volume_V(H, K), 1)
        val = f_min(t1, t2)
        if val > best:
            best = val
        if t1 < best:
            break
        bp = bp * b
    return best


def upper_Phi_bar(H, N, b):
    best = Fraction(N + 1, 1)
    bp = b
    for K in range(1, N + 1):
        val = fdiv(Fraction(N, 1), bp) + Fraction(volume_V(H, K), 1)
        if val < best:
            best = val
        if Fraction(volume_V(H, K), 1) > best:
            break
        bp = bp * b
    return best


def backward_thin(H):
    sh = sorted(H)
    m = len(sh)
    if m == 0:
        return []
    # Keep sh[m-1], sh[m-3], sh[m-5], ...
    out = [sh[i] for i in range(m - 1, -1, -2)]
    out.reverse()
    return out


def rational_from_binary_hits(b, H):
    # x = sum_{h in H} b^{-(h + 1)}
    max_h = max(H) if H else 0
    den = ipow(b, max_h + 1)
    num = 0
    for h in H:
        num += ipow(b, max_h - h)
    return Fraction(num, den)


def run_audit_2():
    # Part 2A & 2B: Multi-scale capacity lower bound, identity V_N(H; K) = sum_{j=1}^K E_j(H),
    # backward-alternating 2-separated thinning, and universal two-sided equivalence!
    cap_checks = 0
    test_configs = [
        (2, 60, [0, 2, 4, 6, 8, 10]),                              # initial tight burst
        (2, 80, [5, 25, 45, 65]),                                  # uniform separated
        (2, 90, [2, 4, 6, 30, 32, 34, 60, 62, 64]),                # 3 spread bursts
        (2, 100, [1, 3, 7, 15, 31, 63]),                           # exponential (BC-45-like)
        (2, 100, [3, 8, 15, 24, 35, 48, 63, 80, 99]),              # quadratic (BC-33-like)
        (2, 96, [0, 1, 2, 3, 4, 20, 21, 22, 50, 51, 52, 53]),      # unseparated adjacent hits
        (3, 60, [1, 3, 5, 20, 22, 40, 42, 55]),                    # base 3 spread clusters
        (3, 60, [0, 1, 2, 3, 10, 11, 30, 31, 32, 50]),             # base 3 adjacent
        (4, 50, [2, 5, 8, 25, 28, 45]),                            # base 4
        (6, 48, [1, 4, 7, 20, 23, 36, 39]),                        # base 6
        (10, 40, [0, 2, 5, 15, 25, 35]),                           # base 10
    ]
    for b, N, H in test_configs:
        # 1. Exact summation-by-parts identity V_N(H; K) == sum_{j=1}^K E_j(H)
        for K in [1, 2, 3, 5, 10, 20]:
            v_val = volume_V(H, K)
            s_val = sum(tail_count_E(H, j) for j in range(1, K + 1))
            check(v_val == s_val, "V_N(H; K) == sum E_j(H)")
            check(v_val >= K * tail_count_E(H, K), "V_N >= K * E_K (dominates single-scale)")

        # 2. Backward-alternating 2-separated thinning H'
        Hp = backward_thin(H)
        for i in range(1, len(Hp)):
            check(Hp[i] - Hp[i - 1] >= 2, "thinned H' is 2-separated")
        for K in range(1, N + 1):
            check(2 * volume_V(Hp, K) >= volume_V(H, K), "V_N(H'; K) >= (1/2) V_N(H; K) for ALL K")

        # 3. Exact rational orbit x_{H'} with BOTH tail 0 AND positive perturbation tail b^{-2N}/(2b+1)
        #    (verifying the irrational-tail regime b^{-2N}*alpha_irr with alpha_irr in (0, 1/b)!)
        x_hp_zero = rational_from_binary_hits(b, Hp)
        x_hp_tail = x_hp_zero + Fraction(1, ipow(b, 2 * N) * (2 * b + 1))
        tau = Fraction(1, b * b)
        phi_hp = capacity_Phi(Hp, N, b, tau)
        phi_h = capacity_Phi(H, N, b, tau)
        phi_bar_hp = upper_Phi_bar(Hp, N, b)
        phi_bar_h = upper_Phi_bar(H, N, b)
        lb = f_min(Fraction(N - 1, 2), phi_hp)
        for x_cur in (x_hp_zero, x_hp_tail):
            pts = orbit_points(b, x_cur, N)
            for h in Hp:
                disp = f_dist_int(Fraction(b - 1, 1) * pts[h])
                check(disp >= tau, "2-separated 0-1 support has clearance >= b^{-2}")
            D_N = exact_disc_sample(pts)
            G_N = Fraction(N, 1) * (Fraction(1, 1) - D_N)
            if x_cur == x_hp_zero:
                g_arc = exact_gap_arc_scan(pts)
                check(D_N + g_arc == Fraction(1, 1), "audit 2 D_N + arc_gap == 1")
            check(G_N >= lb, "Theorem 2A multi-scale capacity lower bound")
            check(G_N <= phi_bar_hp, "Theorem 2B matching upper bound (1 <= K <= N)")
        check(phi_bar_hp <= phi_bar_h, "monotone upper bound")
        # Universal equivalence constant (for nonempty H): Phi_bar(H; N) <= max(4, 2*b) * b^2 * Phi_{b, b^{-2}}(H; N)
        C_eq = Fraction((4 if 4 >= 2 * b else 2 * b) * b * b, 1)
        check(phi_bar_h <= C_eq * phi_h, "Theorem 2B two-sided universal equivalence")
        cap_checks += 1

    # Critical C4 adversarial edge cases: single-hit H={0} and empty-hit H=[] at b=2, N=3 with positive tail!
    # Reviewer C4 fixture 1: b=2, N=3, H=H'={0}, tail t = 2^{-6} * (1/3) = 1/192 in (0, 1/128).
    # Orbit is (1/2 + t, 2t, 4t): G = 1 + 6t = 33/32 > 1 = inf_{K>=1}(3*2^{-K} + 1), refuting unrestricted inf,
    # whereas restricted Phi_bar([0], 3, 2) = min_{1<=K<=3}(3*2^{-K} + 1) = 11/8 >= 33/32 holds!
    t_c4 = Fraction(1, 192)
    pts_c4_s = orbit_points(2, Fraction(1, 2) + t_c4, 3)
    check(pts_c4_s == [Fraction(1, 2) + t_c4, 2 * t_c4, 4 * t_c4], "C4 single-hit orbit exact")
    G_c4_s = Fraction(3, 1) * exact_gap_arc_scan(pts_c4_s)
    check(G_c4_s == Fraction(33, 32) and G_c4_s > Fraction(1, 1), "C4 single-hit G > 1 refutes unrestricted inf")
    phib_c4_s = upper_Phi_bar([0], 3, 2)
    check(phib_c4_s == Fraction(11, 8) and G_c4_s <= phib_c4_s, "C4 single-hit passes restricted 1 <= K <= N Phi_bar")
    # Reviewer C4 fixture 2: b=2, N=3, H=[], positive tail t = 1/192.
    # Phi = 0 while G > 0, so H != empty is required for multiplicative equivalence; G <= Phi_bar([], 3, 2) = 3/8 holds!
    pts_c4_e = orbit_points(2, t_c4, 3)
    G_c4_e = Fraction(3, 1) * exact_gap_arc_scan(pts_c4_e)
    check(capacity_Phi([], 3, 2, Fraction(1, 4)) == Fraction(0, 1), "C4 empty-hit Phi == 0")
    check(G_c4_e > Fraction(0, 1), "C4 empty-hit positive-tail orbit has G > 0")
    phib_c4_e = upper_Phi_bar([], 3, 2)
    check(phib_c4_e == Fraction(3, 8) and G_c4_e <= phib_c4_e, "C4 empty-hit G <= restricted Phi_bar([], 3, 2) = 3/8")
    cap_checks += 2

    # Part 2A(ii): Harmonic-Spectrum Witness beating ALL unthinned single-scale gap counts r*E_r(H) by > 0.75 * ln(M)
    # (using certified UPPER log enclosure lnM_hi, AND explicitly checking Major M3's greedy scale-M packing >= V/2!)
    harm_checks = 0
    for M in [120, 360, 720]:
        # Gaps g_i = M // i for i = 1..M
        pos = -1
        H_harm = []
        for i in range(1, M + 1):
            g_i = M // i
            pos += g_i
            H_harm.append(pos)
        K_test = M
        V_val = volume_V(H_harm, K_test)
        # Unthinned single-scale optimum max_{r >= 1} r * E_r(H_harm)
        max_single = 0
        for r in range(1, M + 1):
            val = r * tail_count_E(H_harm, r)
            if val > max_single:
                max_single = val
        check(max_single == M, "harmonic spectrum max unthinned single-scale == M")
        # Certified against UPPER enclosure lnM_hi (Minor m4)!
        lnM_lo, lnM_hi = log_int_bracket(M)
        check(Fraction(V_val, max_single) > Fraction(3, 4) * lnM_hi, "harmonic spectrum beats unthinned r*E_r by > 0.75 * ln_hi(M)")
        # Greedy scale-M packing (Major M3): retain rightmost hit, discard all within M-1 to its left, repeat;
        # verify greedy packing already captures >= V_val / 2!
        H_greedy = []
        last_kept = None
        for h in reversed(H_harm):
            if last_kept is None or (last_kept - h) >= M:
                H_greedy.append(h)
                last_kept = h
        H_greedy.reverse()
        check(2 * volume_V(H_greedy, M) >= V_val, "Major M3: greedy scale-M packing captures >= V(M)/2")
        harm_checks += 1

    # Part 2C: TRUE Common-Horizon Multi-Burst Counterexample (Critical C5)
    # vs. Polynomial-Desert Dichotomy (Multiplicatively Independent Pairs like (6, 12) and (2, 3))!
    burst_checks = 0
    # 1. ONE single x tested at the EXACT SAME COMMON HORIZON N across EVERY base d = a^s in B,
    #    with s_max * B_cnt bursts laid out across base-a [0, s_max * N) and a zero buffer before Stage j+1!
    #    Family 1: B = {2, 4, 8} at COMMON N = 240 (s_max = 3, L = 6, B_cnt = 4, W = 2, Stage j+1 at 768)
    #    Family 2: B = {3, 9}    at COMMON N = 160 (s_max = 2, L = 2, B_cnt = 4, W = 3, Stage j+1 at 350)
    common_horizon_specs = [
        (2, (1, 2, 3), 240, 4, 2, 6, 60, 24, 768),
        (3, (1, 2),    160, 4, 3, 2, 40, 16, 350),
    ]
    for a_root, powers, N_common, B_cnt, burst_w, L_lcm, delta_step, offset_0, next_st in common_horizon_specs:
        s_max = max(powers)
        H_a = []
        for q in range(s_max * B_cnt):
            p_q = q * delta_step + offset_0
            check(p_q % L_lcm == 0, "burst start is multiple of L")
            for t in range(burst_w):
                H_a.append(p_q + 2 * L_lcm * t)
        # Add simulated Stage j+1 starting strictly past s_max * N_common + zero buffer!
        for t in range(burst_w):
            H_a.append(next_st + 2 * L_lcm * t)
        x_cp = rational_from_binary_hits(a_root, H_a)
        for s_p in powers:
            d = ipow(a_root, s_p)
            # EXACT SAME HORIZON N_common in EVERY base d = a^s!
            digs = digits_from_fraction(d, x_cp, N_common)
            bare_ch = sum(1 for i in range(N_common - 1) if digs[i] != digs[i + 1])
            check(bare_ch == 2 * s_p * B_cnt * burst_w, "common-horizon single x has exact 2*s*B*W bare changes at SAME N")
            # Changes are globally spread across ALL s * B_cnt equal subintervals of [0, N_common)!
            num_sub = s_p * B_cnt
            sub_len = N_common // num_sub
            for q in range(num_sub):
                lo_q = q * sub_len
                hi_q = (q + 1) * sub_len
                q_ch = sum(1 for i in range(lo_q, min(hi_q, N_common - 1)) if digs[i] != digs[i + 1])
                check(q_ch == 2 * burst_w, "common-horizon changes globally spread across EVERY subinterval at SAME N")
            # Exact grouped hit set inside [0, N_common) in base d (zero leakage from q >= s*B or Stage j+1!)
            H_d = [i for i in range(N_common) if digs[i] != 0]
            check(len(H_d) == s_p * B_cnt * burst_w, "exact hit count inside [0, N_common) with zero next-stage leakage")
            # Confirm zero buffer of at least 8 base-d digits past N_common before next nonzero digit!
            digs_buf = digits_from_fraction(d, x_cp, N_common + 8)
            check(all(digs_buf[i] == 0 for i in range(N_common, N_common + 8)), "all-zero buffer past N_common in base d")
            pts_d = orbit_points(d, x_cp, N_common)
            G_d = Fraction(N_common, 1) * (Fraction(1, 1) - exact_disc_sample(pts_d))
            for K in [2, 3, 4]:
                v_ub = s_p * B_cnt * K + 2 * L_lcm * B_cnt * burst_w
                check(volume_V(H_d, K) <= v_ub, "common-horizon volume <= s*B*K + 2*L*B*W")
                check(G_d <= fdiv(Fraction(N_common, 1), ipow(d, K)) + Fraction(v_ub, 1), "common-horizon G_d <= N d^{-K} + s*B*K + 2*L*B*W")
            burst_checks += 1

    # Reviewer C5 counterexample to the OLD unbuffered construction:
    # B = {2, 4}, N = 120: if Stage j+1 begins immediately at binary index N = 120 with 24 ones spaced by 4,
    # then base 4 at horizon N = 120 sees all 24 separated nonzeros in [60, 120), forcing large G_4(120)!
    H_old_fail = [120 + 4 * t for t in range(24)]
    x_old_fail = rational_from_binary_hits(2, H_old_fail)
    digs_4_fail = digits_from_fraction(4, x_old_fail, 120)
    nz_4_fail = [i for i in range(120) if digs_4_fail[i] != 0]
    check(len(nz_4_fail) == 24 and nz_4_fail[0] == 60, "C5 old-construction failure: base 4 sees 24 Stage-(j+1) hits inside [60, 120)")
    G4_fail = Fraction(120, 1) * (Fraction(1, 1) - exact_disc_sample(orbit_points(4, x_old_fail, 120)))
    check(G4_fail >= Fraction(24, 1), "C5 old-construction failure: G_4(120) >= 24 from unbuffered Stage j+1")
    burst_checks += 1

    # 2. Polynomial-Desert finite arithmetic check on multiplicatively independent (6, 12):
    #    Plant a SINGLE 2-adic late burst 2^{-s} (s = 32, 48, 64) so it terminates in BOTH base 6 and base 12;
    #    verify its base-6 active block spans linear width > 0.60 * s and triggers coincidence reflection
    #    (v_2(r_{12}) == s when oriented to base 12, or v_3(r_6) == 0 with active block width > s/2 in base 6)!
    for s_late in [32, 48, 64]:
        x_late = Fraction(1, ipow(2, s_late))
        # In base 6: 6^{s_late} * 2^{-s_late} = 3^{s_late} in Z, while start digit is floor(s_late * log 2 / log 6)
        digs_6 = digits_from_fraction(6, x_late, s_late + 2)
        first_nz_6 = min(i for i, dg in enumerate(digs_6) if dg != 0)
        last_nz_6 = max(i for i, dg in enumerate(digs_6) if dg != 0)
        active_span_6 = last_nz_6 - first_nz_6 + 1
        # Must exceed (1 - log 2 / log 6) * s_late - 2 > 0.55 * s_late (linear expansion, NOT a narrow burst!)
        check(100 * active_span_6 > 55 * s_late, "multiplicatively independent (6,12) expands late 2-adic burst linearly")
        ch_6 = sum(1 for i in range(first_nz_6, last_nz_6) if digs_6[i] != digs_6[i + 1])
        check(ch_6 >= active_span_6 // 2, "linearly expanded active block has dense digit changes")
        # Also verify exact valuation margin in Coincidence Reflection for (6, 12):
        # At true equal approximant r_6/(5*6^n) == r_12/(11*12^m) with n*log 6 >= m*log 12:
        # w_6(3) = log 3 / log 6 > 1/2 > log 3 / log 12 = w_12(3), and 1 - w_12(3)/w_6(3) = log 2 / log 12 > 1/4!
        ln2_l, ln2_h = log_int_bracket(2)
        ln3_l, ln3_h = log_int_bracket(3)
        ln6_l, ln6_h = ln2_l + ln3_l, ln2_h + ln3_h
        ln12_l, ln12_h = 2 * ln2_l + ln3_l, 2 * ln2_h + ln3_h
        check(fdiv(ln3_l, ln6_h) > Fraction(1, 2), "base-6 advantaged prime 3 has w_6(3) > 1/2 (rho_6 < 2)")
        check(fdiv(2 * ln2_l, ln12_h) > Fraction(1, 2), "base-12 advantaged prime 2 has w_12(2) > 1/2 (rho_12 < 2)")
        burst_checks += 1

    # 3. Track F Plug-In Block-Transfer Inequality:
    # If H meets B non-adjacent blocks of mesh L (gap >= L between selected hits in [L, N)),
    # then V_N(H; K) >= B * min(L, K) for every K >= 1!
    for B_blk, L_mesh in [(5, 4), (8, 6), (10, 5)]:
        H_blk = [L_mesh + 2 * j * L_mesh for j in range(B_blk)]
        for K in [1, 2, 4, 6, 10]:
            check(volume_V(H_blk, K) >= B_blk * (L_mesh if L_mesh < K else K), "Track F block-transfer inequality")
        burst_checks += 1

    # Part 2D: Direct Zero-External-Input Exact Finite-N Verification for BC-33, BC-45, BC-46
    #          WITH rigorous truncation-tail perturbation margin 2*N*b^{N - m_omit}/(b - 1) (Minor m5, Nit n6)!
    classical_checks = 0
    # BC-33: Theta_3(1/2) = 2 + sum_{k>=2} 2^{-(k^2 - 1)} in base 2 (exact truncated rational through k=13, N=144)
    # First omitted term is k=14, exponent m_omit = 14^2 - 1 = 195. Only in-horizon hits H_th passed to upper_Phi_bar!
    H_th = [k * k - 2 for k in range(2, 13)]  # orbit indices h = k^2 - 2 < 144 (k = 2..12)
    N_th = 144
    x_th = rational_from_binary_hits(2, H_th + [13 * 13 - 2])  # includes k = 13 (exponent 168)
    pts_th = orbit_points(2, x_th, N_th)
    D_th = exact_disc_sample(pts_th)
    G_th = Fraction(N_th, 1) * (Fraction(1, 1) - D_th)
    delta_th = fdiv(Fraction(2 * N_th, ipow(2, 195 - N_th)), 1)
    phi_th = capacity_Phi(H_th, N_th, 2, Fraction(1, 3))
    phib_th = upper_Phi_bar(H_th, N_th, 2)
    check(G_th - delta_th >= phi_th and G_th + delta_th <= phib_th, "BC-33 tail-certified exact multi-scale bracket at N=144")
    # Compare against asymptotic (1/2) * sqrt(144) * log2(144) ~ 6 * 7.17 = 43.0
    check(Fraction(38, 1) <= G_th - delta_th and G_th + delta_th <= Fraction(46, 1), "BC-33 G_2(144) tracks (1/2) sqrt(N) log2(N)")
    classical_checks += 2

    # BC-45: K_2 = sum_{j>=0} 2^{-2^j} in base 2 at N = 128 (truncated through j=8, exponent 256; first omitted m_omit = 512)
    H_k2 = [ipow(2, j) - 1 for j in range(0, 8)]  # 0, 1, 3, 7, 15, 31, 63, 127
    N_k2 = 128
    x_k2 = rational_from_binary_hits(2, H_k2 + [255])
    pts_k2 = orbit_points(2, x_k2, N_k2)
    D_k2 = exact_disc_sample(pts_k2)
    G_k2 = Fraction(N_k2, 1) * (Fraction(1, 1) - D_k2)
    delta_k2 = fdiv(Fraction(2 * N_k2, ipow(2, 512 - N_k2)), 1)
    # Note h=0,1 are adjacent; restrict tau=1/3 hits to j >= 2: H_k2_clean = [3, 7, 15, 31, 63, 127]
    H_k2_clean = [ipow(2, j) - 1 for j in range(2, 8)]
    for h in H_k2_clean:
        check(f_dist_int(pts_k2[h]) >= Fraction(1, 3), "BC-45 j>=2 hits have tau >= 1/3")
    phi_k2 = capacity_Phi(H_k2_clean, N_k2, 2, Fraction(1, 3))
    phib_k2 = upper_Phi_bar(H_k2, N_k2, 2)
    check(G_k2 - delta_k2 >= phi_k2 and G_k2 + delta_k2 <= phib_k2, "BC-45 tail-certified exact multi-scale bracket at N=128")
    classical_checks += 2

    # BC-46: L_10 = sum_{j>=1} 10^{-j!} in base 10 at N = 120 (truncated through j=5, exponent 120; first omitted m_omit = 720)
    H_l10 = [0, 1, 5, 23, 119]  # j! - 1 for j = 1, 2, 3, 4, 5
    N_l10 = 120
    x_l10 = rational_from_binary_hits(10, H_l10)
    pts_l10 = orbit_points(10, x_l10, N_l10)
    D_l10 = exact_disc_sample(pts_l10)
    G_l10 = Fraction(N_l10, 1) * (Fraction(1, 1) - D_l10)
    delta_l10 = fdiv(Fraction(2 * N_l10, ipow(10, 720 - N_l10)), 9)
    H_l10_clean = [5, 23, 119]  # j >= 3
    for h in H_l10_clean:
        check(f_dist_int(Fraction(9, 1) * pts_l10[h]) >= Fraction(1, 12), "BC-46 j>=3 hits have clearance >= 1/12")
    phi_l10 = capacity_Phi(H_l10_clean, N_l10, 10, Fraction(1, 12))
    phib_l10 = upper_Phi_bar(H_l10, N_l10, 10)
    check(G_l10 - delta_l10 >= phi_l10 and G_l10 + delta_l10 <= phib_l10, "BC-46 tail-certified exact multi-scale bracket at N=120")
    classical_checks += 2

    return cap_checks, harm_checks, burst_checks, classical_checks


# ---------------------------------------------------------------------------
# Audit 3 (Theorem 3): Complete Even-Base Static-vs-Dynamical Parity-Contrast
# Dichotomy (Base-2 Impossibility, Universal b>=6 Analytic 3-Function Contraction,
# Exact Rational 16-Knot b=4 Certificate at Pi=1/7, & Finite-Orbit Realization)
# ---------------------------------------------------------------------------

B4_Q = 500000
B4_L_INT = [
    [0, -3904, -7806, -11710, -15613, -13481, -11347, -9213, -7078, -35123, -307, -42928, -46830, -50733, -54635, -2168, 0],
    [0, -61138, -58052, -54966, 13661, -48791, 7901, -42614, -39525, -36436, -9497, 19446, 49127, 27853, 27133, -5205, 0],
    [0, 5211, 18473, -8504, -15615, 22236, 6379, 9072, -13592, -35140, -39048, -42957, -46865, -50774, -54683, -2168, 0],
    [0, -866, -72853, -67649, -62446, 12165, -52038, -4439, -4635, -36427, -31224, -26021, -20818, -15613, -10409, -5205, 0],
]
B4_U_INT = [
    [0, 1559, 3117, 3906, 6233, 7790, 9347, 10904, 12460, 11580, 3956, 14827, 15615, 11424, 7808, 3827, 0],
    [0, 5205, 10407, 14756, 13892, 21798, 30020, 35757, 29708, 44373, 40635, 52373, 55558, 44560, 29099, 14630, 0],
    [0, 12496, 24988, 36457, 41670, 31684, 21570, 10812, -4339, 6950, 9839, 12727, 12255, 11712, 7572, 3827, 0],
    [0, 5205, 10407, 14756, 13892, 14645, 13314, 11983, -2599, 8460, -2418, 6374, 5328, 3996, 2664, 1333, 0],
]


def exact_markov_depth_disc(b, p, P, depth):
    """Compute exact cylinder probabilities at depth and exact grid discrepancy on k / b^depth."""
    cur = list(p)
    for _ in range(depth - 1):
        nxt = []
        for idx, val in enumerate(cur):
            d = idx % b
            row = P[d]
            for r in range(b):
                nxt.append(val * row[r])
        cur = nxt
    N = len(cur)
    check(N == ipow(b, depth), "cylinder count")
    cdf = Fraction(0, 1)
    min_g = Fraction(0, 1)
    max_g = Fraction(0, 1)
    for k in range(N):
        cdf = cdf + cur[k]
        g_val = cdf - Fraction(k + 1, N)
        if g_val < min_g:
            min_g = g_val
        if g_val > max_g:
            max_g = g_val
    check(cdf == Fraction(1, 1), "total cylinder probability == 1")
    return min_g, max_g, max_g - min_g


def run_audit_3():
    # Part 3A: Base-2 universal dynamical excess (Pi_c(2) = 0):
    # Verify finite-N telescoping inequality at b = 2:
    # D_N(x; 2) - |Pi_N(x; 2)|/2 >= (|Pi_N(x; 2)| - 2^{-(K-1)} - 2*(K-1)/N) / (2*(K-1))
    b2_checks = 0
    b2_samples = [
        Fraction(1, 3), Fraction(1, 5), Fraction(1, 7), Fraction(3, 11),
        Fraction(5, 16), Fraction(11, 16), Fraction(1, 8), Fraction(7, 8),
        Fraction(2, 9), Fraction(5, 13), Fraction(13, 19), Fraction(4, 15),
    ]
    for x_v in b2_samples:
        for N_v in [16, 32]:
            pts = orbit_points(2, x_v, N_v)
            digs = digits_from_fraction(2, x_v, N_v)
            pi_n = Fraction(sum(1 if d == 0 else -1 for d in digs), N_v)
            abs_pi = f_abs(pi_n)
            D_N = exact_disc_sample(pts)
            lhs = D_N - fdiv(abs_pi, 2)
            for K in [2, 3, 4, 5]:
                rhs = fdiv(abs_pi - Fraction(1, ipow(2, K - 1)) - Fraction(2 * (K - 1), N_v), 2 * (K - 1))
                check(lhs >= rhs, "b=2 telescoping excess inequality")
                b2_checks += 1

    # Part 3B: Universal closed-form 1-step Markov family for ALL even bases b >= 6 and |Pi| <= 1/5
    # Verify exact 3-function analytic self-preserving contraction (cap = 5/9, gamma = 5/12)!
    cap = Fraction(5, 9)
    gamma = Fraction(5, 12)
    b6_plus_checks = 0
    for b in [6, 8, 10, 12, 16, 20, 30]:
        m = b // 2
        for Pi_frac in [Fraction(1, 10), Fraction(1, 6), Fraction(1, 5)]:
            D = fdiv(Pi_frac, b)
            C = fdiv(Pi_frac, Fraction(1, 1) + Pi_frac)
            Cp = fdiv(Pi_frac, Fraction(1, 1) - Pi_frac)
            p = [Fraction(1, b) + (D if (d % 2 == 0) else -D) for d in range(b)]
            P = [[Fraction(0, 1) for _ in range(b)] for _ in range(b)]
            for d in range(b):
                for r in range(m):
                    if d == 0 or d == b - 1:
                        P[d][2 * r] = Fraction(1, b)
                        P[d][2 * r + 1] = Fraction(1, b)
                    elif d % 2 == 0:
                        delta = C * Fraction(b - 2 * r - 1, b * (m - 1))
                        P[d][2 * r] = Fraction(1, b) + delta
                        P[d][2 * r + 1] = Fraction(1, b) - delta
                    else:
                        delta = Cp * Fraction(2 * r + 1, b * (m - 1))
                        P[d][2 * r] = Fraction(1, b) + delta
                        P[d][2 * r + 1] = Fraction(1, b) - delta
            # Positivity, stochasticity, contraction factor < 1, exact stationarity, exact parity!
            max_P = Fraction(0, 1)
            for d in range(b):
                check(sum(P[d]) == Fraction(1, 1), "row sum == 1")
                for j in range(b):
                    check(P[d][j] > 0, "strictly positive P_{d,j}")
                    if P[d][j] > max_P:
                        max_P = P[d][j]
            check(max_P < Fraction(1, 1), "strict contraction factor < 1")
            for j in range(b):
                st_j = sum(p[d] * P[d][j] for d in range(b))
                check(st_j == p[j], "exact stationarity p @ P == p")
            pi_act = sum(p[d] if (d % 2 == 0) else -p[d] for d in range(b))
            check(pi_act == Pi_frac, "exact parity contrast")

            def U_eval(d_i, s_v):
                if d_i == 0 or d_i == b - 1:
                    return gamma * f_min(C * (Fraction(1, 1) - s_v), Cp * s_v)
                if d_i % 2 == 0:
                    return f_min(C * (Fraction(1, 1) - s_v), cap * C)
                return f_min(Cp * s_v, cap * Cp)

            # Check global envelope U_d(s) <= C*(1-s) (even) and <= Cp*s (odd) at all breakpoints
            bp_base = [Fraction(0, 1), Fraction(1, 1) - cap, fdiv(Fraction(1, 1) - Pi_frac, 2), cap, Fraction(1, 1)]
            for d in range(b):
                for s_v in bp_base:
                    u_v = U_eval(d, s_v)
                    check(u_v >= 0, "U_d >= 0")
                    if d % 2 == 0:
                        check(u_v <= C * (Fraction(1, 1) - s_v), "global g <= D for even d")
                    else:
                        check(u_v <= Cp * s_v, "global g <= D for odd d")
            # Check exact self-preservation (T U)_d((j+s)/b) <= U_d((j+s)/b) at all breakpoints & preimages!
            for d in range(b):
                pref = [Fraction(0, 1)]
                for r in range(b):
                    pref.append(pref[-1] + P[d][r] - Fraction(1, b))
                for j in range(b):
                    pts_s = list(bp_base)
                    for bx in [Fraction(1, 1) - cap, fdiv(Fraction(1, 1) - Pi_frac, 2), cap]:
                        sv = Fraction(b, 1) * bx - Fraction(j, 1)
                        if Fraction(0, 1) < sv < Fraction(1, 1):
                            pts_s.append(sv)
                    for s_v in pts_s:
                        lhs = pref[j] + (P[d][j] - Fraction(1, b)) * s_v + P[d][j] * U_eval(j, s_v)
                        rhs = U_eval(d, fdiv(Fraction(j, 1) + s_v, b))
                        check(lhs >= 0, "lower cone preservation g_d >= 0")
                        check(lhs <= rhs, "exact upper envelope preservation (T U)_d <= U_d")
            b6_plus_checks += 1

    # Depth-4 exact cylinder CDF cross-check at b = 6, Pi = 1/5 (1296 cylinders!)
    b6 = 6
    Pi6 = Fraction(1, 5)
    D6 = fdiv(Pi6, b6)
    C6 = fdiv(Pi6, Fraction(1, 1) + Pi6)
    Cp6 = fdiv(Pi6, Fraction(1, 1) - Pi6)
    p6 = [Fraction(1, b6) + (D6 if (d % 2 == 0) else -D6) for d in range(b6)]
    P6 = [[Fraction(0, 1) for _ in range(b6)] for _ in range(b6)]
    for d in range(b6):
        for r in range(3):
            if d == 0 or d == 5:
                P6[d][2 * r] = Fraction(1, 6)
                P6[d][2 * r + 1] = Fraction(1, 6)
            elif d % 2 == 0:
                delta = C6 * Fraction(5 - 2 * r, 12)
                P6[d][2 * r] = Fraction(1, 6) + delta
                P6[d][2 * r + 1] = Fraction(1, 6) - delta
            else:
                delta = Cp6 * Fraction(2 * r + 1, 12)
                P6[d][2 * r] = Fraction(1, 6) + delta
                P6[d][2 * r + 1] = Fraction(1, 6) - delta
    mn6, mx6, sp6 = exact_markov_depth_disc(6, p6, P6, 4)
    check(mn6 == Fraction(0, 1) and mx6 == D6 and sp6 == D6, "b=6 depth-4 exact CDF attains D = Pi/6 = 1/30")

    # Part 3C: Exact rational 16-knot self-preserving contraction certificate for b = 4, Pi = 1/7 (D = 1/28)!
    D4 = Fraction(1, 28)
    A4_num = [[9, 7, 17, 3], [-3, -5, 5, -33], [33, -21, 21, 3], [-3, -17, -7, -9]]
    M4 = [[Fraction(1, 16) + D4 * Fraction(A4_num[d][j], 36) for j in range(4)] for d in range(4)]
    p4 = [sum(M4[d]) for d in range(4)]
    check(p4 == [Fraction(2, 7), Fraction(3, 14), Fraction(2, 7), Fraction(3, 14)], "b=4 exact stationary marginal")
    for j in range(4):
        check(sum(M4[d][j] for d in range(4)) == p4[j], "b=4 exact column sum")
    P4 = [[fdiv(M4[d][j], p4[d]) for j in range(4)] for d in range(4)]
    max_P4 = Fraction(0, 1)
    for d in range(4):
        check(sum(P4[d]) == Fraction(1, 1), "b=4 row sum == 1")
        for j in range(4):
            check(P4[d][j] > 0, "b=4 strictly positive P4")
            if P4[d][j] > max_P4:
                max_P4 = P4[d][j]
    check(max_P4 == Fraction(1, 3), "b=4 exact contraction factor == 1/3 < 1")

    # Major M5 check: GF-541 parity-symmetric Bernoulli law at b = 4, Pi = 1/3 has
    # exact F(1/5) - 1/5 = 8/85 > 4/45 = (16/15) * (Pi/4), confirming b^2/(b^2-1) is the small-bias limit!
    p_be = Fraction(1, 3)  # (1 + 1/3)/4
    p_bo = Fraction(1, 6)  # (1 - 1/3)/4
    # 1/5 = (0.030303...)_4 => F(1/5) = p_0*(p_0+p_1+p_2) / (1 - p_0*p_3) = (5/18) / (17/18) = 5/17
    F_bern_15 = fdiv(p_be * (p_be + p_bo + p_be), Fraction(1, 1) - p_be * p_bo)
    check(F_bern_15 == Fraction(5, 17), "Bernoulli(4, 1/3) exact F(1/5) = 5/17")
    check(F_bern_15 - Fraction(1, 5) == Fraction(8, 85), "Bernoulli(4, 1/3) exact F(1/5) - 1/5 = 8/85")
    check(Fraction(8, 85) > Fraction(16, 15) * Fraction(1, 12), "Bernoulli finite-bias strictly exceeds small-bias ratio 16/15")

    K4 = 16
    L4 = [[Fraction(B4_L_INT[d][k], B4_Q) for k in range(K4 + 1)] for d in range(4)]
    U4 = [[Fraction(B4_U_INT[d][k], B4_Q) for k in range(K4 + 1)] for d in range(4)]
    b4_cert_checks = 0
    zero_slacks = 0
    pos_slacks = 0
    min_pos_slack = Fraction(1, 1)
    for d in range(4):
        check(L4[d][0] == 0 and U4[d][0] == 0 and L4[d][K4] == 0 and U4[d][K4] == 0, "b=4 endpoints 0")
        for k in range(K4 + 1):
            sl = U4[d][k] - L4[d][k]
            check(sl >= 0, "b=4 L <= U")
            if sl == 0:
                zero_slacks += 1
            else:
                pos_slacks += 1
                if sl < min_pos_slack:
                    min_pos_slack = sl
            b4_cert_checks += 1
    pref_p4 = [Fraction(0, 1), D4, Fraction(0, 1), D4, Fraction(0, 1)]
    for j in range(4):
        for k in range(K4 + 1):
            s_v = Fraction(k, K4)
            base = pref_p4[j] + (D4 if (j % 2 == 0) else -D4) * s_v
            sl_u = D4 - (base + p4[j] * U4[j][k])
            sl_l = base + p4[j] * L4[j][k]
            check(sl_u >= 0, "b=4 global g <= 1/28")
            check(sl_l >= 0, "b=4 global g >= 0")
            for sl in (sl_u, sl_l):
                if sl == 0:
                    zero_slacks += 1
                else:
                    pos_slacks += 1
                    if sl < min_pos_slack:
                        min_pos_slack = sl
            b4_cert_checks += 2
    for d in range(4):
        pref_P4 = [Fraction(0, 1)]
        for r in range(4):
            pref_P4.append(pref_P4[-1] + P4[d][r] - Fraction(1, 4))
        for j in range(4):
            for k in range(K4 + 1):
                s_v = Fraction(k, K4)
                x_v = fdiv(Fraction(j, 1) + s_v, 4)
                xk = x_v * K4
                m_idx = f_floor(xk)
                if m_idx >= K4:
                    m_idx = K4 - 1
                w_v = xk - Fraction(m_idx, 1)
                base = pref_P4[j] + (P4[d][j] - Fraction(1, 4)) * s_v
                rhs_u = (Fraction(1, 1) - w_v) * U4[d][m_idx] + w_v * U4[d][m_idx + 1]
                rhs_l = (Fraction(1, 1) - w_v) * L4[d][m_idx] + w_v * L4[d][m_idx + 1]
                sl_u = rhs_u - (base + P4[d][j] * U4[j][k])
                sl_l = (base + P4[d][j] * L4[j][k]) - rhs_l
                check(sl_u >= 0, "b=4 upper self-preservation")
                check(sl_l >= 0, "b=4 lower self-preservation")
                for sl in (sl_u, sl_l):
                    if sl == 0:
                        zero_slacks += 1
                    else:
                        pos_slacks += 1
                        if sl < min_pos_slack:
                            min_pos_slack = sl
                b4_cert_checks += 2
    check(b4_cert_checks == 748 and zero_slacks == 36 and pos_slacks == 712, "b=4 exact 748 checks (36 zero, 712 positive)")
    check(min_pos_slack == Fraction(1, 6000000), "b=4 exact minimum positive slack == 1/6000000")

    # Independent depth-5 exact cylinder CDF cross-check for b=4, Pi=1/7 (1024 cylinders!)
    mn4, mx4, sp4 = exact_markov_depth_disc(4, p4, P4, 5)
    check(mn4 == Fraction(0, 1) and mx4 == D4 and sp4 == D4, "b=4 depth-5 exact CDF attains D = Pi/4 = 1/28")

    # Reflected measure (d -> 3 - d) check for negative Pi = -1/7:
    p4_ref = [p4[3 - d] for d in range(4)]
    P4_ref = [[P4[3 - d][3 - j] for j in range(4)] for d in range(4)]
    mn4_r, mx4_r, sp4_r = exact_markov_depth_disc(4, p4_ref, P4_ref, 5)
    check(mn4_r == -D4 and mx4_r == Fraction(0, 1) and sp4_r == D4, "b=4 reflected Pi=-1/7 attains D = 1/28")

    # Critical C6 check: base-4 interior mixture mu_{4, 1/14} = (1/2)*lambda + (1/2)*mu_{4, 1/7}
    # attains exact static equality D = 1/56 = Pi/4, yet is explicitly NON-Markov (and non-ergodic):
    # mu_mix([2, 2, 2]) = 345/17280 != 343/17280 = M_mix(2, 2)^2 / p_mix(2)!
    p_mix2 = fdiv(Fraction(1, 4) + p4[2], 2)
    m_mix22 = fdiv(Fraction(1, 16) + M4[2][2], 2)
    c3_mix222 = fdiv(Fraction(1, 64) + M4[2][2] * P4[2][2], 2)
    markov_222 = fdiv(m_mix22 * m_mix22, p_mix2)
    check(c3_mix222 == Fraction(345, 17280) and markov_222 == Fraction(343, 17280), "C6 interior mixture non-Markov exact witness at [2,2,2]")
    check(c3_mix222 != markov_222, "C6 interior mixture is strictly NOT 1-step Markov")
    # Also verify exact depth-5 CDF discrepancy of the mixture scales by t = 1/2 to D = 1/56:
    cur4 = list(p4)
    for _ in range(4):
        nxt4 = []
        for idx, val in enumerate(cur4):
            d_i = idx % 4
            for r_i in range(4):
                nxt4.append(val * P4[d_i][r_i])
        cur4 = nxt4
    cdf_mix = Fraction(0, 1)
    mn_mix = Fraction(0, 1)
    mx_mix = Fraction(0, 1)
    for k in range(1024):
        cdf_mix = cdf_mix + fdiv(Fraction(1, 1024) + cur4[k], 2)
        gv = cdf_mix - Fraction(k + 1, 1024)
        if gv < mn_mix:
            mn_mix = gv
        if gv > mx_mix:
            mx_mix = gv
    check(mn_mix == Fraction(0, 1) and mx_mix == Fraction(1, 56), "C6 interior mixture depth-5 CDF attains exact D = 1/56 = Pi/4")

    # Part 3D: Explicit finite-stage balanced Eulerian tours & quantitative multi-stage prefix check (Major M4)!
    # 1. Exact depth-2 Eulerian cycle at b = 4, Pi = 1/7 (Q_2 = 1008 edges)
    edge_cnt = [[int(M4[d][j] * 1008) for j in range(4)] for d in range(4)]
    for d in range(4):
        for j in range(4):
            check(Fraction(edge_cnt[d][j], 1008) == M4[d][j], "1008 * M4 exact integer matrix")
    adj = [[] for _ in range(4)]
    for d in range(4):
        for j in range(4):
            for _ in range(edge_cnt[d][j]):
                adj[d].append(j)
    stack = [0]
    tour = []
    while stack:
        v = stack[-1]
        if adj[v]:
            stack.append(adj[v].pop())
        else:
            tour.append(stack.pop())
    tour.reverse()
    cycle_digs = tour[:-1]  # length 1008 periodic word
    check(len(cycle_digs) == 1008, "Eulerian cycle length == 1008")
    pair_cnt = [[0] * 4 for _ in range(4)]
    for i in range(1008):
        pair_cnt[cycle_digs[i]][cycle_digs[(i + 1) % 1008]] += 1
    check(pair_cnt == edge_cnt, "Eulerian cycle realizes exact 1-step Markov matrix M4")
    pi_cyc = Fraction(sum(1 if (d % 2 == 0) else -1 for d in cycle_digs), 1008)
    check(pi_cyc == Fraction(1, 7), "Eulerian cycle has exact Pi = 1/7")

    # 2. Effective rational TV-Lipschitz + exact LCD depth-2 & depth-3 de Bruijn balance + multi-stage prefix check
    #    for b = 6, Pi = 1/5 (Major M4): NO rounding, NO floor, exact positive balanced integer counts!
    # Check Lipschitz TV bound ||nu^{(3)}(Pi_a) - nu^{(3)}(Pi_b)||_1 <= (1 + 3*(3-1)) * |Pi_a - Pi_b| = 7 * |Pi_a - Pi_b|
    def markov_b6_depth(Pi_v, depth):
        Dv = fdiv(Pi_v, 6)
        Cv = fdiv(Pi_v, Fraction(1, 1) + Pi_v)
        Cpv = fdiv(Pi_v, Fraction(1, 1) - Pi_v)
        pv = [Fraction(1, 6) + (Dv if (d % 2 == 0) else -Dv) for d in range(6)]
        Pv = [[Fraction(0, 1) for _ in range(6)] for _ in range(6)]
        for d in range(6):
            for r in range(3):
                if d == 0 or d == 5:
                    Pv[d][2 * r] = Fraction(1, 6)
                    Pv[d][2 * r + 1] = Fraction(1, 6)
                elif d % 2 == 0:
                    dl = Cv * Fraction(5 - 2 * r, 12)
                    Pv[d][2 * r] = Fraction(1, 6) + dl
                    Pv[d][2 * r + 1] = Fraction(1, 6) - dl
                else:
                    dl = Cpv * Fraction(2 * r + 1, 12)
                    Pv[d][2 * r] = Fraction(1, 6) + dl
                    Pv[d][2 * r + 1] = Fraction(1, 6) - dl
        cur_w = list(pv)
        for _ in range(depth - 1):
            nxt_w = []
            for idx, val in enumerate(cur_w):
                d_i = idx % 6
                for r_i in range(6):
                    nxt_w.append(val * Pv[d_i][r_i])
            cur_w = nxt_w
        return cur_w

    w6_d2_a = markov_b6_depth(Fraction(1, 5), 2)
    w6_d3_a = markov_b6_depth(Fraction(1, 5), 3)
    w6_d3_b = markov_b6_depth(Fraction(19, 100), 3)
    tv_3 = sum(f_abs(w6_d3_a[i] - w6_d3_b[i]) for i in range(216))
    check(tv_3 <= Fraction(7, 1) * Fraction(1, 100), "M4 exact depth-3 TV Lipschitz bound <= 7 * |Pi_a - Pi_b|")

    # Build exact LCD balanced Eulerian cyclic words W_2 (depth 2, Q_2 = 360) and W_3 (depth 3) for b = 6, Pi = 1/5
    def build_balanced_debruijn_word(b_v, probs, depth):
        Q = 1
        for pr in probs:
            check(pr > 0, "strictly positive rational cylinder weight")
            Q = ilcm(Q, pr.denominator)
        n_verts = ipow(b_v, depth - 1)
        adj_g = [[] for _ in range(n_verts)]
        indeg = [0] * n_verts
        outdeg = [0] * n_verts
        for idx, pr in enumerate(probs):
            cnt = int(pr * Q)
            check(cnt >= 1 and Fraction(cnt, Q) == pr, "exact positive integer cleared count")
            u_v = idx // b_v
            v_v = idx % n_verts
            outdeg[u_v] += cnt
            indeg[v_v] += cnt
            for _ in range(cnt):
                adj_g[u_v].append((v_v, idx % b_v))
        for v_i in range(n_verts):
            check(indeg[v_i] == outdeg[v_i] and indeg[v_i] >= b_v, "exact de Bruijn vertex balance & strong connectivity")
        # Hierholzer circuit collecting edge transition digits
        st_v = [0]
        st_e = [-1]
        ed_seq = []
        while st_v:
            v_c = st_v[-1]
            if adj_g[v_c]:
                nv, sym = adj_g[v_c].pop()
                st_v.append(nv)
                st_e.append(sym)
            else:
                st_v.pop()
                es = st_e.pop()
                if es != -1:
                    ed_seq.append(es)
        ed_seq.reverse()
        check(len(ed_seq) == Q, "Eulerian de Bruijn word exact length Q")
        return Q, ed_seq

    Q6_2, W6_2 = build_balanced_debruijn_word(6, w6_d2_a, 2)
    Q6_3, W6_3 = build_balanced_debruijn_word(6, w6_d3_a, 3)
    check(Q6_2 == 360, "b=6 Pi=1/5 depth-2 LCD == 360")
    # Verify cyclic depth-2 projection of W6_3 reproduces w6_d2_a EXACTLY!
    proj2 = [0] * 36
    for i in range(Q6_3):
        proj2[W6_3[i] * 6 + W6_3[(i + 1) % Q6_3]] += 1
    for idx in range(36):
        check(Fraction(proj2[idx], Q6_3) == w6_d2_a[idx], "M4 depth-3 Eulerian tour projects EXACTLY to depth-2 marginals")
    # Multi-stage prefix check across join W6_2^{R_2} + 0^2 + W6_3 (partial & complete copies)
    # Using lookahead R_2 so T_2 >= 2 * Q6_3 and testing prefixes inside Stage 3!
    R6_2 = 1 + (2 * Q6_3) // Q6_2
    stream_23 = (W6_2 * R6_2) + [0, 0] + W6_3
    T6_2 = R6_2 * Q6_2 + 2
    for offset in [1, 17, Q6_3 // 3, (2 * Q6_3) // 3, Q6_3]:
        N_cur = T6_2 + offset
        pref_digs = stream_23[:N_cur]
        pi_emp = Fraction(sum(1 if (d % 2 == 0) else -1 for d in pref_digs), N_cur)
        # Error per digit <= 2 for parity contrast, non-clean indices <= 2 + Q6_3
        err_bound = Fraction(2 * (2 + Q6_3), N_cur)
        check(f_abs(pi_emp - Fraction(1, 5)) <= err_bound, "M4 quantitative multi-stage prefix parity bound across join")

    return b2_checks, b6_plus_checks, b4_cert_checks, Q6_3


def main():
    nodes, neg_rej = run_audit_0()
    pi_lo, pi_hi = pi_bracket()
    el_fix, srot_c, psi_c, kex_c, real_c, wit_c = run_audit_1(pi_lo, pi_hi)
    cap_c, harm_c, burst_c, clas_c = run_audit_2()
    b2_c, b6_c, b4_c, q6_3 = run_audit_3()
    check(FAILURE_COUNT == 0, "nonzero failures")

    lines = [
        "PHASE 63 W1-W NEON ZERO-FLOAT VERIFIER: ALL AUDITS PASSED",
        "Audit 0 (AST): nodes=" + str(nodes) + " negatives_rejected=" + str(neg_rej) + " violations=0",
        "Audit 1 (Ellipse/Sharp-Psi/Witness/Named): ellipse=" + str(el_fix)
        + "(strict_rot=" + str(srot_c) + ") psi=" + str(psi_c) + " kex=" + str(kex_c)
        + " realize=" + str(real_c) + " witness_named=" + str(wit_c),
        "Audit 2 (MultiScale/TrackF/BC33-45-46): capacity=" + str(cap_c)
        + " harmonic=" + str(harm_c) + " bursts_desert=" + str(burst_c) + " classical=" + str(clas_c),
        "Audit 3 (EvenBase-StaticEq): b2_excess=" + str(b2_c)
        + " b6plus_analytic=" + str(b6_c) + " b4_16knot=" + str(b4_c)
        + " b4_euler_len=1008 b6_d3_len=" + str(q6_3),
        "TOTAL_EXACT_CHECKS=" + str(CHECK_COUNT) + " FAILURES=" + str(FAILURE_COUNT),
    ]
    out = "\n".join(lines) + "\n"
    sys.stdout.buffer.write(out.encode("ascii"))
    sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()
