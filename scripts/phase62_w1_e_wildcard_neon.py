"""Phase 62 Wave I — Lane W1-E (Protected Independent Wildcard · Neon) Zero-Float Verifier.

Pure stdlib {ast, fractions, pathlib, sys}; exact int/Fraction arithmetic only.
Zero math import, zero float, zero complex, zero float/complex literals,
zero ast.Div, zero ast.Pow, zero built-in pow, zero assert, zero eval/exec.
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


def f_sqrt_bracket(x, scale_bits=80):
    """Return exact rational bracket (lo, hi) with lo >= 0 and lo^2 <= x <= hi^2."""
    fx = x if isinstance(x, Fraction) else Fraction(x, 1)
    check(fx >= 0, "f_sqrt_bracket negative")
    if fx.numerator == 0:
        return Fraction(0, 1), Fraction(0, 1)
    S = 1 << scale_bits
    S2 = S * S
    # floor(sqrt(fx) * S) = isqrt((num * S^2) // den)
    num_scaled = (fx.numerator * S2) // fx.denominator
    k = isqrt_int(num_scaled)
    lo = Fraction(k, S)
    if lo * lo == fx:
        return lo, lo
    hi = Fraction(k + 1, S)
    check(lo * lo <= fx <= hi * hi, "f_sqrt_bracket invariant")
    return lo, hi


def iv_outward(lo, hi, scale_bits=60):
    """Sound outward rounding of interval [lo, hi] onto dyadic grid 2^{-scale_bits}."""
    S = 1 << scale_bits
    lo_r = Fraction(f_floor(lo * S), S)
    hi_r = Fraction(f_ceil(hi * S), S)
    check(lo_r <= lo and hi <= hi_r, "iv_outward soundness")
    return lo_r, hi_r


def log_ratio_bracket(r, terms=20):
    """Certified exact Fraction bracket (lo, hi) for ln(r) where r > 1 is a Fraction.

    Uses ln((1+t)/(1-t)) = 2 * sum_{k>=0} t^(2k+1)/(2k+1) with t = (r-1)/(r+1) in (0, 1).
    """
    fr = r if isinstance(r, Fraction) else Fraction(r, 1)
    check(fr > 1, "log_ratio_bracket requires r > 1")
    # Outward-bracket fr onto 64-bit dyadic grid if denominator is huge, preserving soundness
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
    check(lo < hi, "log_ratio_bracket positive width")
    return lo, hi


def log_int_bracket(n):
    """Certified high-precision Fraction bracket (lo, hi) for ln(n) for small n >= 2."""
    check(isinstance(n, int) and n >= 2, "log_int_bracket domain")
    # Factor n into primes or reduce by powers of 2 via small ratios for rapid convergence
    lo_2, hi_2 = log_ratio_bracket(Fraction(2, 1), terms=30)
    if n == 2:
        return lo_2, hi_2
    # Reduce n = 2^e * q with 1 <= q < 2
    e = n.bit_length() - 1
    p2 = 1 << e
    lo = Fraction(e, 1) * lo_2
    hi = Fraction(e, 1) * hi_2
    if n > p2:
        ql, qh = log_ratio_bracket(Fraction(n, p2), terms=28)
        lo = lo + ql
        hi = hi + qh
    return lo, hi


def log_frac_bracket(r):
    """Certified Fraction bracket for ln(r) where r > 1 is a Fraction."""
    fr = r if isinstance(r, Fraction) else Fraction(r, 1)
    check(fr > 1, "log_frac_bracket requires r > 1")
    if fr <= Fraction(2, 1):
        return log_ratio_bracket(fr, terms=28)
    # Factor out powers of 2 so remainder lies in [1, 2)
    e = 0
    cur = fr
    while cur >= Fraction(2, 1):
        cur = fdiv(cur, 2)
        e += 1
    lo_2, hi_2 = log_ratio_bracket(Fraction(2, 1), terms=30)
    lo = Fraction(e, 1) * lo_2
    hi = Fraction(e, 1) * hi_2
    if cur > Fraction(1, 1):
        ql, qh = log_ratio_bracket(cur, terms=28)
        lo = lo + ql
        hi = hi + qh
    return lo, hi


def arctan_inv_bracket(m, terms=24):
    """Certified Fraction bracket for arctan(1/m) via alternating Taylor series (m >= 2)."""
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
    """Exact Machin bracket for pi = 16*arctan(1/5) - 4*arctan(1/239)."""
    a5_lo, a5_hi = arctan_inv_bracket(5, terms=18)
    a239_lo, a239_hi = arctan_inv_bracket(239, terms=8)
    lo = Fraction(16, 1) * a5_lo - Fraction(4, 1) * a239_hi
    hi = Fraction(16, 1) * a5_hi - Fraction(4, 1) * a239_lo
    lo, hi = iv_outward(lo, hi, scale_bits=64)
    check(Fraction(31415926535, 10000000000) < lo < hi < Fraction(31415926536, 10000000000), "pi_bracket sanity")
    return lo, hi


def cos_sin_2pi_bracket(t_frac, pi_lo, pi_hi, terms=9):
    """Certified Fraction brackets ((c_lo, c_hi), (s_lo, s_hi)) for (cos(2*pi*t), sin(2*pi*t))."""
    r = f_fract(t_frac)
    # Reduce to [0, 1/4] using exact symmetries
    # Quadrant: 0:[0,1/4], 1:[1/4,1/2], 2:[1/2,3/4], 3:[3/4,1)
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
    # Now u in (0, 1/4), theta = 2*pi*u in (0, pi/2) where cos decreases and sin increases
    th_lo, th_hi = iv_outward(Fraction(2, 1) * pi_lo * u, Fraction(2, 1) * pi_hi * u, scale_bits=56)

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

    # cos decreasing on (0, pi/2): cos(th_hi) <= cos(theta) <= cos(th_lo)
    c_lo_raw, _ = _cos_pt(th_hi)
    _, c_hi_raw = _cos_pt(th_lo)
    # sin increasing on (0, pi/2): sin(th_lo) <= sin(theta) <= sin(th_hi)
    s_lo_raw, _ = _sin_pt(th_lo)
    _, s_hi_raw = _sin_pt(th_hi)
    c_lo, c_hi = (c_lo_raw, c_hi_raw) if csign == 1 else (-c_hi_raw, -c_lo_raw)
    s_lo, s_hi = (s_lo_raw, s_hi_raw) if ssign == 1 else (-s_hi_raw, -s_lo_raw)
    c_lo, c_hi = iv_outward(c_lo, c_hi, scale_bits=48)
    s_lo, s_hi = iv_outward(s_lo, s_hi, scale_bits=48)
    check(c_lo <= c_hi and s_lo <= s_hi, "cos_sin_2pi_bracket order")
    return (c_lo, c_hi), (s_lo, s_hi)


# ---------------------------------------------------------------------------
# Exact Finite-N Discrepancy D_N(pts) in O(N log N) + Circle-Arc Cross-Check
# ---------------------------------------------------------------------------

def exact_disc_sample(pts):
    """Exact extreme interval discrepancy D_N = sup_{0<=u<v<=1} |mu_N([u, v)) - (v - u)|."""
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
    """Independent O(U^2) circle-arc scan computing 1 - D_N = min_A (|A| + mu_N(A^c))."""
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
# Audit 0: Embedded Zero-Float / Pure-Exact AST Audit + Negative Controls
# ---------------------------------------------------------------------------

ALLOWED_IMPORTS = frozenset(["ast", "fractions", "pathlib", "sys"])
FORBIDDEN_NAMES = frozenset(["float", "complex", "pow", "eval", "exec", "compile", "__import__", "math", "cmath"])


def audit_source_ast(src_text):
    """Return list of violation strings for Python source text."""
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
    check(b"\r" not in raw_bytes, "script must be pure LF (no CR)")
    src_text = raw_bytes.decode("utf-8")
    nodes, violations = audit_source_ast(src_text)
    check(len(violations) == 0, "AST violations in self: " + str(violations))

    # 12 negative controls verifying every rule triggers cleanly
    neg_samples = [
        "import math\n",
        "from math import log\n",
        "x = 1.5\n",
        "x = 1j\n",
        "x = 3 / 4\n",
        "x = 2 ** 3\n",
        "x = pow(2, 3)\n",
        "assert True\n",
        "x = float(1)\n",
        "x = complex(1, 0)\n",
        "eval('1+1')\n",
        "exec('x=1')\n",
    ]
    rejected = 0
    for sample in neg_samples:
        _, v = audit_source_ast(sample)
        check(len(v) >= 1, "negative control must fail AST audit: " + repr(sample))
        rejected += 1
    return nodes, rejected, len(violations)


# ---------------------------------------------------------------------------
# Audit 1: Theorem 1 — Static Cyclic-TV Sharpness, Telescoping Parity Phase
#          Transition, Bernoulli Takagi Ratio & Markov Beat, Injective-Sentinel
#          Cantor Minimum (g-1)/(b-1)
# ---------------------------------------------------------------------------

def cyclic_tv(w):
    b = len(w)
    tot = Fraction(0, 1)
    for d in range(b):
        tot = tot + f_abs(w[(d + 1) % b] - w[d])
    return tot


def run_audit_1():
    # Cross-check O(N log N) exact_disc_sample against O(U^2) exact_gap_arc_scan
    for b, num, den, N in [
        (2, 1, 7, 15),
        (3, 2, 11, 20),
        (4, 5, 19, 18),
        (4, 3, 16, 12),
        (6, 7, 25, 16),
    ]:
        pts = orbit_points(b, Fraction(num, den), N)
        d1 = exact_disc_sample(pts)
        d2 = Fraction(1, 1) - exact_gap_arc_scan(pts)
        check(d1 == d2, "exact_disc_sample must match 1 - exact_gap_arc_scan")

    # 1A: Exact Static Cyclic-TV Sharpness across bases and diverse weights (including constant weight!)
    static_cases = 0
    weight_specs = [
        (2, [Fraction(1, 1), Fraction(-1, 1)]),
        (3, [Fraction(5, 1), Fraction(5, 1), Fraction(5, 1)]),
        (3, [Fraction(1, 1), Fraction(-1, 1), Fraction(0, 1)]),
        (3, [Fraction(0, 1), Fraction(1, 1), Fraction(0, 1)]),
        (4, [Fraction(1, 1), Fraction(-1, 1), Fraction(1, 1), Fraction(-1, 1)]),
        (4, [Fraction(1, 1), Fraction(0, 1), Fraction(1, 1), Fraction(0, 1)]),
        (4, [Fraction(3, 1), Fraction(-1, 1), Fraction(2, 1), Fraction(-4, 1)]),
        (5, [Fraction(2, 1), Fraction(-1, 1), Fraction(3, 1), Fraction(-2, 1), Fraction(-2, 1)]),
        (6, [Fraction(1, 1), Fraction(-1, 1), Fraction(1, 1), Fraction(-1, 1), Fraction(1, 1), Fraction(-1, 1)]),
        (8, [Fraction(1, 1), Fraction(-1, 1), Fraction(1, 1), Fraction(-1, 1),
             Fraction(1, 1), Fraction(-1, 1), Fraction(1, 1), Fraction(-1, 1)]),
        (10, [Fraction(1 if (d % 2) == 0 else -1, 1) for d in range(10)]),
    ]
    for b, w in weight_specs:
        wbar = fdiv(sum(w, Fraction(0, 1)), b)
        half_tv = fdiv(cyclic_tv(w), 2)
        # Test exact static optimizer for D = 1/(2b) and D = 1/b in both signs
        c = [w[k - 1] - w[k] for k in range(1, b)]
        P = sum((ck for ck in c if ck > 0), Fraction(0, 1))
        Q = sum((-ck for ck in c if ck < 0), Fraction(0, 1))
        check(f_max(P, Q) == half_tv, "max(P, Q) == half cyclic TV")
        for D in [Fraction(1, 2 * b), Fraction(1, b)]:
            for sign in [1, -1]:
                S = [Fraction(0, 1)] * (b + 1)
                if half_tv == 0:
                    # Constant-weight static sharpness case: cell probs (1/b + D, 1/b - D, 1/b, ..., 1/b)
                    S[1] = D
                elif P >= Q:
                    for k in range(1, b):
                        S[k] = (Fraction(sign, 1) * D) if c[k - 1] > 0 else Fraction(0, 1)
                else:
                    for k in range(1, b):
                        S[k] = (Fraction(-sign, 1) * D) if c[k - 1] < 0 else Fraction(0, 1)
                freqs = [Fraction(1, b) + S[d + 1] - S[d] for d in range(b)]
                check(all(fd >= 0 for fd in freqs), "static optimizer nonneg")
                check(sum(freqs, Fraction(0, 1)) == Fraction(1, 1), "static optimizer sum 1")
                check(max(S) - min(S) == D, "static optimizer attains exact discrepancy D")
                contrast = sum((w[d] - wbar) * freqs[d] for d in range(b))
                check(contrast == Fraction(sign, 1) * half_tv * D, "exact static attainment both signs")
                static_cases += 1
        # Test inequality on real orbits
        for num in range(1, 12):
            pts = orbit_points(b, Fraction(num, 37), 24)
            DN = exact_disc_sample(pts)
            digs = [f_floor(p * b) for p in pts]
            delta = fdiv(sum((w[d] - wbar for d in digs), Fraction(0, 1)), len(digs))
            check(f_abs(delta) <= half_tv * DN, "Theorem 1A orbit inequality")
            static_cases += 1

    # 1B: Exact Finite-N Telescoping Parity-Contrast Bound (both Pi >= 0 and Pi < 0, incl. b-adic rationals!)
    tele_cases = 0
    for b in [4, 6, 8]:
        samples = [
            Fraction(1, 5), Fraction(2, 7), Fraction(1, 3), Fraction(2, 3),
            Fraction(1, 6), Fraction(5, 6), Fraction(3, 16), Fraction(13, 16),
            Fraction(1, b * b), Fraction(b - 1, b), Fraction(1, b + 1), Fraction(b, b + 1),
            Fraction(7, 29), Fraction(11, 31), Fraction(17, 35), Fraction(2, 15),
            Fraction(13, 15), Fraction(0, 1), Fraction(1, 4), Fraction(3, 4),
        ]
        for x in samples:
            for N in [8, 15, 24]:
                pts = orbit_points(b, x, N)
                DN = exact_disc_sample(pts)
                digs = [f_floor(p * b) for p in pts]
                pi_sum = 0
                for d in digs:
                    pi_sum += 1 if (d & 1) == 0 else -1
                PiN = Fraction(pi_sum, N)
                abs_Pi = f_abs(PiN)
                check(DN >= fdiv(abs_Pi, b), "static parity bound")
                for K in [2, 3, 4, 5]:
                    rhs_num = (
                        abs_Pi
                        - Fraction(b - 2, 2 * (b - 1))
                        - Fraction(b, 2 * (b - 1) * ipow(b, K - 1))
                        - Fraction(b * (K - 1), N)
                    )
                    rhs = fdiv(rhs_num, Fraction(b * ((b * K) // 2 - 1), 1))
                    check(DN - fdiv(abs_Pi, b) >= rhs, "Theorem 1B finite-N telescoping bound")
                    tele_cases += 1

    # 1B(ii): Exact Bernoulli closed form at t = 1/(b+1) + Takagi ratio b^2/(b^2-1) + Markov beat at b=4
    bernoulli_cases = 0
    for b in [4, 6, 8, 10]:
        for Pi in [Fraction(1, 10), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(3, 4), Fraction(1, 1)]:
            # Solve u = ((1+Pi)/b)*v, v = (b-1+Pi)/b + ((1-Pi)/b)*u
            p_even = fdiv(Fraction(1, 1) + Pi, b)
            p_odd = fdiv(Fraction(1, 1) - Pi, b)
            u = fdiv((Fraction(1, 1) + Pi) * (Fraction(b - 1, 1) + Pi), Fraction(b * b - 1, 1) + Pi * Pi)
            v = Fraction(1, 1) - p_odd + p_odd * u
            check(u == p_even * v, "Bernoulli fixed-point u == p_even * v")
            g_val = u - Fraction(1, b + 1)
            formula = fdiv(
                Fraction(b, 1) * Pi * (Fraction(b + 1, 1) + Pi),
                Fraction(b + 1, 1) * (Fraction(b * b - 1, 1) + Pi * Pi),
            )
            check(g_val == formula, "Bernoulli exact closed-form at 1/(b+1)")
            # Verify strictly above static Pi/b for all Pi in (0, 1]
            check(g_val > fdiv(Pi, b), "Bernoulli strictly beats static Pi/b at 1/(b+1)")
            bernoulli_cases += 1

    # Exact 1-step Markov matrix at b=4, Pi=1/3 beating Bernoulli's 16/15 ratio!
    # Joint probabilities M * 48: [[7,1,5,3],[1,4,3,0],[7,1,5,3],[1,2,3,2]]
    M_counts = [
        [7, 1, 5, 3],
        [1, 4, 3, 0],
        [7, 1, 5, 3],
        [1, 2, 3, 2],
    ]
    row_sums = [sum(row) for row in M_counts]
    col_sums = [sum(M_counts[i][j] for i in range(4)) for j in range(4)]
    check(row_sums == [16, 8, 16, 8] and col_sums == [16, 8, 16, 8], "Markov stationarity exact")
    pi_vec = [Fraction(s, 48) for s in row_sums]
    P_mat = [[Fraction(M_counts[i][j], row_sums[i]) for j in range(4)] for i in range(4)]
    # Check exact parity Pi = 1/3
    check(pi_vec[0] - pi_vec[1] + pi_vec[2] - pi_vec[3] == Fraction(1, 3), "Markov Pi == 1/3")
    # Compute exact F_d on 4^4 = 256 grid (4*256 = 1024 total points) + rigorous contraction error <= 1/4^4!
    # Wait: for a 1-step Markov chain, max_j sum_d? No, on each subinterval of length 4^{-5}, F increases by at most
    # max cylinder prob at depth 5, so grid oscillation + max_cylinder_prob bounds true supremum rigorously!
    F_cond = [[Fraction(0, 1), Fraction(1, 1)] for _ in range(4)]
    for _ in range(4):
        L = len(F_cond[0]) - 1
        F_new = [[Fraction(0, 1)] * (4 * L + 1) for _ in range(4)]
        for d in range(4):
            acc = Fraction(0, 1)
            for j in range(4):
                p_dj = P_mat[d][j]
                for idx in range(L + 1):
                    F_new[d][j * L + idx] = acc + p_dj * F_cond[j][idx]
                acc = acc + p_dj
        F_cond = F_new
    L = len(F_cond[0]) - 1
    M_grid = 4 * L  # 1024
    F_tot = [Fraction(0, 1)] * (M_grid + 1)
    acc = Fraction(0, 1)
    for d in range(4):
        for idx in range(L + 1):
            F_tot[d * L + idx] = acc + pi_vec[d] * F_cond[d][idx]
        acc = acc + pi_vec[d]
    # Rigorous interval-enclosure bound on true sup_{t in [0,1]} (F(t)-t) - inf_{t in [0,1]} (F(t)-t):
    # On each cell [i/M_grid, (i+1)/M_grid]:
    #   F(t) - t <= F((i+1)/M_grid) - i/M_grid = g(i+1) + 1/M_grid
    #   F(t) - t >= F(i/M_grid) - (i+1)/M_grid = g(i) - 1/M_grid
    # Wait: even tighter! Since F is nondecreasing and t increases by 1/M_grid across the cell:
    #   max on cell <= F((i+1)/M_grid) - i/M_grid
    #   min on cell >= F(i/M_grid) - (i+1)/M_grid
    max_g_ub = Fraction(-1, 1)
    min_g_lb = Fraction(1, 1)
    for i in range(M_grid):
        hi_cell = F_tot[i + 1] - Fraction(i, M_grid)
        lo_cell = F_tot[i] - Fraction(i + 1, M_grid)
        if hi_cell > max_g_ub:
            max_g_ub = hi_cell
        if lo_cell < min_g_lb:
            min_g_lb = lo_cell
    D_markov_ub = max_g_ub - min_g_lb
    # Bernoulli at Pi=1/3 has lower bound from 1/(b+1): 4*(1/3)*(5+1/3)/(5*(15+1/9)) = (64/9)/(680/9) = 8/85 > 0.0941
    D_bern_lb = fdiv(
        Fraction(4, 1) * Fraction(1, 3) * (Fraction(5, 1) + Fraction(1, 3)),
        Fraction(5, 1) * (Fraction(15, 1) + Fraction(1, 9)),
    )
    check(D_bern_lb == Fraction(8, 85), "Bernoulli exact lb at b=4, Pi=1/3 is 8/85")
    # Even against the smaller asymptotic Takagi value (16/15)*(1/12) = 4/45 = 0.08888...
    check(D_markov_ub < Fraction(4, 45), "Markov certified upper bound strictly beats Bernoulli Takagi 4/45")
    check(D_markov_ub < Fraction(88, 1000), "Markov certified upper bound < 0.088")

    # 1C: Universal Injective-Sentinel Interior-Gap Law + Exact Minimum Cantor Discrepancy (g-1)/(b-1)
    sentinel_cases = 0
    subset_specs = [
        (3, [0, 2]),
        (4, [0, 2]),
        (4, [1, 3]),
        (4, [0, 3]),
        (5, [0, 2, 4]),
        (6, [0, 2, 4]),
        (6, [1, 3, 5]),
        (6, [0, 3]),
        (6, [1, 4]),
        (8, [0, 2, 4, 6]),
        (8, [0, 4]),
        (9, [0, 3, 6]),
        (9, [1, 4, 7]),
        (10, [0, 2, 4, 6, 8]),
        (10, [0, 5]),
        (12, [0, 4, 8]),
        (12, [1, 5, 9]),
    ]
    for b, S in subset_specs:
        m_min = min(S)
        M_max = max(S)
        for idx_s in range(len(S) - 1):
            s0 = S[idx_s]
            s1 = S[idx_s + 1]
            if s1 - s0 < 2:
                continue
            gap_lo = Fraction(s0, b) + Fraction(M_max, b * (b - 1))
            gap_hi = Fraction(s1, b) + Fraction(m_min, b * (b - 1))
            gap_len = gap_hi - gap_lo
            check(gap_len == Fraction((b - 1) * (s1 - s0) - (M_max - m_min), b * (b - 1)), "gap_len exact formula")
            active_E = set([d for d in range(b) if d < m_min or (s0 < d < s1) or d > M_max])
            for num, den in [(1, 7), (2, 13), (5, 19), (1, b - 1), (M_max, b - 1), (s0 * (b - 1) + M_max, b * (b - 1))]:
                N = 20
                pts = orbit_points(b, Fraction(num, den), N)
                digs = [f_floor(p * b) for p in pts]
                visits = sum(1 for p in pts if gap_lo < p < gap_hi)
                e_hits = sum(1 for d in digs if d in active_E)
                check(visits <= e_hits + 1, "Theorem 1C exact injective-sentinel count bound")
                DN = exact_disc_sample(pts)
                check(DN >= gap_len - Fraction(e_hits, N) - Fraction(1, N), "Theorem 1C discrepancy bound")
                sentinel_cases += 1

    # Exact Cantor measure contraction verification for composite bases b = k * g, S = {a + j*g}
    cantor_exact = 0
    for k, g in [(2, 2), (2, 3), (3, 2), (2, 4), (4, 2), (3, 3), (2, 5), (5, 2), (3, 4), (4, 3)]:
        b = k * g
        for a in range(g):
            # Verify exact F_S on level-3 grid satisfies -a/(b-1) <= F_S(t) - t <= (g-1-a)/(b-1)
            # and attains exact endpoints at m/(b-1) and M/(b-1)
            # Compute level-2 exact CDF on b^2 + 1 grid
            F = [Fraction(0, 1), Fraction(1, 1)]
            for _ in range(2):
                L0 = len(F) - 1
                F_nxt = [Fraction(0, 1)] * (b * L0 + 1)
                acc = Fraction(0, 1)
                for d in range(b):
                    if d >= a and ((d - a) % g) == 0:
                        for j in range(L0 + 1):
                            F_nxt[d * L0 + j] = acc + Fraction(1, k) * F[j]
                        acc = acc + Fraction(1, k)
                    else:
                        for j in range(L0 + 1):
                            F_nxt[d * L0 + j] = acc
                F = F_nxt
            M0 = len(F) - 1
            lo_bnd = Fraction(-a, b - 1)
            hi_bnd = Fraction(g - 1 - a, b - 1)
            for j in range(M0 + 1):
                gv = F[j] - Fraction(j, M0)
                check(lo_bnd <= gv <= hi_bnd, "Cantor self-similar CDF exact bounds")
            check(hi_bnd - lo_bnd == Fraction(g - 1, b - 1), "exact minimum discrepancy (g-1)/(b-1)")
            check(Fraction(g - 1, b - 1) > Fraction(g - 1, b), "strictly beats static (g-1)/b")
            cantor_exact += 1

    # Positive-frequency witness beating static bounds in base 6:
    # f(0) = f(2) = f(4) = 97/300, f(1) = f(3) = f(5) = 1/100 (all six digits specified!)
    f_even_each = Fraction(97, 300)
    f_odd_each = Fraction(1, 100)
    check(Fraction(3, 1) * f_even_each + Fraction(3, 1) * f_odd_each == Fraction(1, 1), "base-6 control probs sum to 1")
    static_single = f_max(f_even_each - Fraction(1, 6), Fraction(1, 6) - f_odd_each)
    static_parity = fdiv(Fraction(3, 1) * (f_even_each - f_odd_each), 6)
    check(static_single == Fraction(47, 300) and static_parity == Fraction(47, 300), "base-6 static bounds equal 47/300")
    dyn_gap = Fraction(1, 5) - f_odd_each - f_odd_each
    check(dyn_gap == Fraction(18, 100) and dyn_gap > static_single and dyn_gap > static_parity,
          "Theorem 1C beats static even when all digits positive")

    return static_cases, tele_cases, bernoulli_cases, sentinel_cases, cantor_exact


# ---------------------------------------------------------------------------
# Audit 2: Theorem 2 — Grouped-Base b^k Sharp Word-Frequency Envelope &
#          Exact K_b -> b^k Fixed-Point Dichotomy + Classical Finite Prefixes
# ---------------------------------------------------------------------------

def U_straddle_sum(b, L):
    """Exact sum_{p=1}^{L-1} b^{-max(p, L-p)}."""
    acc = Fraction(0, 1)
    for p in range(1, L):
        m = p if p >= (L - p) else (L - p)
        acc = acc + Fraction(1, ipow(b, m))
    return acc


def U_straddle_closed(b, L):
    if L == 1:
        return Fraction(0, 1)
    if (L & 1) == 0:
        m = L // 2
        return fdiv(
            Fraction(b + 1, ipow(b, m)) - Fraction(2, ipow(b, 2 * m - 1)),
            b - 1,
        )
    m = L // 2
    return fdiv(
        Fraction(2, ipow(b, m)) - Fraction(2, ipow(b, 2 * m)),
        b - 1,
    )


def int_to_base_block(D, b, k):
    out = [0] * k
    x = D
    for i in range(k - 1, -1, -1):
        out[i] = x % b
        x //= b
    return out


def leading_zeros(blk):
    c = 0
    for d in blk:
        if d == 0:
            c += 1
        else:
            break
    return c


def trailing_zeros(blk):
    c = 0
    for d in reversed(blk):
        if d == 0:
            c += 1
        else:
            break
    return c


def cycles_of_perm(perm):
    n = len(perm)
    seen = [False] * n
    cycles = []
    for i in range(n):
        if not seen[i]:
            cyc = []
            cur = i
            while not seen[cur]:
                seen[cur] = True
                cyc.append(cur)
                cur = perm[cur]
            cycles.append(cyc)
    return cycles


def run_audit_2():
    # 2A(i): Verify closed-form U(b, L) across b=2..5, L=1..8
    u_checks = 0
    for b in [2, 3, 4, 5]:
        for L in range(1, 9):
            check(U_straddle_sum(b, L) == U_straddle_closed(b, L), "U(b, L) exact closed form")
            u_checks += 1

    # 2A(ii): Verify exact sharpness cycles attaining BOTH sharp lower and upper bounds simultaneously
    # for all 2 <= L <= k across (b, k) in {(2,2), (2,3), (2,4), (3,2), (3,3), (4,2)}!
    envelope_checks = 0
    for b, k in [(2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (4, 2)]:
        B = ipow(b, k)
        blocks = [int_to_base_block(D, b, k) for D in range(B)]
        # Build upper-endpoint bijection pi_plus: A_t -> B_t for each t=0..k
        A_cls = [[] for _ in range(k + 1)]
        B_cls = [[] for _ in range(k + 1)]
        for D in range(B):
            A_cls[trailing_zeros(blocks[D])].append(D)
            B_cls[leading_zeros(blocks[D])].append(D)
        pi_plus = [0] * B
        for t in range(k + 1):
            check(len(A_cls[t]) == len(B_cls[t]), "A_t and B_t equal cardinality")
            for u, v in zip(A_cls[t], B_cls[t]):
                pi_plus[u] = v
        # Verify pi_plus is a bijection
        check(sorted(pi_plus) == list(range(B)), "pi_plus bijection")
        # In the exact cycle decomposition of pi_plus, count exact 0^L occurrences over all cyclic transitions
        # (equivalently over one full cycle-union of total length B blocks = B*k base-b digits):
        for L in range(1, k + 1):
            occ_upper = 0
            for D in range(B):
                pair_digs = blocks[D] + blocks[pi_plus[D]]
                for r in range(k):
                    if all(pair_digs[r + j] == 0 for j in range(L)):
                        occ_upper += 1
            freq_upper = Fraction(occ_upper, B * k)
            expected_upper = fdiv(Fraction(k - L + 1, ipow(b, L)) + U_straddle_closed(b, L), k)
            check(freq_upper == expected_upper, "exact upper endpoint attainment for 0^L")
            envelope_checks += 1

        # Build lower-endpoint bijection pi_minus: map A_{>=1} into B_0 (blocks not starting with 0)
        A_pos = [D for D in range(B) if trailing_zeros(blocks[D]) >= 1]
        A_zero = [D for D in range(B) if trailing_zeros(blocks[D]) == 0]
        B_zero = [D for D in range(B) if leading_zeros(blocks[D]) == 0]
        B_pos = [D for D in range(B) if leading_zeros(blocks[D]) >= 1]
        check(len(A_pos) <= len(B_zero), "b >= 2 ensures |A_{>=1}| <= |B_0|")
        pi_minus = [0] * B
        for u, v in zip(A_pos, B_zero[:len(A_pos)]):
            pi_minus[u] = v
        rem_targets = B_zero[len(A_pos):] + B_pos
        for u, v in zip(A_zero, rem_targets):
            pi_minus[u] = v
        check(sorted(pi_minus) == list(range(B)), "pi_minus bijection")
        for L in range(2, k + 1):
            occ_lower = 0
            for D in range(B):
                pair_digs = blocks[D] + blocks[pi_minus[D]]
                for r in range(k):
                    if all(pair_digs[r + j] == 0 for j in range(L)):
                        occ_lower += 1
            freq_lower = Fraction(occ_lower, B * k)
            expected_lower = Fraction(k - L + 1, k * ipow(b, L))
            check(freq_lower == expected_lower, "exact lower endpoint attainment for 0^L")
            envelope_checks += 1

    # 2A(iii): Verify exact finite-N two-sided inequality on arbitrary orbits (non-simply-normal!)
    for b, k in [(2, 2), (2, 3), (3, 2)]:
        B = ipow(b, k)
        for num, den in [(1, 7), (3, 17), (5, 29), (11, 41)]:
            N = 20
            x = Fraction(num, den)
            digs_b = digits_from_fraction(b, x, k * N + k)
            digs_B = digits_from_fraction(B, x, N)
            # Compute exact eps_N
            eps_N = Fraction(0, 1)
            for D in range(B):
                cD = sum(1 for d in digs_B if d == D)
                err = f_abs(Fraction(cD, N) - Fraction(1, B))
                if err > eps_N:
                    eps_N = err
            for L in range(1, k + 1):
                # Test word w = 0^L and w = 1^L
                for dig in [0, 1]:
                    occ = 0
                    for i in range(k * N):
                        if all(digs_b[i + j] == dig for j in range(L)):
                            occ += 1
                    f_w = Fraction(occ, k * N)
                    lo_bnd = fdiv(Fraction(k - L + 1, 1) * (Fraction(1, ipow(b, L)) - Fraction(ipow(b, k - L), 1) * eps_N), k)
                    strad_eps_coeff = sum(
                        (ipow(b, k - (p if p >= (L - p) else (L - p))) for p in range(1, L)),
                        0,
                    )
                    hi_bnd = (
                        Fraction(k - L + 1, k * ipow(b, L))
                        + fdiv(U_straddle_closed(b, L), k)
                        + Fraction(L - 1, k * N)
                        + fdiv(Fraction((k - L + 1) * ipow(b, k - L) + strad_eps_coeff, 1) * eps_N, k)
                    )
                    check(lo_bnd <= f_w <= hi_bnd, "Theorem 2A exact finite-N two-sided envelope")
                    envelope_checks += 1

    # 2B: Exact K_b -> b^k Fixed-Point Dichotomy (p=0 boundary vs p=r/(b-1) interior)
    # 27 threshold fixtures (15 boundary + 12 interior) plus 3 Euler finite-prefix checks below.
    kb_fixtures = 0
    for b, k in [(2, 2), (2, 3), (3, 2), (4, 2), (5, 2)]:
        B = ipow(b, k)
        # Boundary fixed point p = 0: sparse witnesses approaching 0 from above, from below (near 1),
        # and alternating on BOTH sides of 0 mod 1 via 1/(b^M + 1)!
        # Choose N and M so g_{kN} < (b-1)/b^{k+1} is strictly certified (zero silent skips!).
        N_b = 140
        M_alt = (k * N_b) // 2 + 15
        for x in [
            Fraction(1, ipow(b, k * N_b + 12)),
            Fraction(1, 1) - Fraction(1, ipow(b, k * N_b + 12)),
            Fraction(1, ipow(b, M_alt) + 1),
        ]:
            pts_b = orbit_points(b, x, k * N_b)
            g_kN = Fraction(1, 1) - exact_disc_sample(pts_b)
            check(g_kN < Fraction(b - 1, ipow(b, k + 1)), "Theorem 2B(1) threshold certified")
            digs_b = [f_floor(p * b) for p in pts_b]
            digs_B = digits_from_fraction(B, x, N_b)
            f_int = Fraction(sum(1 for d in digs_B if 1 <= d <= B - 2), N_b)
            check(f_int <= Fraction(k, 1) * g_kN, "Theorem 2B(1) interior digit bound")
            f0_B = Fraction(sum(1 for d in digs_B if d == 0), N_b)
            f0_b = Fraction(sum(1 for d in digs_b if d == 0), k * N_b)
            fmax_B = Fraction(sum(1 for d in digs_B if d == B - 1), N_b)
            fmax_b = Fraction(sum(1 for d in digs_b if d == b - 1), k * N_b)
            check(f_abs(f0_B - f0_b) <= Fraction(k, 1) * g_kN, "Theorem 2B(1) f(0) transfer")
            check(f_abs(fmax_B - fmax_b) <= Fraction(k, 1) * g_kN, "Theorem 2B(1) f(max) transfer")
            if (b & 1) == 0:
                pi_B = Fraction(sum(1 if (d & 1) == 0 else -1 for d in digs_B), N_b)
                check(f_abs(pi_B - (f0_b - fmax_b)) <= Fraction(2 * k, 1) * g_kN, "Theorem 2B(1) parity transfer")
            kb_fixtures += 1
        # Interior fixed point p = r/(b-1) for 1 <= r <= b-2 (approaching from above AND from below!)
        N_i = 40
        for r in range(1, b - 1):
            Dr = r * ((B - 1) // (b - 1))
            for sgn in [1, -1]:
                x_int = Fraction(r, b - 1) + Fraction(sgn, ipow(b, k * N_i + 12))
                pts_b = orbit_points(b, x_int, k * N_i)
                g_kN = Fraction(1, 1) - exact_disc_sample(pts_b)
                check(g_kN < Fraction(1, ipow(b, k + 1)), "Theorem 2B(2) threshold certified")
                digs_B = digits_from_fraction(B, x_int, N_i)
                f_Dr = Fraction(sum(1 for d in digs_B if d == Dr), N_i)
                check(f_Dr >= Fraction(1, 1) - Fraction(k, 1) * g_kN, "Theorem 2B(2) interior fixed point collapse")
                kb_fixtures += 1
    check(kb_fixtures == 27, "27 strict-threshold dichotomy fixtures")

    # Finite certificate measurements on BC-27 (E_2), BC-29 (E_2^2), BC-30 (E_2^3) in base 4
    # Compute exact first 120 binary bits (= 60 base-4 digits) of E_2, E_2^2, E_2^3
    # via Euler's pentagonal series E_2 = sum_{m in Z} (-1)^m 2^{-m(3m-1)/2} (inherited external identity).
    P_BITS = 180
    SCALE = 1 << P_BITS
    e2_num = 0
    for m in range(-12, 13):
        exp = (m * (3 * m - 1)) // 2
        if exp <= P_BITS:
            term = 1 << (P_BITS - exp)
            if (m & 1) == 0:
                e2_num += term
            else:
                e2_num -= term
    # Rigorous tail bound on |E_2 - e2_num / 2^180|:
    # Included exponents cover all m with m(3m-1)/2 <= 180 (up to m=11 -> 176, m=-10 -> 155).
    # First omitted pentagonal exponent is 187 (from m=-11), followed by 210 (m=12), 222 (m=-12), 247 (m=13), ...
    # Since the omitted exponents are strictly increasing with minimum 187, total omitted unsigned mass is
    # < 2 * 2^{-187} = 2^{-186} < 2^{-180}, so [e2_num - 1, e2_num + 1] / 2^180 rigorously encloses E_2!
    check(((-11) * (3 * (-11) - 1)) // 2 == 187 and ((11) * (3 * 11 - 1)) // 2 == 176, "first omitted pentagonal exponent is 187")
    e2_lo = Fraction(e2_num - 1, SCALE)
    e2_hi = Fraction(e2_num + 1, SCALE)
    classical_euler = []
    euler_prefix_checks = 0
    for name, power in [("E2", 1), ("E2^2", 2), ("E2^3", 3)]:
        v_lo = fpow(e2_lo, power)
        v_hi = fpow(e2_hi, power)
        # Verify exact agreement on first 120 binary bits (= 60 base-4 digits)
        b2_lo = digits_from_fraction(2, v_lo, 120)
        b2_hi = digits_from_fraction(2, v_hi, 120)
        check(b2_lo == b2_hi, name + " 120-bit exact bracket failed")
        b4 = [2 * b2_lo[2 * i] + b2_lo[2 * i + 1] for i in range(60)]
        int4 = sum(1 for d in b4 if d in (1, 2))
        pi4 = sum(1 if (d & 1) == 0 else -1 for d in b4)
        classical_euler.append((name, int4, pi4))
        euler_prefix_checks += 1
    check(euler_prefix_checks == 3, "3 Euler prefix checks")

    return u_checks, envelope_checks, kb_fixtures, euler_prefix_checks, classical_euler


# ---------------------------------------------------------------------------
# Audit 3: Theorem 3 — Coprime-Base Ordinary Period-Breaking/Nonconstant Laws,
#          All-Bases Liouville BC-46 Classification, Active-Block Cubic-Log Gap
#          & Simple Nonnormality for Kempner-Fredholm BC-45 & Stoneham BC-49
# ---------------------------------------------------------------------------

def run_audit_3():
    # 3A: Exact rational-approximation lemma for lag-k transition-free blocks (including (b-1)^k edge case!)
    approx_checks = 0
    for b in [2, 3, 4, 5]:
        for k in [1, 2, 3]:
            for num, den in [(1, 7), (3, 19), (2, 11), (1, ipow(b, 6) - 1), (ipow(b, 6) - 2, ipow(b, 6) - 1)]:
                x = Fraction(num, den)
                N = 28
                digs = digits_from_fraction(b, x, N)
                # Find every lag-k transition-free block [p, t-k] (1-based) and verify |x - M/((b^k-1)b^(p-1))| <= b^{-t}
                p = 1
                while p <= N - k:
                    if digs[p - 1] == digs[p - 1 + k]:
                        end = p
                        while end <= N - k and digs[end - 1] == digs[end - 1 + k]:
                            end += 1
                        # Block has d_j = d_{j+k} for p <= j <= end - 1, so t = end - 1 + k
                        t = end - 1 + k
                        A = 0
                        for j in range(p - 1):
                            A = A * b + digs[j]
                        W = 0
                        for j in range(k):
                            W = W * b + digs[p - 1 + j]
                        bk1 = ipow(b, k) - 1
                        bp1 = ipow(b, p - 1)
                        r_approx = Fraction(A * bk1 + W, bk1 * bp1)
                        check(f_abs(x - r_approx) <= Fraction(1, ipow(b, t)), "Theorem 3A lag-k rational approx lemma")
                        approx_checks += 1
                        p = end
                    else:
                        p += 1
            # Explicit (b-1)^k edge-case witness: 0.0 (b-1)^8 0 1 in base b
            t_len = 8
            p_pos = 2
            x_edge = Fraction(ipow(b, t_len) - 1, ipow(b, p_pos - 1 + t_len)) + Fraction(1, ipow(b, p_pos + t_len + 1))
            r_edge = Fraction(1, ipow(b, p_pos - 1))  # A=0, W=b^k-1 => M/(b^k-1)*b^{p-1} = 1/b^{p-1}
            check(f_abs(x_edge - r_edge) <= Fraction(1, ipow(b, p_pos - 1 + t_len)), "Theorem 3A (b-1)^k edge case")
            approx_checks += 1

    # 3A(ii): Non-coprime collapse control for ordinary digit transitions & non-zero digits
    # For gcd(6, 10) = 2: 2^{-40} < 10^{-12} < 6^{-15}, so up to N=11 all nonzero digits lie in [1, 5] in BOTH bases!
    x_nc = Fraction(1, 2) + Fraction(1, ipow(2, 5)) + Fraction(1, ipow(2, 40))
    for b_nc in [2, 6, 10]:
        digs_nc = digits_from_fraction(b_nc, x_nc, 11)
        nz_nc = sum(1 for d in digs_nc if d != 0)
        tr_nc = sum(1 for i in range(10) if digs_nc[i] != digs_nc[i + 1])
        check(nz_nc <= 5 and tr_nc <= 6, "non-coprime collapse W_N <= n_k, T_N <= n_k + 1")
        approx_checks += 1
    # Also gcd(6, 15) = 3: 3^{-30} < 15^{-12}, so up to N=11 all nonzero digits lie in [1, 4] in BOTH bases 6 and 15!
    x_nc3 = Fraction(1, 3) + Fraction(1, ipow(3, 4)) + Fraction(1, ipow(3, 30))
    for b_nc in [3, 6, 15]:
        digs_nc = digits_from_fraction(b_nc, x_nc3, 11)
        nz_nc = sum(1 for d in digs_nc if d != 0)
        check(nz_nc <= 4, "non-coprime base-3 collapse W_N <= n_k")
        approx_checks += 1
    # C1 control: fixed non-zero prescribed tuple (0, 3) in non-coprime bases (2, 4) ALWAYS satisfies
    # W_{2M}^{(2, 0)}(x) + W_M^{(4, 3)}(x) >= M for EVERY real x (so fixed-tuple converse fails when gcd > 1)!
    for x_ct in [Fraction(0, 1), Fraction(1, 3), Fraction(1, 5), Fraction(7, 16), Fraction(15, 16), Fraction(1, 17)]:
        for M_ct in [10, 20]:
            d2_ct = digits_from_fraction(2, x_ct, 2 * M_ct)
            d4_ct = digits_from_fraction(4, x_ct, M_ct)
            w2_0 = sum(1 for d in d2_ct if d != 0)
            w4_3 = sum(1 for d in d4_ct if d != 3)
            c4_3 = sum(1 for d in d4_ct if d == 3)
            check(w2_0 >= 2 * c4_3 and w2_0 + w4_3 >= M_ct, "Theorem 3A (2,4)/(0,3) non-coprime prescribed-digit lower bound")
            approx_checks += 1

    # 3B: Exact integer & Fraction verification of Liouville BC-46 (L_10 = sum_{j>=1} 10^{-j!}) across bases 2, 3, 10, 20
    # Compute exact L_10 up to j=5 (5! = 120): next term 6! = 720, so tail < 2 * 10^{-720}!
    # Certified exact prefix up to N_2 = 2000 (since 2^{-2000} > 10^{-603} >> 2*10^{-720}),
    # N_3 = 1200 (3^{-1200} > 10^{-573}), N_20 = 500 (20^{-500} > 10^{-651})!
    # To keep runtime fast (< 1s), verify exact prefixes at N_2 = 1200, N_3 = 750, N_20 = 400!
    fact5 = 120
    ten_120 = ipow(10, fact5)
    L10_num = (
        ipow(10, fact5 - 1)
        + ipow(10, fact5 - 2)
        + ipow(10, fact5 - 6)
        + ipow(10, fact5 - 24)
        + 1
    )
    check(igcd(L10_num, 10) == 1, "Liouville r_5 reduced numerator coprime to 10")
    L10_r5 = Fraction(L10_num, ten_120)
    # Tail 10^{-720} * b^N < 1/10^50 for all our chosen N, and r_5 has exact denominator 10^120.
    # For b=2, N=1200: 2^1200 * 10^{-720} << 10^{-300}; check remainder of 2^1200 * L10_num mod 10^120 doesn't carry!
    liouville_stats = {}
    for b_l, N_l in [(2, 1200), (3, 750), (5, 500), (20, 450)]:
        bN = ipow(b_l, N_l)
        # Rigorous tail check: 2 * b^N < 10^720 * 10^20 (huge safety margin)
        check(2 * bN * ipow(10, 20) < ipow(10, 720), "Liouville tail safety margin")
        q_int, rem_int = divmod(L10_num * bN, ten_120)
        # Check no carry from tail: rem_int + 1 < ten_120 (since tail * b^N * ten_120 < 2 * b^N * 10^120 / 10^720 < 1)
        check(2 * bN * ten_120 < ipow(10, 720), "Liouville zero-carry tail check")
        check(rem_int + 1 < ten_120, "Liouville exact floor bracket")
        digs = []
        tmp = q_int
        for _ in range(N_l):
            digs.append(tmp % b_l)
            tmp //= b_l
        digs.reverse()
        # Count ordinary transitions T_N^{(b,1)} and check max constant-run length on block j=5!
        trans1 = sum(1 for i in range(N_l - 1) if digs[i] != digs[i + 1])
        trans2 = sum(1 for i in range(N_l - 2) if digs[i] != digs[i + 2])
        liouville_stats[b_l] = (N_l, trans1, trans2)
        if b_l == 2:
            # Verify Theorem 3B Case 2 quiet-gap upper bound on [400, 1190]:
            # j=5 => 5! * log_2(5) = 120 * 2.321928... < 279! Every constant run on [400, 1190] must have length <= 280!
            max_run = 1
            cur_run = 1
            for i in range(400, N_l - 1):
                if digs[i] == digs[i + 1]:
                    cur_run += 1
                    if cur_run > max_run:
                        max_run = cur_run
                else:
                    cur_run = 1
            check(max_run <= 280, "Liouville base-2 block-5 max run <= 120*log_2(5)")
        elif b_l == 20:
            # Verify Theorem 3B Case 3 clean zero-gap (120, floor(720 * log_20(10)) - 1] = [121, 450]!
            # Because 20^120 * r_5 = 2^120 * L10_num is an EXACT INTEGER, every digit at positions 121..450 MUST be 0!
            check(all(digs[pos] == 0 for pos in range(120, 450)), "Liouville base-20 exact zero gap [121, 450]")
            # Verify active block [93, 120] has positive transitions (digits of 2^120 in base 20!)
            act_trans = sum(1 for i in range(92, 119) if digs[i] != digs[i + 1])
            check(act_trans >= 20, "Liouville base-20 active block transitions")
        approx_checks += 1

    # 3C(i): Exact integer verification of (2^e / u)^b > b for ALL 2 <= e <= 6 and odd 3 <= u < 2^e
    # (certifying liminf f_N^{(b)}(0; K_2) >= log(2^e/u)/log(b) > 1/b for Kempner-Fredholm BC-45!)
    k2_base_checks = 0
    for e in range(2, 7):
        pe = 1 << e
        for u in range(3, pe, 2):
            b_k = pe * u
            # (pe / u)^b_k > b_k  <==>  pe^b_k > b_k * u^b_k
            check(ipow(pe, b_k) > b_k * ipow(u, b_k), "BC-45 exact integer inequality (2^e/u)^b > b")
            k2_base_checks += 1

    # 3C(ii): Certified exact first 600 base-12 digits of Kempner-Fredholm BC-45 (K_2 = sum_{j>=0} 2^{-2^j})
    N_k2 = 600
    k2_num = sum(1 << (4096 - (1 << j)) for j in range(13))
    b12_N = ipow(12, N_k2)
    check(2 * b12_N < (1 << 4096), "BC-45 base-12 tail margin")
    q_k2, rem_k2 = divmod(k2_num * b12_N, 1 << 4096)
    check(rem_k2 + 1 < (1 << 4096), "BC-45 base-12 exact floor bracket")
    k2_digs = []
    tmp = q_k2
    for _ in range(N_k2):
        k2_digs.append(tmp % 12)
        tmp //= 12
    k2_digs.reverse()
    # Verify exact zero-gaps [2^{j-1}+1, end_j] for j = 6, 7, 8, 9, 10 (1-based)
    expected_gaps = [(33, 35), (65, 71), (129, 142), (257, 285), (513, 571)]
    for g_lo, g_hi in expected_gaps:
        check(all(k2_digs[idx - 1] == 0 for idx in range(g_lo, g_hi + 1)), "BC-45 base-12 exact zero-gap")
        # Also verify the digit right after g_hi is nonzero (exact gap end!)
        check(k2_digs[g_hi] != 0, "BC-45 base-12 exact zero-gap right boundary")
        k2_base_checks += 1
    c0_512 = sum(1 for d in k2_digs[:512] if d == 0)
    c0_571 = sum(1 for d in k2_digs[:571] if d == 0)
    t_571 = sum(1 for i in range(570) if k2_digs[i] != k2_digs[i + 1])
    check(Fraction(c0_512, 512) > Fraction(1, 12) and Fraction(c0_571, 571) > Fraction(1, 5), "BC-45 base-12 zero excess")

    # 3C(iii): Certified exact first 860 base-6 digits of Binary Stoneham BC-49 (alpha(2,3) = sum_{j>=1} 1/(3^j * 2^{3^j}))
    # For N=860 in base 6: 6^860 < 2^{2224}; j=7 has 3^7 = 2187, and j=8 has 3^8 = 6561 >> 2224!
    # Compute exact partial sum j=1..7 over denom 3^7 * 2^{2187}; tail j>=8 is < 2 / (3^8 * 2^{6561})!
    N_st = 860
    p3_7 = ipow(3, 7)
    st_den = p3_7 * (1 << 2187)
    st_num = 0
    for j in range(1, 8):
        p3j = ipow(3, j)
        st_num += ipow(3, 7 - j) * (1 << (2187 - p3j))
    check(igcd(st_num, 6) == 1, "Stoneham r_7 reduced numerator coprime to 6")
    b6_N = ipow(6, N_st)
    # Check tail * 6^N * st_den < 1: tail < 2 / (3^8 * 2^6561), so 2 * b6_N * st_den < 3^8 * 2^6561
    check(2 * b6_N * st_den < ipow(3, 8) * (1 << 6561), "BC-49 base-6 tail safety margin")
    q_st, rem_st = divmod(st_num * b6_N, st_den)
    check(rem_st + 1 < st_den, "BC-49 base-6 exact floor bracket")
    st_digs = []
    tmp = q_st
    for _ in range(N_st):
        st_digs.append(tmp % 6)
        tmp //= 6
    st_digs.reverse()
    # Exact zero-gaps for alpha(2,3) in base 6: (3^j, floor(3^{j+1}*log_6(2) + (j+1)*log_6(3))]
    # j=3: (27, 33], j=4: (81, 96], j=5: (243, 285], j=6: (729, 850]!
    st_expected_gaps = [(28, 33), (82, 96), (244, 285), (730, 850)]
    for g_lo, g_hi in st_expected_gaps:
        check(all(st_digs[idx - 1] == 0 for idx in range(g_lo, g_hi + 1)), "BC-49 base-6 exact zero-gap")
        k2_base_checks += 1
    st_c0_850 = sum(1 for d in st_digs[:850] if d == 0)
    st_t_850 = sum(1 for i in range(849) if st_digs[i] != st_digs[i + 1])
    check(Fraction(st_c0_850, 850) > Fraction(1, 6), "BC-49 base-6 zero excess")

    # 3D: Certified exact Fraction brackets for ALL numerical asymptotic constants in Theorem 3!
    ln2_lo, ln2_hi = log_int_bracket(2)
    ln3_lo, ln3_hi = log_int_bracket(3)
    ln5_lo, ln5_hi = log_int_bracket(5)
    ln6_lo, ln6_hi = ln2_lo + ln3_lo, ln2_hi + ln3_hi
    ln10_lo, ln10_hi = ln2_lo + ln5_lo, ln2_hi + ln5_hi
    ln12_lo, ln12_hi = Fraction(2, 1) * ln2_lo + ln3_lo, Fraction(2, 1) * ln2_hi + ln3_hi
    ln20_lo, ln20_hi = Fraction(2, 1) * ln2_lo + ln5_lo, Fraction(2, 1) * ln2_hi + ln5_hi
    ln43_lo, ln43_hi = log_ratio_bracket(Fraction(4, 3), terms=26)

    # Constant 1: Liouville BC-46 base-2 & base-5 gap constant = ln(10)/(2*ln(2)*ln(5)) in (1.03201, 1.03202)
    c_l10_b2_lo = fdiv(ln10_lo, Fraction(2, 1) * ln2_hi * ln5_hi)
    c_l10_b2_hi = fdiv(ln10_hi, Fraction(2, 1) * ln2_lo * ln5_lo)
    check(Fraction(103201, 100000) < c_l10_b2_lo < c_l10_b2_hi < Fraction(103202, 100000), "L10 base-2 constant bracket")

    # Constant 2: Liouville BC-46 base-3 gap constant = 1/(2*ln(3)) in (0.45511, 0.45512)
    c_l10_b3_lo = fdiv(Fraction(1, 1), Fraction(2, 1) * ln3_hi)
    c_l10_b3_hi = fdiv(Fraction(1, 1), Fraction(2, 1) * ln3_lo)
    check(Fraction(45511, 100000) < c_l10_b3_lo < c_l10_b3_hi < Fraction(45512, 100000), "L10 base-3 constant bracket")

    # Constant 2b: Liouville BC-46 base-20 trans & gap constants via ln(ln(20)/ln(2))
    r20_2_lo = fdiv(ln20_lo, ln2_hi)
    r20_2_hi = fdiv(ln20_hi, ln2_lo)
    l_r20_2_lo, _ = log_frac_bracket(r20_2_lo)
    _, l_r20_2_hi = log_frac_bracket(r20_2_hi)
    l10_b20_t_lo = fdiv(Fraction(1, 1), Fraction(2, 1) * l_r20_2_hi)
    l10_b20_t_hi = fdiv(Fraction(1, 1), Fraction(2, 1) * l_r20_2_lo)
    check(Fraction(34159, 100000) < l10_b20_t_lo < l10_b20_t_hi < Fraction(34160, 100000), "L10 base-20 trans bracket")
    l10_b20_g_lo = fdiv(l10_b20_t_lo, ln20_hi)
    l10_b20_g_hi = fdiv(l10_b20_t_hi, ln20_lo)
    check(Fraction(11402, 100000) < l10_b20_g_lo < l10_b20_g_hi < Fraction(11403, 100000), "L10 base-20 gap bracket")

    # Constant 3: BC-45 K_2 base-12 liminf f(0) >= ln(4/3)/ln(12) in (0.11577, 0.11578), D^- > 0.03243
    k2_f0_lo = fdiv(ln43_lo, ln12_hi)
    k2_f0_hi = fdiv(ln43_hi, ln12_lo)
    check(Fraction(11577, 100000) < k2_f0_lo < k2_f0_hi < Fraction(11578, 100000), "BC-45 base-12 liminf f(0) bracket")
    check(k2_f0_lo - Fraction(1, 12) > Fraction(3243, 100000), "BC-45 base-12 D^- > 0.03243")

    # Constant 4: BC-45 K_2 base-12 limsup f(0) >= ln(4/3)/(2*ln(2)) in (0.20751, 0.20752)
    k2_ls_lo = fdiv(ln43_lo, Fraction(2, 1) * ln2_hi)
    k2_ls_hi = fdiv(ln43_hi, Fraction(2, 1) * ln2_lo)
    check(Fraction(20751, 100000) < k2_ls_lo < k2_ls_hi < Fraction(20752, 100000), "BC-45 base-12 limsup f(0) bracket")

    # Constant 5: BC-45 K_2 base-12 transition & cubic-log gap constants via ln(ln(12)/ln(3))
    r12_3_lo = fdiv(ln12_lo, ln3_hi)
    r12_3_hi = fdiv(ln12_hi, ln3_lo)
    l_r12_3_lo, _ = log_frac_bracket(r12_3_lo)
    _, l_r12_3_hi = log_frac_bracket(r12_3_hi)
    k2_t_lo = fdiv(Fraction(1, 1), Fraction(2, 1) * ln2_hi * l_r12_3_hi)
    k2_t_hi = fdiv(Fraction(1, 1), Fraction(2, 1) * ln2_lo * l_r12_3_lo)
    check(Fraction(88380, 100000) < k2_t_lo < k2_t_hi < Fraction(88381, 100000), "BC-45 base-12 trans constant bracket")
    k2_g_lo = fdiv(k2_t_lo, ln12_hi)
    k2_g_hi = fdiv(k2_t_hi, ln12_lo)
    check(Fraction(35566, 100000) < k2_g_lo < k2_g_hi < Fraction(35567, 100000), "BC-45 base-12 cubic-log constant bracket")

    # Constant 6: BC-49 Stoneham alpha(2,3) base-6 transition & cubic-log gap constants via ln(ln(6)/ln(3))
    r6_3_lo = fdiv(ln6_lo, ln3_hi)
    r6_3_hi = fdiv(ln6_hi, ln3_lo)
    l_r6_3_lo, _ = log_frac_bracket(r6_3_lo)
    _, l_r6_3_hi = log_frac_bracket(r6_3_hi)
    st_t_lo = fdiv(Fraction(1, 1), Fraction(2, 1) * ln3_hi * l_r6_3_hi)
    st_t_hi = fdiv(Fraction(1, 1), Fraction(2, 1) * ln3_lo * l_r6_3_lo)
    check(Fraction(93042, 100000) < st_t_lo < st_t_hi < Fraction(93043, 100000), "BC-49 base-6 trans constant bracket")
    st_g_lo = fdiv(st_t_lo, ln6_hi)
    st_g_hi = fdiv(st_t_hi, ln6_lo)
    check(Fraction(51928, 100000) < st_g_lo < st_g_hi < Fraction(51929, 100000), "BC-49 base-6 cubic-log constant bracket")

    return (
        approx_checks,
        k2_base_checks,
        liouville_stats,
        (c0_512, c0_571, t_571),
        (st_c0_850, st_t_850),
    )


# ---------------------------------------------------------------------------
# Audit 4: Theorem 4 — Exact Closed-Disk Fourier Coupling Theorem, Two-Sided
#          Discrepancy Pinch, Exact 2-Point Boundary Realizability, & Two-Rep
#          Irrational Witness (All 4 Marginals Haar, 0 < D^- <= D^+ < 1)
# ---------------------------------------------------------------------------

def iv_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def iv_mul(a, b):
    p = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return (min(p), max(p))


def iv_sq(a):
    if a[0] <= 0 <= a[1]:
        m = f_max(-a[0], a[1])
        return (Fraction(0, 1), m * m)
    p0 = a[0] * a[0]
    p1 = a[1] * a[1]
    return (p0, p1) if p0 <= p1 else (p1, p0)


def qadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def qsub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def qmul(x, y, D):
    return (x[0] * y[0] + x[1] * y[1] * D, x[0] * y[1] + x[1] * y[0])


def qscale(s, x):
    return (s * x[0], s * x[1])


def q_is_positive(x, D):
    """Exact sign check for p + q*sqrt(D) > 0 where p, q in Q and D > 0 in Q."""
    p, q = x
    if p >= 0 and q >= 0:
        return p > 0 or q > 0
    if p <= 0 and q <= 0:
        return False
    if p > 0 and q < 0:
        return p * p > q * q * D
    return q * q * D > p * p


def circle_dist(u, v):
    """Exact shortest circle distance d_T(u, v) on R/Z for Fractions u, v."""
    return f_dist_int(u - v)


def run_audit_4():
    pi_lo, pi_hi = pi_bracket()
    disk_strict_sep = 0
    disk_exact_eq = 0
    fourier_strict = 0

    # 4A & 4B: Verify closed-disk containment, nonnormality floor, & kernel-exclusion floor on exact finite-N orbits
    # Every non-equality disk case is certified with STRICTLY SEPARATED enclosures (lhs_sq[1] <= rhs_sq[0]);
    # every exact-equality disk case is certified symbolically from exact rational phase relations;
    # every Fourier bound is certified with the UPPER LHS endpoint (mu_sq[1] <= 4*K^2*DN^2)!
    configs = [
        # (b, m1, m2, x, S1, S2, k1, k2, N)
        (2, 1, 1, Fraction(1, 3), Fraction(1, 5), Fraction(2, 7), 1, 1, 18),
        (2, 1, 1, Fraction(1, 7), Fraction(1, 3), Fraction(1, 5), 1, 1, 18),
        (2, 1, 1, Fraction(1, 15), Fraction(1, 17), Fraction(3, 17), 1, 1, 20),
        (2, 2, 1, Fraction(1, 5), Fraction(1, 3), Fraction(1, 9), 1, 1, 16),
        (3, 1, 1, Fraction(1, 4), Fraction(1, 5), Fraction(2, 5), 1, 1, 18),
        (3, 1, 1, Fraction(1, 8), Fraction(1, 7), Fraction(3, 7), 1, 1, 18),
        (3, 1, 2, Fraction(1, 10), Fraction(1, 4), Fraction(1, 5), 1, 1, 16),
        (4, 1, 1, Fraction(1, 5), Fraction(1, 7), Fraction(2, 9), 1, 1, 16),
        (2, 1, 1, Fraction(1, 3), Fraction(0, 1), Fraction(0, 1), 1, 0, 18),
        (2, 1, 1, Fraction(1, 3), Fraction(1, 3), Fraction(0, 1), 1, 1, 18),
        # High-concentration pairs triggering BOTH nonnormality floor AND kernel-exclusion floor!
        (2, 1, 1, Fraction(1, 3), Fraction(1, 1 << 20), Fraction(0, 1), 1, 1, 16),
        (3, 1, 1, Fraction(1, 4), Fraction(1, 728), Fraction(0, 1), 1, 1, 16),
        (4, 1, 1, Fraction(1, 5), Fraction(1, 1 << 20), Fraction(0, 1), 1, 1, 8),
        (2, 1, 1, Fraction(1, 15), Fraction(0, 1), Fraction(1, 1 << 20), 1, 1, 16),
        (2, 1, 1, Fraction(1, 63), Fraction(1, 127), Fraction(1, 255), 1, 1, 20),
        (3, 1, 1, Fraction(1, 80), Fraction(1, 26), Fraction(1, 26), 1, 1, 18),
        (2, 1, 1, Fraction(1, 31), Fraction(0, 1), Fraction(1, 3), 1, 1, 20),
        (2, 1, 1, Fraction(1, 7), Fraction(1, 63), Fraction(1, 63), 1, 1, 20),
    ]
    nonnorm_triggers = 0
    kernel_triggers = 0
    both_triggers = 0

    for b, m1, m2, x, S1, S2, k1, k2, N in configs:
        R1 = Fraction(m1, 1) * x - S1
        R2 = Fraction(m2, 1) * x - S2
        K = k1 * m1 + k2 * m2
        check(K != 0, "K must be nonzero")
        pts_x = orbit_points(b, x, N)
        DN = exact_disc_sample(pts_x)
        gN = Fraction(1, 1) - DN

        # Compute certified intervals for mu_hat(K), z_N = sigma_hat(k1, k2), w_N = tau_hat(k1, k2)
        # and record exact rational phases for symbolic Cauchy-Schwarz equality certification.
        mu_re = (Fraction(0, 1), Fraction(0, 1))
        mu_im = (Fraction(0, 1), Fraction(0, 1))
        z_re = (Fraction(0, 1), Fraction(0, 1))
        z_im = (Fraction(0, 1), Fraction(0, 1))
        w_re = (Fraction(0, 1), Fraction(0, 1))
        w_im = (Fraction(0, 1), Fraction(0, 1))
        m_phs = []
        u_phs = []
        v_phs = []
        bn = 1
        for _ in range(N):
            pm = f_fract(Fraction(K * bn, 1) * x)
            pu = f_fract(Fraction(bn, 1) * (Fraction(k1, 1) * S1 + Fraction(k2, 1) * S2))
            pv = f_fract(Fraction(bn, 1) * (Fraction(k1, 1) * R1 + Fraction(k2, 1) * R2))
            m_phs.append(pm)
            u_phs.append(pu)
            v_phs.append(pv)
            c_m, s_m = cos_sin_2pi_bracket(pm, pi_lo, pi_hi)
            mu_re = iv_add(mu_re, c_m)
            mu_im = iv_add(mu_im, s_m)
            c_z, s_z = cos_sin_2pi_bracket(pu, pi_lo, pi_hi)
            z_re = iv_add(z_re, c_z)
            z_im = iv_add(z_im, s_z)
            c_w, s_w = cos_sin_2pi_bracket(pv, pi_lo, pi_hi)
            w_re = iv_add(w_re, c_w)
            w_im = iv_add(w_im, s_w)
            bn = bn * b
        invN = (Fraction(1, N), Fraction(1, N))
        mu_re = iv_mul(mu_re, invN)
        mu_im = iv_mul(mu_im, invN)
        z_re = iv_mul(z_re, invN)
        z_im = iv_mul(z_im, invN)
        w_re = iv_mul(w_re, invN)
        w_im = iv_mul(w_im, invN)

        # Product zw = (z_re*w_re - z_im*w_im, z_re*w_im + z_im*w_re)
        zw_re = iv_sub(iv_mul(z_re, w_re), iv_mul(z_im, w_im))
        zw_im = iv_add(iv_mul(z_re, w_im), iv_mul(z_im, w_re))
        diff_re = iv_sub(mu_re, zw_re)
        diff_im = iv_sub(mu_im, zw_im)
        lhs_sq = iv_add(iv_sq(diff_re), iv_sq(diff_im))

        z_sq = iv_add(iv_sq(z_re), iv_sq(z_im))
        w_sq = iv_add(iv_sq(w_re), iv_sq(w_im))
        one_iv = (Fraction(1, 1), Fraction(1, 1))
        omz = iv_sub(one_iv, z_sq)
        omw = iv_sub(one_iv, w_sq)
        omz = (f_max(Fraction(0, 1), omz[0]), f_max(Fraction(0, 1), omz[1]))
        omw = (f_max(Fraction(0, 1), omw[0]), f_max(Fraction(0, 1), omw[1]))
        rhs_sq = iv_mul(omz, omw)

        # Strict certification: either strictly separated enclosures (upper LHS <= lower RHS),
        # or an exact symbolic algebraic Cauchy-Schwarz equality certificate!
        if lhs_sq[1] <= rhs_sq[0]:
            disk_strict_sep += 1
        else:
            # Certify exact algebraic equality on the circle:
            # Type 1: constant u-phase or constant v-phase => |z_N|=1 or |w_N|=1 => LHS = 0 = RHS.
            # Type 2: constant product phase {K*b^n*x} = const => v_n = conj(gamma)*u_n => LHS = (1-|z|^2)^2 = RHS.
            # Type 3: exact balanced {1/3, 2/3} conjugation => z_N = w_N = mu_hat(K) = -1/2 => 9/16 = 9/16.
            const_uv = (len(set(u_phs)) == 1) or (len(set(v_phs)) == 1)
            const_prod = len(set(m_phs)) == 1
            balanced_third = (
                set(u_phs) == set([Fraction(1, 3), Fraction(2, 3)])
                and u_phs == v_phs
                and u_phs.count(Fraction(1, 3)) == u_phs.count(Fraction(2, 3))
                and set(m_phs) == set([Fraction(1, 3), Fraction(2, 3)])
                and m_phs.count(Fraction(1, 3)) == m_phs.count(Fraction(2, 3))
            )
            check(const_uv or const_prod or balanced_third, "Theorem 4A symbolic exact-equality certificate")
            if balanced_third:
                z_ex = Fraction(-1, 2)
                w_ex = Fraction(-1, 2)
                m_ex = Fraction(-1, 2)
                check(
                    fpow(m_ex - z_ex * w_ex, 2) == (Fraction(1, 1) - z_ex * z_ex) * (Fraction(1, 1) - w_ex * w_ex),
                    "balanced 1/3-2/3 exact disk boundary identity 9/16 == 9/16",
                )
            disk_exact_eq += 1

        # Strict upper-LHS certification of |mu_hat(K)| <= 2*|K|*D_N on ALL 18 orbits!
        mu_sq = iv_add(iv_sq(mu_re), iv_sq(mu_im))
        absK = -K if K < 0 else K
        check(mu_sq[1] <= Fraction(4 * absK * absK, 1) * DN * DN, "strict upper-LHS Fourier-discrepancy bound |mu_hat(K)|<=2|K|D_N")
        fourier_strict += 1

        # Verify pure-rational Nonnormality Floor: D_N >= (|z|^2 + |w|^2 - 1)_+ / (2|K|)
        nonnorm_num_lo = z_sq[0] + w_sq[0] - Fraction(1, 1)
        if nonnorm_num_lo > 0:
            floor_nn = fdiv(nonnorm_num_lo, 2 * absK)
            check(DN >= floor_nn, "Theorem 4B(i) pure-rational nonnormality floor")
            nonnorm_triggers += 1

        # Verify pure-rational Kernel-Exclusion Floor over all p = r/(b-1) in Fix(T_b)
        min_gap_sq_lo = Fraction(10, 1)
        for r in range(b - 1):
            ep_re, ep_im = cos_sin_2pi_bracket(Fraction(K * r, b - 1), pi_lo, pi_hi)
            dr = iv_sub(ep_re, zw_re)
            di = iv_sub(ep_im, zw_im)
            dist_sq = iv_add(iv_sq(dr), iv_sq(di))
            excess_lo = dist_sq[0] - rhs_sq[1]
            if excess_lo < min_gap_sq_lo:
                min_gap_sq_lo = excess_lo
        if min_gap_sq_lo > 0:
            lip = f_max(Fraction(7 * absK * b, b - 1), Fraction(2, 1))
            floor_ke = f_min(Fraction(1, b + 1), fdiv(min_gap_sq_lo, Fraction(2, 1) * lip))
            check(gN >= floor_ke, "Theorem 4B(ii) pure-rational kernel-exclusion floor")
            kernel_triggers += 1
            if nonnorm_num_lo > 0:
                both_triggers += 1

    disk_checks = disk_strict_sep + disk_exact_eq
    check(disk_strict_sep == 14 and disk_exact_eq == 4 and fourier_strict == 18, "Audit 4 exact 14 strict + 4 symbolic + 18 Fourier")
    check(nonnorm_triggers >= 3 and kernel_triggers >= 3 and both_triggers >= 2, "must trigger all floor regimes")

    # 4C(i): Exact Zero-Residual 2-Point Boundary Realizability of D(z, w) in Q(sqrt(D))!
    # ZERO interval-overlap checks: every single identity is certified algebraically with exact zero residual!
    pyth = [
        (Fraction(3, 5), Fraction(4, 5)),
        (Fraction(5, 13), Fraction(12, 13)),
        (Fraction(8, 17), Fraction(15, 17)),
        (Fraction(7, 25), Fraction(24, 25)),
        (Fraction(20, 29), Fraction(21, 29)),
    ]
    angles = [
        (Fraction(1, 1), Fraction(0, 1)),
        (Fraction(-1, 1), Fraction(0, 1)),
        (Fraction(3, 5), Fraction(4, 5)),
        (Fraction(0, 1), Fraction(1, 1)),
        (Fraction(-5, 13), Fraction(12, 13)),
    ]
    boundary_checks = 0

    # Degenerate A = 0 subcase: a = c = 0 for EVERY angle e^{i*gamma} = (gx, gy)!
    for gx, gy in angles:
        # u1 = i = (0,1), u2 = -i = (0,-1), v1 = e^{-i*gamma}*i = (gy, gx), v2 = (-gy, -gx), p1=p2=1/2
        u1, u2 = (Fraction(0, 1), Fraction(1, 1)), (Fraction(0, 1), Fraction(-1, 1))
        v1, v2 = (gy, gx), (-gy, -gx)
        check(u1[0] * u1[0] + u1[1] * u1[1] == Fraction(1, 1), "a=c=0 u1 on S^1")
        check(v1[0] * v1[0] + v1[1] * v1[1] == Fraction(1, 1), "a=c=0 v1 on S^1")
        check(u1[0] + u2[0] == 0 and u1[1] + u2[1] == 0, "a=c=0 E[u]=0")
        check(v1[0] + v2[0] == 0 and v1[1] + v2[1] == 0, "a=c=0 E[v]=0")
        prod_re = fdiv(u1[0] * v1[0] + u1[1] * v1[1] + u2[0] * v2[0] + u2[1] * v2[1], 2)
        prod_im = fdiv(u1[1] * v1[0] - u1[0] * v1[1] + u2[1] * v2[0] - u2[0] * v2[1], 2)
        check(prod_re == gx and prod_im == gy, "a=c=0 exact boundary hit e^{i*gamma}")
        boundary_checks += 1

    for a, sa in pyth:
        for c, sc in pyth:
            # 1) Exact gamma = 0 and gamma = pi (incl. A = 0 subcase a = c > 0, gamma = 0): ZERO RESIDUAL!
            for sgn in [1, -1]:
                u1 = (a, sa)
                u2 = (a, -sa)
                v1 = (c, Fraction(sgn, 1) * sc)
                v2 = (c, Fraction(-sgn, 1) * sc)
                check(u1[0] * u1[0] + u1[1] * u1[1] == Fraction(1, 1), "u1 on S^1")
                check(v1[0] * v1[0] + v1[1] * v1[1] == Fraction(1, 1), "v1 on S^1")
                prod_re = fdiv(u1[0] * v1[0] + u1[1] * v1[1] + u2[0] * v2[0] + u2[1] * v2[1], 2)
                prod_im = fdiv(u1[1] * v1[0] - u1[0] * v1[1] + u2[1] * v2[0] - u2[0] * v2[1], 2)
                check(prod_re == a * c + Fraction(sgn, 1) * sa * sc and prod_im == Fraction(0, 1), "exact boundary hit")
                boundary_checks += 1

            # 2) General angle e^{i*gamma} = (gx, gy) on S^1: EXACT zero-residual Q(sqrt(D)) algebra!
            for gx, gy in [(Fraction(3, 5), Fraction(4, 5)), (Fraction(0, 1), Fraction(1, 1)), (Fraction(-5, 13), Fraction(12, 13))]:
                Ax = fdiv(a, sa) - fdiv(c * gx, sc)
                Ay = fdiv(c * gy, sc)
                d2 = Ax * Ax + Ay * Ay
                check(d2 > 0, "nonzero A for gy != 0")
                B_coef = fdiv(Fraction(2, 1) * a * Ay, sa)
                D = B_coef * B_coef + Fraction(4, 1) * d2
                check(D == Fraction(4, 1) * (Ax * Ax + fdiv(Ay * Ay, sa * sa)), "exact discriminant identity")
                zero_q = (Fraction(0, 1), Fraction(0, 1))
                one_q = (Fraction(1, 1), Fraction(0, 1))
                # Exact roots t1 = (-B + sqrt(D))/(2*d2), t2 = (-B - sqrt(D))/(2*d2) in Q(sqrt(D))
                t1 = (fdiv(-B_coef, Fraction(2, 1) * d2), fdiv(Fraction(1, 1), Fraction(2, 1) * d2))
                t2 = (fdiv(-B_coef, Fraction(2, 1) * d2), fdiv(Fraction(-1, 1), Fraction(2, 1) * d2))
                check(q_is_positive(t1, D) and q_is_positive((-t2[0], -t2[1]), D), "exact opposite-sign roots t1 > 0 > t2")
                check(qmul(t1, (-t2[0], -t2[1]), D) == (fdiv(Fraction(1, 1), d2), Fraction(0, 1)), "exact Vieta t1*(-t2) == 1/d2")
                # Exact weights p1 = -t2/(t1-t2) = 1/2 + (B/(2D))*sqrt(D), p2 = 1/2 - (B/(2D))*sqrt(D)
                p1 = (Fraction(1, 2), fdiv(B_coef, Fraction(2, 1) * D))
                p2 = (Fraction(1, 2), fdiv(-B_coef, Fraction(2, 1) * D))
                check(qadd(p1, p2) == one_q and q_is_positive(p1, D) and q_is_positive(p2, D), "exact probability weights p1,p2 > 0")
                # Exact zeta_j = t_j * (Ay + i*Ax), u_j = a + sa*zeta_j, v_j = c + sc*e^{-i*gamma}*zeta_j
                z1_re, z1_im = qscale(Ay, t1), qscale(Ax, t1)
                z2_re, z2_im = qscale(Ay, t2), qscale(Ax, t2)
                check(qadd(qmul(p1, z1_re, D), qmul(p2, z2_re, D)) == zero_q, "exact E[Re(zeta)] == 0")
                check(qadd(qmul(p1, z1_im, D), qmul(p2, z2_im, D)) == zero_q, "exact E[Im(zeta)] == 0")
                z1_sq = qadd(qmul(z1_re, z1_re, D), qmul(z1_im, z1_im, D))
                z2_sq = qadd(qmul(z2_re, z2_re, D), qmul(z2_im, z2_im, D))
                check(qadd(qmul(p1, z1_sq, D), qmul(p2, z2_sq, D)) == one_q, "exact E[|zeta|^2] == 1")
                for z_re_j, z_im_j in [(z1_re, z1_im), (z2_re, z2_im)]:
                    # e^{-i*gamma}*zeta = (gx*re + gy*im) + i*(gx*im - gy*re)
                    rot_re = qadd(qscale(gx, z_re_j), qscale(gy, z_im_j))
                    rot_im = qsub(qscale(gx, z_im_j), qscale(gy, z_re_j))
                    check(qscale(fdiv(a, sa), z_re_j) == qscale(fdiv(c, sc), rot_re), "exact zero-residual circle alignment")
                    u_re_j = qadd((a, Fraction(0, 1)), qscale(sa, z_re_j))
                    u_im_j = qscale(sa, z_im_j)
                    check(qadd(qmul(u_re_j, u_re_j, D), qmul(u_im_j, u_im_j, D)) == one_q, "exact |u_j|^2 == 1")
                    v_re_j = qadd((c, Fraction(0, 1)), qscale(sc, rot_re))
                    v_im_j = qscale(sc, rot_im)
                    check(qadd(qmul(v_re_j, v_re_j, D), qmul(v_im_j, v_im_j, D)) == one_q, "exact |v_j|^2 == 1")
                # Exact moments E[u], E[conj(v)], E[u*conj(v)] in Q(sqrt(D))!
                u1_re, u1_im = qadd((a, Fraction(0, 1)), qscale(sa, z1_re)), qscale(sa, z1_im)
                u2_re, u2_im = qadd((a, Fraction(0, 1)), qscale(sa, z2_re)), qscale(sa, z2_im)
                r1_re = qadd(qscale(gx, z1_re), qscale(gy, z1_im))
                r1_im = qsub(qscale(gx, z1_im), qscale(gy, z1_re))
                r2_re = qadd(qscale(gx, z2_re), qscale(gy, z2_im))
                r2_im = qsub(qscale(gx, z2_im), qscale(gy, z2_re))
                v1_re, v1_im = qadd((c, Fraction(0, 1)), qscale(sc, r1_re)), qscale(sc, r1_im)
                v2_re, v2_im = qadd((c, Fraction(0, 1)), qscale(sc, r2_re)), qscale(sc, r2_im)
                Eu_re = qadd(qmul(p1, u1_re, D), qmul(p2, u2_re, D))
                Eu_im = qadd(qmul(p1, u1_im, D), qmul(p2, u2_im, D))
                Ev_re = qadd(qmul(p1, v1_re, D), qmul(p2, v2_re, D))
                Ev_im = qadd(qmul(p1, v1_im, D), qmul(p2, v2_im, D))
                check(Eu_re == (a, Fraction(0, 1)) and Eu_im == zero_q, "exact E[u] == a")
                check(Ev_re == (c, Fraction(0, 1)) and Ev_im == zero_q, "exact E[conj(v)] == c")
                uv1_re = qadd(qmul(u1_re, v1_re, D), qmul(u1_im, v1_im, D))
                uv1_im = qsub(qmul(u1_im, v1_re, D), qmul(u1_re, v1_im, D))
                uv2_re = qadd(qmul(u2_re, v2_re, D), qmul(u2_im, v2_im, D))
                uv2_im = qsub(qmul(u2_im, v2_re, D), qmul(u2_re, v2_im, D))
                Euv_re = qadd(qmul(p1, uv1_re, D), qmul(p2, uv2_re, D))
                Euv_im = qadd(qmul(p1, uv1_im, D), qmul(p2, uv2_im, D))
                check(Euv_re == (a * c + sa * sc * gx, Fraction(0, 1)), "exact Re(E[u*conj(v)]) == ac + sa*sc*gx")
                check(Euv_im == (sa * sc * gy, Fraction(0, 1)), "exact Im(E[u*conj(v)]) == sa*sc*gy")
                boundary_checks += 1

    # 4C(ii): Explicit Stage Digit-Pattern, Zero-Carry, 1-Position Shift, Circle-Atom Proximity,
    #         Atomic-Limit Discrepancy, & Asymptotic Floor Certification of the All-Haar Witness!
    witness_checks = 0
    # 1) Construct multi-stage binary digits of z1, z2 for stage parameters L_list = [4, 8] and L_list = [16]
    for L_list in [[4, 8], [16]]:
        d1_all = []
        d2_all = []
        subblocks = []  # (start_idx, end_idx, sb_type) 0-based bit indices
        cur_pos = 0
        for L_st in L_list:
            # Sub-block 1: length 12*L_st, z1=0, z2=0
            sb1_s, sb1_e = cur_pos, cur_pos + 12 * L_st
            d1_all.extend([0] * (12 * L_st))
            d2_all.extend([0] * (12 * L_st))
            subblocks.append((sb1_s, sb1_e, 1))
            cur_pos = sb1_e
            # Sub-block 2: length 2*L_st, z1=0, z2=0101...
            sb2_s, sb2_e = cur_pos, cur_pos + 2 * L_st
            d1_all.extend([0] * (2 * L_st))
            d2_all.extend([j & 1 for j in range(2 * L_st)])
            subblocks.append((sb2_s, sb2_e, 2))
            cur_pos = sb2_e
            # Sub-block 3: length 2*L_st, z1=0101..., z2=1010... (complementary => sum is ALL ONES, ZERO CARRIES!)
            sb3_s, sb3_e = cur_pos, cur_pos + 2 * L_st
            d1_all.extend([j & 1 for j in range(2 * L_st)])
            d2_all.extend([1 - (j & 1) for j in range(2 * L_st)])
            subblocks.append((sb3_s, sb3_e, 3))
            cur_pos = sb3_e
        M_bits = len(d1_all)
        # Check exact zero-carry at EVERY bit position AND exact complementary all-ones sum on SB3
        sum_digs = []
        for idx in range(M_bits):
            s_bit = d1_all[idx] + d2_all[idx]
            check(s_bit == 0 or s_bit == 1, "witness exact zero-carry bit sum in {0, 1}")
            sum_digs.append(s_bit)
        for sb_s, sb_e, sb_t in subblocks:
            if sb_t == 1:
                check(all(sum_digs[i] == 0 for i in range(sb_s, sb_e)), "SB1 sum bits all 0")
            elif sb_t == 2:
                check(all(sum_digs[i] == ((i - sb_s) & 1) for i in range(sb_s, sb_e)), "SB2 sum bits alternating 01")
            else:
                check(all(sum_digs[i] == 1 for i in range(sb_s, sb_e)), "SB3 complementary sum bits ALL 1")
            witness_checks += 1
        # Form exact Fraction realizations of z1, z2, y = (z1 + z2)/2, and y - z1 = (z2 - z1)/2
        z1_int = 0
        z2_int = 0
        for b1, b2 in zip(d1_all, d2_all):
            z1_int = (z1_int << 1) | b1
            z2_int = (z2_int << 1) | b2
        denom_M = 1 << M_bits
        z1_fr = Fraction(z1_int, denom_M)
        z2_fr = Fraction(z2_int, denom_M)
        y_fr = fdiv(z1_fr + z2_fr, 2)
        ymz1_fr = y_fr - z1_fr
        # Exact 1-position binary shift of y = (z1 + z2)/2 with zero carries!
        check(digits_from_fraction(2, y_fr, M_bits + 1) == [0] + sum_digs, "witness exact 1-position shift of y=(z1+z2)/2")
        witness_checks += 1
        # Check exact circle proximity of {2^n z1}, {2^n z2}, {2^n y}, {2^n(y - z1)} to model atoms {0, 1/3, 2/3}
        # across EVERY sub-block (accounting for the 1-position shift on y and y - z1)!
        orb_z1 = orbit_points(2, z1_fr, M_bits + 1)
        orb_z2 = orbit_points(2, z2_fr, M_bits + 1)
        orb_y = orbit_points(2, y_fr, M_bits + 1)
        orb_ymz1 = orbit_points(2, ymz1_fr, M_bits + 1)
        for sb_s, sb_e, sb_t in subblocks:
            for n in range(sb_s, sb_e):
                rem = sb_e - n
                bound = Fraction(1, 1 << rem)
                parity = (n - sb_s) & 1
                if sb_t == 1:
                    t_z1, t_z2, t_y, t_ymz1 = Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)
                elif sb_t == 2:
                    t_z1 = Fraction(0, 1)
                    t_z2 = Fraction(1, 3) if parity == 0 else Fraction(2, 3)
                    t_y = t_z2
                    t_ymz1 = t_z2
                else:
                    t_z1 = Fraction(1, 3) if parity == 0 else Fraction(2, 3)
                    t_z2 = Fraction(2, 3) if parity == 0 else Fraction(1, 3)
                    # On SB3: z1 + z2 is all 1s => approaches 1 == 0 on circle T!
                    # And (z2 - z1) = 2/3 - 1/3 = 1/3 (even) or 1/3 - 2/3 = 2/3 mod 1 (odd)!
                    t_y = Fraction(0, 1)
                    t_ymz1 = Fraction(1, 3) if parity == 0 else Fraction(2, 3)
                check(circle_dist(orb_z1[n], t_z1) <= bound, "witness z1 circle-atom proximity")
                check(circle_dist(orb_z2[n], t_z2) <= bound, "witness z2 circle-atom proximity")
                # 1-position shift: {2^{n+1} y} = {2^n (z1 + z2)} and {2^{n+1}(y - z1)} = {2^n(z2 - z1)}!
                check(circle_dist(orb_y[n + 1], t_y) <= bound, "witness shifted y circle-atom proximity (incl. all-1s -> 0 on T)")
                check(circle_dist(orb_ymz1[n + 1], t_ymz1) <= Fraction(2, 1) * bound, "witness shifted (y - z1) circle-atom proximity")
            witness_checks += 1
        # For L_list = [16] (N = 256), check finite-stage discrepancy D_N(y; 2) AND direct empirical Fourier
        # averages (z_N, w_N, mu_hat(2)) on the EXACT synchronized orbit (0 <= n < M_bits)!
        if L_list == [16]:
            D_stage_y = exact_disc_sample(orb_y[:M_bits])
            check(Fraction(1, 1) - exact_gap_arc_scan(orb_y[:M_bits]) == D_stage_y, "stage y circle-arc discrepancy match")
            # Circle perturbation bound with eps = 2^{-10}: unmatched boundary positions <= 3*10 = 30 out of 256
            check(f_abs(D_stage_y - Fraction(7, 8)) < Fraction(1, 16), "finite-stage D_N(y;2) within 1/16 of 7/8")
            # Direct empirical Fourier sums over the synchronized 256-step stage orbit 0 <= n < M_bits
            sz_re = (Fraction(0, 1), Fraction(0, 1))
            sz_im = (Fraction(0, 1), Fraction(0, 1))
            sw_re = (Fraction(0, 1), Fraction(0, 1))
            sw_im = (Fraction(0, 1), Fraction(0, 1))
            sm_re = (Fraction(0, 1), Fraction(0, 1))
            sm_im = (Fraction(0, 1), Fraction(0, 1))
            for n in range(M_bits):
                cz, sz = cos_sin_2pi_bracket(orb_z1[n], pi_lo, pi_hi)
                sz_re, sz_im = iv_add(sz_re, cz), iv_add(sz_im, sz)
                cw, sw = cos_sin_2pi_bracket(orb_z2[n], pi_lo, pi_hi)
                sw_re, sw_im = iv_add(sw_re, cw), iv_add(sw_im, sw)
                # Mode K=2 on {2^n y} has phase {2 * 2^n y} = {2^{n+1} y} = orb_y[n + 1] == {2^n(z1+z2)} mod 1
                cm, sm = cos_sin_2pi_bracket(orb_y[n + 1], pi_lo, pi_hi)
                sm_re, sm_im = iv_add(sm_re, cm), iv_add(sm_im, sm)
            invM = (Fraction(1, M_bits), Fraction(1, M_bits))
            sz_re, sz_im = iv_mul(sz_re, invM), iv_mul(sz_im, invM)
            sw_re, sw_im = iv_mul(sw_re, invM), iv_mul(sw_im, invM)
            sm_re, sm_im = iv_mul(sm_re, invM), iv_mul(sm_im, invM)
            tol_st = Fraction(1, 32)
            check(sz_re[0] > Fraction(13, 16) - tol_st and sz_re[1] < Fraction(13, 16) + tol_st, "stage z_N Re near 13/16")
            check(sz_im[0] > -tol_st and sz_im[1] < tol_st, "stage z_N Im near 0")
            check(sw_re[0] > Fraction(5, 8) - tol_st and sw_re[1] < Fraction(5, 8) + tol_st, "stage w_N Re near 5/8")
            check(sw_im[0] > -tol_st and sw_im[1] < tol_st, "stage w_N Im near 0")
            check(sm_re[0] > Fraction(13, 16) - tol_st and sm_re[1] < Fraction(13, 16) + tol_st, "stage mu_hat(2) Re near 13/16")
            check(sm_im[0] > -tol_st and sm_im[1] < tol_st, "stage mu_hat(2) Im near 0")
            # Strictly separated disk containment & both pinch floors triggered directly on stage L=16!
            szw_re = iv_sub(iv_mul(sz_re, sw_re), iv_mul(sz_im, sw_im))
            szw_im = iv_add(iv_mul(sz_re, sw_im), iv_mul(sz_im, sw_re))
            slhs = iv_add(iv_sq(iv_sub(sm_re, szw_re)), iv_sq(iv_sub(sm_im, szw_im)))
            sz2 = iv_add(iv_sq(sz_re), iv_sq(sz_im))
            sw2 = iv_add(iv_sq(sw_re), iv_sq(sw_im))
            one_iv = (Fraction(1, 1), Fraction(1, 1))
            srhs = iv_mul(iv_sub(one_iv, sz2), iv_sub(one_iv, sw2))
            check(slhs[1] <= srhs[0], "stage witness strictly separated closed-disk containment")
            st_nn_lo = sz2[0] + sw2[0] - Fraction(1, 1)
            check(st_nn_lo > 0 and D_stage_y >= fdiv(st_nn_lo, 4), "stage witness triggers nonnormality floor")
            st_d0 = iv_add(iv_sq(iv_sub(one_iv, szw_re)), iv_sq(iv_sub((Fraction(0, 1), Fraction(0, 1)), szw_im)))
            st_ke_lo = st_d0[0] - srhs[1]
            check(st_ke_lo > 0 and Fraction(1, 1) - D_stage_y >= fdiv(st_ke_lo, 56), "stage witness triggers kernel-exclusion floor")
            witness_checks += 1

    # 2) Exact atomic-limit discrepancy D_T(mu) = 7/8 for mu = (7/8)*delta_0 + (1/16)*(delta_{1/3} + delta_{2/3})
    atomic_sample = [Fraction(0, 1)] * 14 + [Fraction(1, 3), Fraction(2, 3)]
    D_atomic = exact_disc_sample(atomic_sample)
    check(D_atomic == Fraction(7, 8), "atomic limit discrepancy D_T(mu) == 7/8")
    check(Fraction(1, 1) - exact_gap_arc_scan(atomic_sample) == Fraction(7, 8), "circle-arc formula confirms D_T(mu) == 7/8")
    witness_checks += 1

    # 3) Exact asymptotic Fourier coefficients & simultaneous two-sided pinch floors
    w1, w2, w3 = Fraction(3, 4), Fraction(1, 8), Fraction(1, 8)
    z_hat = (w1 + w2) * Fraction(1, 1) + w3 * Fraction(-1, 2)
    w_hat = w1 * Fraction(1, 1) + (w2 + w3) * Fraction(-1, 2)
    mu_hat2 = (w1 + w3) * Fraction(1, 1) + w2 * Fraction(-1, 2)
    check(z_hat == Fraction(13, 16) and w_hat == Fraction(5, 8) and mu_hat2 == Fraction(13, 16), "pinch witness Fourier values")
    nn_exc = z_hat * z_hat + w_hat * w_hat - Fraction(1, 1)
    check(nn_exc == Fraction(13, 256) and nn_exc > 0, "pinch witness nonnormality excess 13/256")
    d_minus_floor = fdiv(nn_exc, 4)
    check(d_minus_floor == Fraction(13, 1024), "pinch witness D^- >= 13/1024")
    ke_exc = fpow(Fraction(1, 1) - z_hat * w_hat, 2) - (Fraction(1, 1) - z_hat * z_hat) * (Fraction(1, 1) - w_hat * w_hat)
    check(ke_exc == Fraction(9, 256) and ke_exc > 0, "pinch witness kernel-exclusion excess 9/256")
    lip_2 = f_max(Fraction(7 * 2 * 2, 1), Fraction(2, 1))
    check(lip_2 == Fraction(28, 1), "pinch witness Lip = 28")
    g_plus_floor = fdiv(ke_exc, Fraction(2, 1) * lip_2)
    check(g_plus_floor == Fraction(9, 14336), "pinch witness 1 - D^+ >= 9/14336")
    disk_lhs = fpow(mu_hat2 - z_hat * w_hat, 2)
    disk_rhs = (Fraction(1, 1) - z_hat * z_hat) * (Fraction(1, 1) - w_hat * w_hat)
    check(disk_lhs == Fraction(6084, 65536) and disk_rhs == Fraction(13572, 65536) and disk_lhs < disk_rhs, "pinch witness inside disk")
    check(d_minus_floor <= D_atomic <= Fraction(1, 1) - g_plus_floor, "pinch witness D_infty = 7/8 pinched strictly in (0, 1)")
    witness_checks += 1

    return (
        disk_checks,
        disk_strict_sep,
        disk_exact_eq,
        fourier_strict,
        nonnorm_triggers,
        kernel_triggers,
        both_triggers,
        boundary_checks,
        witness_checks,
    )


# ---------------------------------------------------------------------------
# Main Driver (Pure-ASCII, LF-Only Deterministic Stdout)
# ---------------------------------------------------------------------------

def main():
    nodes, neg_rej, viol = run_audit_0()
    st_c, te_c, be_c, se_c, ca_c = run_audit_1()
    u_c, env_c, kb_f, eu_p, cl_euler = run_audit_2()
    ap_c, k2_c, l10_st, k2_st, st49_st = run_audit_3()
    dk_c, dk_sep, dk_eq, f_str, nn_t, ke_t, bo_t, bd_c, wit_c = run_audit_4()

    euler_str = ",".join(name + ":" + str(i4) + "/" + str(p4) for name, i4, p4 in cl_euler)
    l10_str = ",".join("b" + str(b) + ":" + str(v[1]) + "/" + str(v[2]) for b, v in sorted(l10_st.items()))
    lines = [
        "PHASE 62 W1-E NEON ZERO-FLOAT VERIFIER: ALL AUDITS PASSED",
        "Audit 0 (AST): nodes=" + str(nodes) + " negatives_rejected=" + str(neg_rej) + " violations=" + str(viol),
        "Audit 1 (Contrast/Parity/Sentinel): static=" + str(st_c) + " telescoping=" + str(te_c)
        + " bernoulli=" + str(be_c) + " sentinel=" + str(se_c) + " cantor=" + str(ca_c),
        "Audit 2 (Grouped-Base & K_b): u_closed=" + str(u_c) + " envelope=" + str(env_c)
        + " kb_fixtures=" + str(kb_f) + " euler_prefixes=" + str(eu_p) + " euler_b4_60=" + euler_str,
        "Audit 3 (Multi-Base/Liouville/K2/Stoneham): approx=" + str(ap_c) + " k2_st_checks=" + str(k2_c)
        + " L10_trans=" + l10_str
        + " K2_b12_c0=" + str(k2_st[0]) + "/" + str(k2_st[1]) + "_T=" + str(k2_st[2])
        + " ST49_b6_c0=" + str(st49_st[0]) + "_T=" + str(st49_st[1]),
        "Audit 4 (Two-Rep Disk Pinch): disk=" + str(dk_c) + "(strict=" + str(dk_sep) + ",sym_eq=" + str(dk_eq) + ")"
        + " fourier_strict=" + str(f_str) + " nonnorm_trig=" + str(nn_t)
        + " kernel_trig=" + str(ke_t) + " both_trig=" + str(bo_t)
        + " boundary_exact=" + str(bd_c) + " witness_checks=" + str(wit_c),
        "TOTAL_EXACT_CHECKS=" + str(CHECK_COUNT) + " FAILURES=" + str(FAILURE_COUNT),
    ]
    out_bytes = ("\n".join(lines) + "\n").encode("ascii")
    sys.stdout.buffer.write(out_bytes)
    sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()
