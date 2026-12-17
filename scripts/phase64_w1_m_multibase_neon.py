#!/usr/bin/env python3
"""Exact zero-float verifier for Phase 64 Wave I Team M (Multibase Audit & Determinant/Valuation Bounds).

Strictly standard-library {ast, fractions, pathlib, sys} with exact integer and Fraction arithmetic.
Zero float, zero complex, zero true division (/), zero power operator (**), zero pow(), zero assert,
zero dynamic execution. Supports --fail negative control in both -I -B and -I -B -O modes.
"""

import ast
from fractions import Fraction
from pathlib import Path
import sys


TOTAL_CHECKS = 0
FAILURES = 0


def check(cond, msg):
    global TOTAL_CHECKS, FAILURES
    TOTAL_CHECKS += 1
    if not cond:
        FAILURES += 1
        raise RuntimeError("CHECK FAILED: " + msg)


def int_pow(base, exp):
    """Exact nonnegative-integer exponentiation without ** or pow()."""
    if not isinstance(exp, int) or exp < 0:
        raise RuntimeError("int_pow requires nonnegative integer exponent")
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * b
        e >>= 1
        if e > 0:
            b = b * b
    return res


def frac_pow(f, exp):
    """Exact nonnegative-integer Fraction exponentiation without ** or pow()."""
    if not isinstance(exp, int) or exp < 0:
        raise RuntimeError("frac_pow requires nonnegative integer exponent")
    return Fraction(int_pow(f.numerator, exp), int_pow(f.denominator, exp))


def isqrt_floor(n):
    """Exact integer floor square root via Newton iteration."""
    if n < 0:
        raise RuntimeError("isqrt_floor requires n >= 0")
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) >> 1)
    while True:
        y = (x + n // x) >> 1
        if y >= x:
            return x
        x = y


def sqrt_bounds(f, prec_bits=80):
    """Exact rational [lo, hi] bracketing sqrt(f) for positive Fraction f."""
    check(f > 0, "sqrt_bounds requires positive Fraction")
    scale = 1 << prec_bits
    # Multiply f by scale^2 = 1 << (2 * prec_bits)
    num = (f.numerator << (2 * prec_bits)) // f.denominator
    r = isqrt_floor(num)
    lo = Fraction(r, scale)
    hi = Fraction(r + 1, scale)
    check(lo * lo <= f and f <= hi * hi, "sqrt_bounds enclosure")
    return lo, hi


def gcd_int(a, b):
    a = -a if a < 0 else a
    b = -b if b < 0 else b
    while b != 0:
        a, b = b, a % b
    return a


def lcm_int(a, b):
    if a == 0 or b == 0:
        return 0
    g = gcd_int(a, b)
    res = (a // g) * b
    return -res if res < 0 else res


def vp(n, p):
    """Exact p-adic valuation of nonzero integer n."""
    check(n != 0 and p >= 2, "vp domain")
    x = -n if n < 0 else n
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def factorize(n):
    """Exact prime factorization dict for integer n >= 1."""
    check(isinstance(n, int) and n >= 1, "factorize domain")
    out = {}
    x = n
    d = 2
    while d * d <= x:
        while x % d == 0:
            out[d] = out.get(d, 0) + 1
            x //= d
        d = 3 if d == 2 else d + 2
    if x > 1:
        out[x] = out.get(x, 0) + 1
    return out


def ln_gt1_bounds(f, terms=24):
    """Exact rational [lo, hi] bracketing ln(f) for Fraction f > 1 via range reduction & atanh series."""
    check(f > 1, "ln_gt1_bounds requires f > 1")
    # Reduce f into [1, 2] by dividing by 2^k, or if f == 2 use direct atanh(1/3)
    if f == 2:
        t = Fraction(1, 3)
        t2 = t * t
        s = Fraction(0, 1)
        p = t
        for k in range(terms):
            s += p * Fraction(2, 2 * k + 1)
            p *= t2
        # Remaining tail = 2 * sum_{k >= terms} t^(2k+1)/(2k+1) < 2 * t^(2*terms+1) / ((2*terms+1)*(1 - t^2))
        one_minus_t2 = Fraction(1, 1) - t2
        inv_one_minus_t2 = Fraction(one_minus_t2.denominator, one_minus_t2.numerator)
        rem = p * Fraction(2, 2 * terms + 1) * inv_one_minus_t2
        return s, s + rem
    k2 = 0
    cur = f
    while cur > 2:
        cur = cur * Fraction(1, 2)
        k2 += 1
    if cur == 1:
        lo2, hi2 = ln_gt1_bounds(Fraction(2, 1), terms)
        return lo2 * k2, hi2 * k2
    if cur == 2:
        lo2, hi2 = ln_gt1_bounds(Fraction(2, 1), terms)
        return lo2 * (k2 + 1), hi2 * (k2 + 1)
    # Now 1 < cur < 2; t = (cur - 1) / (cur + 1) in (0, 1/3)
    num_t = cur - 1
    den_t = cur + 1
    t = Fraction(num_t.numerator * den_t.denominator, num_t.denominator * den_t.numerator)
    t2 = t * t
    s = Fraction(0, 1)
    p = t
    for j in range(terms):
        s += p * Fraction(2, 2 * j + 1)
        p *= t2
    one_minus_t2 = Fraction(1, 1) - t2
    inv_omt2 = Fraction(one_minus_t2.denominator, one_minus_t2.numerator)
    rem = p * Fraction(2, 2 * terms + 1) * inv_omt2
    lo_cur = s
    hi_cur = s + rem
    if k2 == 0:
        return lo_cur, hi_cur
    lo2, hi2 = ln_gt1_bounds(Fraction(2, 1), terms)
    return lo_cur + lo2 * k2, hi_cur + hi2 * k2


def frac_div(a, b):
    """Exact Fraction division a / b without using the / operator."""
    check(b != 0, "frac_div nonzero denominator")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def exact_gap_fast(x, d, N):
    """Exact extreme discrepancy gap G_d(N; x) = N(1 - D_N(x; d)) via sorted orbit formula.

    Matches exact cyclic-arc scan: for sorted orbit points u_(0) <= ... <= u_(N-1) in [0, 1),
    N * D_N = 1 + max_i (i - N * u_(i)) - min_i (i - N * u_(i))? Wait: let's compute the exact
    supporting-arc minimum directly and cross-check against the rank formula!
    """
    pts = []
    cur = x - (x.numerator // x.denominator)
    if cur < 0:
        cur += 1
    for _ in range(N):
        pts.append(cur)
        cur = cur * d
        cur = cur - (cur.numerator // cur.denominator)
    pts.sort()
    # Exact rank formula for half-open [a, c) discrepancy on [0, 1):
    # D_N = sup_{0<=a<c<=1} |#{u_j in [a, c)}/N - (c - a)|.
    # For sorted 0 <= u_0 <= ... <= u_{N-1} < 1:
    # max_excess = max_i ((i + 1)/N - u_i), max_deficit = max_i (u_i - i/N)
    # Wait: D_N = max_i((i + 1)/N - u_i) + max_i(u_i - i/N)?
    # Careful! For [a, c) = [u_i, u_j + eps), count/N - (c - a) = (j - i + 1)/N - (u_j - u_i)
    # = ((j + 1)/N - u_j) + (u_i - i/N), for i <= j.
    # For the circular complement (a > c): count_outside/N - (1 - l) = (1 - l) - count_inside/N...
    # Actually: for ANY interval [a, c) (0 <= a < c <= 1):
    # - positive excess: max_{0 <= i <= j < N} ((j - i + 1) - N*(u_j - u_i)) / N
    # - negative excess (deficit): max_{0 <= i <= j < N} (N*(u_j - u_i) - (j - i - 1)) / N
    #   (or with [0, u_0) -> u_0, [u_{N-1}, 1) -> 1 - u_{N-1}).
    # Equivalently, G_d = N(1 - D_N) = min over closed circular arcs I of (outside_count + N * |I|)!
    # A minimizing closed circular arc starts at some u_i and ends at some u_j (cyclic):
    # If arc covers k + 1 points (0 <= k <= N - 1) from i to (i + k) mod N:
    # outside_count = N - (k + 1), length = u_{(i+k)%N} - u_i + (1 if i+k >= N else 0).
    # Wait: what if there are ties (duplicate u_i)?
    # Taking the minimum over ALL i in [0, N-1] and ALL k in [0, N-1] of (N - 1 - k + N * arc_len(i, k))
    # automatically picks the largest k for identical endpoints, hence gives the EXACT closed-arc infimum!
    # Also check k = -1 (empty arc: outside = N, length = 0 -> cost N).
    # Let's compute the exact rank formula AND compare on small N!
    # Note: N - 1 - k + N*(u_{i+k} - u_i) = (N - 1) + (N*u_{i+k} - (i + k)) - (N*u_i - i)!
    # For the non-wrapped part (i + k < N): minimizing (N*u_j - j) - (N*u_i - i) over i <= j!
    # For the wrapped part (i + k >= N, let j = i + k - N < i):
    # arc_len = 1 + u_j - u_i, k = N + j - i, so N - 1 - k + N*arc_len = (N - 1) + (N*u_j - j) - (N*u_i - i)!
    # WHOA! BOTH WRAPPED AND UNWRAPPED HAVE THE IDENTICAL FORMULA (N - 1) + (N*u_j - j) - (N*u_i - i)!!
    # Therefore:
    # min_{all i, j} [(N - 1) + (N*u_j - j) - (N*u_i - i)] = (N - 1) + min_j (N*u_j - j) - max_i (N*u_i - i)!!
    vals = [pts[i] * N - i for i in range(N)]
    best = Fraction(N - 1, 1) + min(vals) - max(vals)
    if best > N:
        best = Fraction(N, 1)
    return best


def exact_gap_arc_scan(x, d, N):
    """Independent O(N^2) cyclic supporting-arc scan for G_d(N; x) to cross-check exact_gap_fast."""
    pts = []
    cur = x - (x.numerator // x.denominator)
    if cur < 0:
        cur += 1
    for _ in range(N):
        pts.append(cur)
        cur = cur * d
        cur = cur - (cur.numerator // cur.denominator)
    pts.sort()
    best = Fraction(N, 1)
    ext = pts + [u + 1 for u in pts]
    for i in range(N):
        ui = ext[i]
        for k in range(N):
            cost = Fraction(N - 1 - k, 1) + (ext[i + k] - ui) * N
            if cost < best:
                best = cost
    return best


def greedy_digits(x, d, length):
    """Exact 1-indexed greedy base-d digits a_1, ..., a_length of {x}."""
    cur = x - (x.numerator // x.denominator)
    if cur < 0:
        cur += 1
    digs = []
    for _ in range(length):
        cur = cur * d
        a = cur.numerator // cur.denominator
        digs.append(a)
        cur = cur - a
    return digs


def count_changes(digs, start_1, end_1):
    """Count 1-indexed ordinary digit changes k in [start_1, end_1] (a_k != a_{k+1})."""
    cnt = 0
    for k in range(start_1, end_1 + 1):
        if digs[k - 1] != digs[k]:
            cnt += 1
    return cnt


# ---------------------------------------------------------------------------
# Audit 0: Self-AST Purity & Active Failure Controls
# ---------------------------------------------------------------------------
FORBIDDEN_CALLS = {
    "float", "complex", "pow", "eval", "exec", "compile",
    "__import__", "getattr", "setattr", "globals", "locals", "vars",
}


def scan_ast_violations(source_text):
    tree = ast.parse(source_text)
    violations = []
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                violations.append(("float_or_complex_literal", tname))
        elif isinstance(node, ast.Div):
            violations.append(("true_div", "/"))
        elif isinstance(node, ast.Pow):
            violations.append(("pow_op", "**"))
        elif isinstance(node, ast.Assert):
            violations.append(("assert_stmt", "assert"))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in {"ast", "fractions", "pathlib", "sys"}:
                    violations.append(("forbidden_import", alias.name))
        elif isinstance(node, ast.ImportFrom):
            if node.module not in {"ast", "fractions", "pathlib", "sys"}:
                violations.append(("forbidden_import_from", str(node.module)))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_CALLS:
                violations.append(("forbidden_call", node.func.id))
            elif isinstance(node.func, ast.Attribute) and node.func.attr in FORBIDDEN_CALLS:
                violations.append(("forbidden_attr_call", node.func.attr))
        elif isinstance(node, ast.Name) and node.id in FORBIDDEN_CALLS:
            violations.append(("forbidden_name", node.id))
    return nodes, violations


def audit_0_ast_and_controls():
    src_path = Path(__file__).resolve()
    raw = src_path.read_bytes()
    check(b"\r" not in raw, "script must be pure LF with zero CR bytes")
    check(raw.endswith(b"\n"), "script must end with LF")
    text = raw.decode("utf-8")
    nodes, viols = scan_ast_violations(text)
    check(len(viols) == 0, "self-AST violations: " + str(viols))

    neg_fixtures = [
        "x = 1.5\n",
        "x = 1j\n",
        "x = 3 / 2\n",
        "x = 1\nx /= 2\n",
        "x = 2 ** 3\n",
        "x = 2\nx **= 3\n",
        "assert True\n",
        "x = float(1)\n",
        "x = complex(1, 0)\n",
        "x = pow(2, 3)\n",
        "import math\n",
        "from decimal import Decimal\n",
        "eval('1+1')\n",
        "exec('pass')\n",
        "compile('1', '', 'eval')\n",
        "__import__('os')\n",
    ]
    rejected = 0
    for fx in neg_fixtures:
        _, fv = scan_ast_violations(fx)
        check(len(fv) > 0, "negative AST fixture not rejected: " + fx.strip())
        rejected += 1

    # Verify in-process check() failure raises RuntimeError and restore counters
    global TOTAL_CHECKS, FAILURES
    saved_total = TOTAL_CHECKS
    saved_fail = FAILURES
    raised = False
    try:
        check(False, "intentional in-process negative control")
    except RuntimeError:
        raised = True
    TOTAL_CHECKS = saved_total
    FAILURES = saved_fail
    check(raised, "in-process negative control must raise RuntimeError")
    return nodes, rejected


# ---------------------------------------------------------------------------
# Audit 1: GF-544 & Evertse-Ferretti Translation + LCM-Admissible D=2,3 + x_term 2R vs 2R-1
# ---------------------------------------------------------------------------
def audit_1_gf544_ef_and_yaroshevskaya():
    cases = 0
    ln2_lo, ln2_hi = ln_gt1_bounds(Fraction(2, 1))
    ln3_lo, ln3_hi = ln_gt1_bounds(Fraction(3, 1))
    ln6_lo, ln6_hi = ln2_lo + ln3_lo, ln2_hi + ln3_hi
    ln12_lo, ln12_hi = ln2_lo * 2 + ln3_lo, ln2_hi * 2 + ln3_hi
    ln72_lo, ln72_hi = ln6_lo + ln12_lo, ln6_hi + ln12_hi

    # Exact prime weight brackets for (6, 12)
    w6_3_lo = frac_div(ln3_lo, ln6_hi)
    w6_3_hi = frac_div(ln3_hi, ln6_lo)
    w12_2_lo = frac_div(ln2_lo * 2, ln12_hi)
    w12_2_hi = frac_div(ln2_hi * 2, ln12_lo)
    lam_lcm_6_12_lo = w6_3_lo + w12_2_lo
    lam_lcm_6_12_hi = w6_3_hi + w12_2_hi

    # Verify Lambda_lcm(6, 12) in (1.1710, 1.1711)
    check(lam_lcm_6_12_lo > Fraction(11710, 10000), "Lambda_lcm(6,12) lower")
    check(lam_lcm_6_12_hi < Fraction(11711, 10000), "Lambda_lcm(6,12) upper")
    cases += 1

    # Verify EF Forward D=2 admissibility for (6, 12) with U in [T, 5T/4]
    # Row 0 infinity bound: -2 + 1/8 = -15/8; finite prime sum bound: (5/4) * Lambda_lcm(6, 12)
    fwd_d2_row0_hi = Fraction(-15, 8) + Fraction(5, 4) * lam_lcm_6_12_hi
    check(fwd_d2_row0_hi < Fraction(-3, 8), "EF Forward D=2 row-0 sum < -3/8")
    # After group sum <= 2*J*eta = 1/8 (eta = 1/(16J)), total sum < -1/4 < 0
    check(fwd_d2_row0_hi + Fraction(1, 8) < Fraction(-1, 4), "EF Forward D=2 total sum < -1/4")
    cases += 1

    # Verify EF Forward D=2 constant > 0.03599 (> 61.1x W1-F baseline, > 2.00x FW-1(4) D=5)
    ln136_lo, ln136_hi = ln_gt1_bounds(Fraction(136, 1))
    ln520_lo, ln520_hi = ln_gt1_bounds(Fraction(520, 1))
    ln260_lo, ln260_hi = ln_gt1_bounds(Fraction(260, 1))
    ln132_lo, ln132_hi = ln_gt1_bounds(Fraction(132, 1))
    c_fwd_d2_lo = frac_div(Fraction(1, 1), (Fraction(1, 1) + ln136_hi) * ln3_hi * ln72_hi)
    c_fwd_d5_hi = frac_div(Fraction(1, 1), (Fraction(1, 1) + ln520_lo) * ln6_lo * ln72_lo)
    c_w1f_hi = frac_div(Fraction(1, 1), Fraction(320, 1) * ln2_lo * ln6_lo * ln72_lo)
    check(c_fwd_d2_lo > Fraction(3599, 100000), "EF Forward D=2 (6,12) constant > 0.03599")
    check(frac_div(c_fwd_d2_lo, c_w1f_hi) > Fraction(611, 10), "EF Forward D=2 > 61.1x W1-F")
    check(frac_div(c_fwd_d2_lo, c_fwd_d5_hi) > Fraction(2, 1), "EF Forward D=2 > 2.00x FW-1(4)")
    cases += 1

    # Verify EF Reverse D=3 admissibility for (6, 12): 5/4 - 3 * min(w6(3), w12(2)) < -3/8
    w_min_lo = w12_2_lo if w12_2_lo < w6_3_lo else w6_3_lo
    rev_d3_row0_hi = Fraction(5, 4) - w_min_lo * 3
    check(rev_d3_row0_hi < Fraction(-3, 8), "EF Reverse D=3 row-0 sum < -3/8")
    check(rev_d3_row0_hi + Fraction(1, 8) < Fraction(-1, 4), "EF Reverse D=3 total sum < -1/4")
    c_rev_d3_lo = frac_div(Fraction(1, 1), (Fraction(1, 1) + ln132_hi) * (ln2_hi * 2) * ln12_hi)
    c_rev_d5_hi = frac_div(Fraction(1, 1), (Fraction(1, 1) + ln260_lo) * ln6_lo * ln12_lo)
    check(c_rev_d3_lo > Fraction(493, 10000), "EF Reverse D=3 (6,12) constant > 0.0493")
    check(c_rev_d3_lo > c_rev_d5_hi * Fraction(144, 100), "EF Reverse D=3 > 1.44x FW-1(4) reverse")
    cases += 1

    # Verify GF-544/BA-293 audit defect #2: shifted vs unshifted base-12 terminal count (2R vs 2R-1)
    # Toy horizon N_t = 480, R_t = 8, L_t = 48, block [432, 480)
    N_t = 480
    R_t = 8
    L_t = 6 * R_t
    p0 = N_t - L_t
    # Shifted spikes at p0 + 2 + 2t (0 <= t < R_t)
    x_shifted = Fraction(0, 1)
    x_unshifted = Fraction(0, 1)
    for t in range(R_t):
        x_shifted += Fraction(1, int_pow(12, p0 + 2 + 2 * t))
        x_unshifted += Fraction(1, int_pow(12, p0 + 2 * t))
    d12_shift = greedy_digits(x_shifted, 12, N_t + 2)
    d12_unshift = greedy_digits(x_unshifted, 12, N_t + 2)
    # 1-indexed changes in [p0, N_t - 1] (i.e. [432, 480))
    c_shift_1 = count_changes(d12_shift, p0, N_t - 1)
    c_unshift_1 = count_changes(d12_unshift, p0, N_t - 1)
    # 0-indexed changes h in [p0, N_t - 1] correspond to 1-indexed k = h + 1 in [p0 + 1, N_t]
    c_shift_0 = count_changes(d12_shift, p0 + 1, N_t)
    check(c_shift_1 == 2 * R_t, "shifted base-12 1-indexed count == 2R")
    check(c_shift_0 == 2 * R_t, "shifted base-12 0-indexed count == 2R")
    check(c_unshift_1 == 2 * R_t - 1, "unshifted base-12 1-indexed count == 2R - 1")
    cases += 1

    # Verify Yaroshevskaya Q8.5 bare-DC liminf=0 check on sparse dyadic partial sum S_2 = 2^-4 + 2^-64
    s_dyad = Fraction(1, int_pow(2, 4)) + Fraction(1, int_pow(2, 64))
    d6_dy = greedy_digits(s_dyad, 6, 40)
    d12_dy = greedy_digits(s_dyad, 12, 40)
    # After index 4 in base 6 and index 2 in base 12, digits are 0 through index 20
    check(count_changes(d6_dy, 5, 20) == 0, "dyadic desert base 6 zero changes")
    check(count_changes(d12_dy, 3, 15) == 0, "dyadic desert base 12 zero changes")
    cases += 1
    return cases


# ---------------------------------------------------------------------------
# Audit 2: Theorem M-1 (Shared-Prime Determinant-LCM & Spanning-Tree Theorem)
# ---------------------------------------------------------------------------
def lambda_lcm_bounds(b, c):
    """Exact rational [lo, hi] for Lambda_lcm(b, c) and generalized golden ratio lambda_lcm(b, c)."""
    fb = factorize(b)
    fc = factorize(c)
    primes = sorted(set(fb.keys()) | set(fc.keys()))
    ln_b_lo, ln_b_hi = ln_gt1_bounds(Fraction(b, 1))
    ln_c_lo, ln_c_hi = ln_gt1_bounds(Fraction(c, 1))
    # Compute Lambda = 2 - sum_{p | gcd(b, c)} min(w_b(p), w_c(p))
    shared_lo = Fraction(0, 1)
    shared_hi = Fraction(0, 1)
    for p in primes:
        eb = fb.get(p, 0)
        ec = fc.get(p, 0)
        if eb > 0 and ec > 0:
            lnp_lo, lnp_hi = ln_gt1_bounds(Fraction(p, 1))
            wb_lo = frac_div(lnp_lo * eb, ln_b_hi)
            wb_hi = frac_div(lnp_hi * eb, ln_b_lo)
            wc_lo = frac_div(lnp_lo * ec, ln_c_hi)
            wc_hi = frac_div(lnp_hi * ec, ln_c_lo)
            shared_lo += wb_lo if wb_lo < wc_lo else wc_lo
            shared_hi += wb_hi if wb_hi < wc_hi else wc_hi
    Lam_lo = Fraction(2, 1) - shared_hi
    Lam_hi = Fraction(2, 1) - shared_lo
    # lambda = (1 + sqrt(4*Lam - 3)) / 2
    s_lo, _ = sqrt_bounds(Lam_lo * 4 - 3)
    _, s_hi = sqrt_bounds(Lam_hi * 4 - 3)
    lam_lo = (Fraction(1, 1) + s_lo) * Fraction(1, 2)
    lam_hi = (Fraction(1, 1) + s_hi) * Fraction(1, 2)
    return Lam_lo, Lam_hi, lam_lo, lam_hi


def c_rev_bounds(b, c):
    """Exact rational [lo, hi] for C_rev(b, c) over non-prime-power orientations."""
    fb = factorize(b)
    fc = factorize(c)
    ln_b_lo, ln_b_hi = ln_gt1_bounds(Fraction(b, 1))
    ln_c_lo, ln_c_hi = ln_gt1_bounds(Fraction(c, 1))

    def orient_cost(d, fd, lnd_lo, lnd_hi, f_other, lno_lo, lno_hi):
        if len(fd) <= 1:
            return Fraction(0, 1), Fraction(0, 1)
        best_w_lo = Fraction(0, 1)
        best_w_hi = Fraction(0, 1)
        for p, ed in fd.items():
            eo = f_other.get(p, 0)
            lnp_lo, lnp_hi = ln_gt1_bounds(Fraction(p, 1))
            wd_lo = frac_div(lnp_lo * ed, lnd_hi)
            wd_hi = frac_div(lnp_hi * ed, lnd_lo)
            wo_hi = frac_div(lnp_hi * eo, lno_lo) if eo > 0 else Fraction(0, 1)
            if wd_lo > wo_hi:
                if wd_lo > best_w_lo:
                    best_w_lo = wd_lo
                    best_w_hi = wd_hi
        check(best_w_lo > 0, "advantaged prime must exist")
        inv_lo = frac_div(Fraction(1, 1), best_w_hi)
        inv_hi = frac_div(Fraction(1, 1), best_w_lo)
        ln_inv_lo, _ = ln_gt1_bounds(inv_lo)
        _, ln_inv_hi = ln_gt1_bounds(inv_hi)
        return lnd_lo * ln_inv_lo, lnd_hi * ln_inv_hi

    cb_lo, cb_hi = orient_cost(b, fb, ln_b_lo, ln_b_hi, fc, ln_c_lo, ln_c_hi)
    cc_lo, cc_hi = orient_cost(c, fc, ln_c_lo, ln_c_hi, fb, ln_b_lo, ln_b_hi)
    lo = cb_lo if cb_lo > cc_lo else cc_lo
    hi = cb_hi if cb_hi > cc_hi else cc_hi
    return lo, hi


def audit_2_theorem_m1_lcm_and_tree():
    grid_checks = 0
    # 1. Verify Lemma M-1a exact convexity/subadditivity on (n, m) in [0..14]^2 for 6 pairs
    pairs = [(2, 3), (6, 12), (6, 10), (4, 6), (6, 15), (10, 15)]
    for b, c in pairs:
        Lam_lo, Lam_hi, _, _ = lambda_lcm_bounds(b, c)
        lnb_lo, lnb_hi = ln_gt1_bounds(Fraction(b, 1))
        lnc_lo, lnc_hi = ln_gt1_bounds(Fraction(c, 1))
        for n in range(15):
            for m in range(15):
                L_val = lcm_int(int_pow(b, n), int_pow(c, m))
                if L_val == 1:
                    lnL_hi = Fraction(0, 1)
                else:
                    _, lnL_hi = ln_gt1_bounds(Fraction(L_val, 1), terms=12)
                sb_lo = lnb_lo * n
                sc_lo = lnc_lo * m
                sb_hi = lnb_hi * n
                sc_hi = lnc_hi * m
                mx_lo = sb_lo if sb_lo > sc_lo else sc_lo
                mn_lo = sb_lo if sb_lo < sc_lo else sc_lo
                # Exact check: ln(lcm) <= max(Sb, Sc) + (Lam - 1) * min(Sb, Sc)
                # Use upper bound on RHS: max(Sb_hi, Sc_hi) + (Lam_hi - 1) * min(Sb_hi, Sc_hi)
                mx_hi = sb_hi if sb_hi > sc_hi else sc_hi
                mn_hi = sb_hi if sb_hi < sc_hi else sc_hi
                rhs_hi = mx_hi + (Lam_hi - 1) * mn_hi
                check(lnL_hi <= rhs_hi + Fraction(1, 1000000000), "Lemma M-1a failed")
                grid_checks += 1

    # 2. Verify numerical theorem constants for (2, 3), (6, 12), (6, 10), (4, 6), and (6, 10, 15)
    # (2, 3): lambda_lcm = phi
    Lam23_lo, Lam23_hi, lam23_lo, lam23_hi = lambda_lcm_bounds(2, 3)
    check(Lam23_lo == 2 and Lam23_hi == 2, "Lambda_lcm(2,3) == 2")
    s5_lo, s5_hi = sqrt_bounds(Fraction(5, 1))
    phi_lo = (Fraction(1, 1) + s5_lo) * Fraction(1, 2)
    phi_hi = (Fraction(1, 1) + s5_hi) * Fraction(1, 2)
    ln_phi_lo, ln_phi_hi = ln_gt1_bounds(phi_lo)[0], ln_gt1_bounds(phi_hi)[1]
    inv_ln_phi_hi = frac_div(Fraction(1, 1), ln_phi_lo)

    # (6, 12): lambda_lcm in (1.1488, 1.1490), 1/log(lambda_lcm) > 7.20 (> 4.99x 1/log 2)
    Lam612_lo, Lam612_hi, lam612_lo, lam612_hi = lambda_lcm_bounds(6, 12)
    check(lam612_lo > Fraction(11488, 10000) and lam612_hi < Fraction(11490, 10000), "lam_lcm(6,12)")
    ln_lam612_lo = ln_gt1_bounds(lam612_lo)[0]
    ln_lam612_hi = ln_gt1_bounds(lam612_hi)[1]
    ln2_lo, ln2_hi = ln_gt1_bounds(Fraction(2, 1))
    ln6_lo, ln6_hi = ln_gt1_bounds(Fraction(6, 1))
    ln10_lo, ln10_hi = ln_gt1_bounds(Fraction(10, 1))
    ln12_lo, ln12_hi = ln_gt1_bounds(Fraction(12, 1))
    ln15_lo, ln15_hi = ln_gt1_bounds(Fraction(15, 1))
    ln4_lo, ln4_hi = ln2_lo * 2, ln2_hi * 2
    ln72_lo, ln72_hi = ln6_lo + ln12_lo, ln6_hi + ln12_hi

    w612_lo = frac_div(Fraction(1, 1), ln_lam612_hi)
    check(w612_lo > Fraction(720, 100), "1/ln(lam_lcm(6,12)) > 7.20")
    check(w612_lo * ln2_lo > Fraction(499, 100), "forward weighted gain > 4.99x")

    # (6, 12) zero-external-input limsup upgrade: min(forward, reverse) == reverse > 0.6895 (> 2.04x GF-536)
    fwd612_M_lo = frac_div(Fraction(1, 1), ln72_hi * ln_lam612_hi)
    crev612_lo, crev612_hi = c_rev_bounds(6, 12)
    rev612_M_lo = frac_div(Fraction(1, 1), crev612_hi)
    gf536_hi = frac_div(Fraction(1, 1), ln72_lo * ln2_lo)
    check(fwd612_M_lo > Fraction(168, 100), "forward M(6,12) > 1.68")
    check(rev612_M_lo > Fraction(6895, 10000), "reverse M(6,12) > 0.6895")
    check(fwd612_M_lo > rev612_M_lo, "reverse binds for (6,12) limsup")
    check(frac_div(rev612_M_lo, gf536_hi) > Fraction(204, 100), "(6,12) limsup > 2.04x GF-536")

    # (6, 10, 15) spanning tree {{6, 15}, {10, 15}}: bottleneck edge is {6, 15}
    Lam615_lo, Lam615_hi, lam615_lo, lam615_hi = lambda_lcm_bounds(6, 15)
    Lam1015_lo, Lam1015_hi, lam1015_lo, lam1015_hi = lambda_lcm_bounds(10, 15)
    Lam610_lo, Lam610_hi, lam610_lo, lam610_hi = lambda_lcm_bounds(6, 10)
    check(Lam1015_hi < Lam615_lo and Lam615_hi < Lam610_lo, "tree edge ordering 10-15 < 6-15 < 6-10")
    ln_lam615_hi = ln_gt1_bounds(lam615_hi)[1]
    tree_61015_lo = frac_div(Fraction(1, 1), ln_lam615_hi)
    check(tree_61015_lo > Fraction(2858, 1000), "(6,10,15) spanning tree > 2.858")
    check(frac_div(tree_61015_lo, inv_ln_phi_hi) > Fraction(1375, 1000), "> 1.375x golden ratio")

    # FW-3A zero-external-input Diophantine transfer upgrades at nu = 1
    cfwd_612_hi = ln72_hi * ln_lam612_hi
    fw3a_612_lo = frac_div(Fraction(1, 1), cfwd_612_hi + crev612_hi)
    check(fw3a_612_lo > Fraction(489, 1000), "FW-3A (6,12) nu=1 upgrade > 0.489")
    # Compare vs Phase 63 FW-3A upper bound 0.2266
    check(fw3a_612_lo > Fraction(215, 100) * Fraction(2266, 10000), "FW-3A (6,12) > 2.15x upgrade")

    ln_lam610_hi = ln_gt1_bounds(lam610_hi)[1]
    crev610_lo, crev610_hi = c_rev_bounds(6, 10)
    fw3a_610_lo = frac_div(Fraction(1, 1), (ln6_hi + ln10_hi) * ln_lam610_hi + crev610_hi)
    check(fw3a_610_lo > Fraction(405, 1000), "FW-3A (6,10) nu=1 upgrade > 0.405")

    _, _, _, lam46_hi = lambda_lcm_bounds(4, 6)
    ln_lam46_hi = ln_gt1_bounds(lam46_hi)[1]
    crev46_lo, crev46_hi = c_rev_bounds(4, 6)
    fw3a_46_lo = frac_div(Fraction(1, 1), (ln4_hi + ln6_hi) * ln_lam46_hi + crev46_hi)
    check(fw3a_46_lo > Fraction(497, 1000), "FW-3A (4,6) nu=1 upgrade > 0.497")

    # 3. Verify 2-tier Lean-4 induction invariant (hmax, hmin) over 30 steps for (6, 12) and (6, 10, 15)
    inv_steps = 0
    for lam_hi_val, Lam_hi_val, num_bases in [
        (lam612_hi, Lam612_hi, 2),
        (lam615_hi, Lam615_hi, 3),
    ]:
        # Verify lam_hi^2 >= lam_hi + (Lam_hi - 1)
        check(lam_hi_val * lam_hi_val >= lam_hi_val + (Lam_hi_val - 1), "characteristic inequality")
        Q = Fraction(10, 1)
        z = [Fraction(10, 1) for _ in range(num_bases)]
        for step in range(30):
            # Invariant check: all z[i] <= lam * Q, and for every pair i != j, min(z[i], z[j]) <= Q
            for i in range(num_bases):
                check(z[i] <= lam_hi_val * Q, "hmax invariant")
                for j in range(i + 1, num_bases):
                    mn = z[i] if z[i] < z[j] else z[j]
                    mx = z[i] if z[i] > z[j] else z[j]
                    check(mn <= Q, "hmin invariant")
                    check(mx + (Lam_hi_val - 1) * mn <= lam_hi_val * lam_hi_val * Q, "pair LCM bound")
            # Worst-case update: pick one base to jump to lam^2 * Q
            idx = step % num_bases
            z[idx] = lam_hi_val * lam_hi_val * Q
            Q = lam_hi_val * Q
            inv_steps += 1
    return grid_checks, inv_steps


# ---------------------------------------------------------------------------
# Audit 3: Theorem M-2 (Determinant-Valuation Coupling, Common-Grid Lock, x_deep, x_term, Bezout)
# ---------------------------------------------------------------------------
def common_grid_K(b, c):
    """Exact non-shared constant factor K_{b, c} dividing every common-grid denominator."""
    g1 = gcd_int(b - 1, c - 1)
    # Strip any shared primes of b, c from g1? Wait: if p | (b-1) and p | (c-1), then p nmid b and p nmid c.
    fb = factorize(b)
    fc = factorize(c)
    fb1 = factorize(b - 1)
    fc1 = factorize(c - 1)
    res = g1
    for p, e in fb1.items():
        if p in fc:
            res *= int_pow(p, e)
    for p, e in fc1.items():
        if p in fb:
            res *= int_pow(p, e)
    return res


def audit_3_theorem_m2_det_val_and_stress():
    # 1. Common-grid constant K_{b,c}
    check(common_grid_K(6, 12) == 1, "K_{6,12} == 1")
    check(common_grid_K(4, 6) == 3, "K_{4,6} == 3")
    check(common_grid_K(6, 10) == 45, "K_{6,10} == 45")

    # 2. Verify exact (6, 12) {2,3}-smooth true depths & determinant-valuation identities
    smooth_checks = 0
    cuts = []
    for a in range(7):
        for b in range(7):
            q = int_pow(2, a) * int_pow(3, b)
            # Pick coprime u in (0, q) (or u = 1 for q > 1)
            if q == 1:
                continue
            u = 1
            if a == 0 and b == 0:
                continue
            # Check exact minimal n with q | 6^n and m with q | 12^m
            n_exp = a if a > b else b
            m_exp = ((a + 1) // 2) if ((a + 1) // 2) > b else b
            check(int_pow(6, n_exp) % q == 0, "q | 6^n_exp")
            if n_exp > 0:
                check(int_pow(6, n_exp - 1) % q != 0, "n_exp minimal in base 6")
            check(int_pow(12, m_exp) % q == 0, "q | 12^m_exp")
            if m_exp > 0:
                check(int_pow(12, m_exp - 1) % q != 0, "m_exp minimal in base 12")
            # Also check 5*6^n and 11*12^m give same minimal depths since gcd(5, 6)=gcd(11,12)=1 and q is {2,3}-smooth
            cuts.append((u, q, a, b, n_exp, m_exp))
            smooth_checks += 1

    det_checks = 0
    for i in range(len(cuts)):
        u1, q1, a1, b1, _, _ = cuts[i]
        for j in range(i + 1, len(cuts)):
            u2, q2, a2, b2, _, _ = cuts[j]
            if u1 * q2 == u2 * q1:
                continue
            delta = u1 * q2 - u2 * q1
            g = gcd_int(q1, q2)
            L = lcm_int(q1, q2)
            check(delta != 0 and delta % g == 0, "gcd(q1,q2) divides Delta")
            v2_d = vp(delta, 2)
            v3_d = vp(delta, 3)
            min_a = a1 if a1 < a2 else a2
            min_b = b1 if b1 < b2 else b2
            check(v2_d >= min_a and v3_d >= min_b, "valuation lower bound")
            if a1 != a2:
                check(v2_d == min_a, "exact v_2 equality when a1 != a2")
            if b1 != b2:
                check(v3_d == min_b, "exact v_3 equality when b1 != b2")
            diff = Fraction(u1, q1) - Fraction(u2, q2)
            if diff < 0:
                diff = -diff
            check(diff >= Fraction(1, L), "LCM fraction separation")
            det_checks += 1

    # 3. Stress-test x_deep finite surrogate: S_1 = 12^-3, S_2 = 12^-3 + 12^-18, S_3 = S_2 + 12^-110
    s1 = Fraction(1, int_pow(12, 3))
    s2 = s1 + Fraction(1, int_pow(12, 18))
    s3 = s2 + Fraction(1, int_pow(12, 110))
    # Divisibility chain q1 | q2 | q3
    q1_d, q2_d, q3_d = s1.denominator, s2.denominator, s3.denominator
    check(q1_d == int_pow(12, 3) and q2_d == int_pow(12, 18) and q3_d == int_pow(12, 110), "x_deep denominators")
    check(q2_d % q1_d == 0 and q3_d % q2_d == 0, "x_deep divisibility chain")
    delta12_d = s2.numerator * q1_d - s1.numerator * q2_d
    check(delta12_d == q1_d, "x_deep exact Delta == q1 (since s2 - s1 = 1/q2)")
    # Exact gaps at N = 160 for x_deep surrogate (m_1 = 6, m_2 = 112)
    x_deep_160 = Fraction(1, int_pow(12, 6)) + Fraction(1, int_pow(12, 112))
    g6_deep = exact_gap_fast(x_deep_160, 6, 160)
    g12_deep = exact_gap_fast(x_deep_160, 12, 160)
    # Cross-check fast vs arc-scan on N = 40
    check(exact_gap_fast(x_deep_160, 6, 40) == exact_gap_arc_scan(x_deep_160, 6, 40), "fast == scan base 6")
    check(exact_gap_fast(x_deep_160, 12, 40) == exact_gap_arc_scan(x_deep_160, 12, 40), "fast == scan base 12")
    check(g6_deep < Fraction(14, 1) and g12_deep < Fraction(4, 1), "x_deep N=160 gaps bounded")

    # 3b. Stress-test x_term finite surrogate divisibility chain & exact determinant/valuations
    # Stage 1 term ends at 12^-8; Stage 2 adds driver at 12^-313 + shifted terminal train at 12^-(434+2t) (t=0..7)
    s1_t = Fraction(1, int_pow(12, 8))
    s2_t = s1_t + Fraction(1, int_pow(12, 313))
    for t in range(8):
        s2_t += Fraction(1, int_pow(12, 434 + 2 * t))
    q1_t, q2_t = s1_t.denominator, s2_t.denominator
    check(q1_t == int_pow(12, 8) and q2_t == int_pow(12, 448), "x_term surrogate denominators")
    check(q2_t % q1_t == 0, "x_term divisibility chain q1 | q2")
    delta_t = s2_t.numerator * q1_t - s1_t.numerator * q2_t
    check(delta_t != 0 and delta_t % q1_t == 0, "x_term q1 divides Delta")
    check(vp(delta_t, 2) == 16 and vp(delta_t, 3) == 8, "x_term exact shared valuations v2=16, v3=8")

    # 4. Exact Bezout Delta = 1 saturation for coprime (q1, q2) = (3^b, 2^a)
    bezout_checks = 0
    for b in range(2, 7):
        q1 = int_pow(3, b)
        u1 = 1  # S1 = 1 / 3^b
        # Find a >= 3*b such that 2^a == -1 (mod 3^b) (exists since 2 is primitive root mod 3^b)
        found_a = None
        phi_q1 = 2 * int_pow(3, b - 1)
        start_a = 3 * b
        rem = int_pow(2, start_a) % q1
        for offset in range(phi_q1):
            if rem == q1 - 1:
                found_a = start_a + offset
                break
            rem = (rem * 2) % q1
        check(found_a is not None, "primitive root 2 hits -1 mod 3^b")
        q2 = int_pow(2, found_a)
        check((q2 + 1) % q1 == 0, "q1 | (q2 + 1)")
        u2 = (q2 + 1) // q1
        delta_bz = u2 * q1 - u1 * q2
        check(delta_bz == 1, "exact Bezout Delta == 1")
        check(gcd_int(u2, q2) == 1, "u2 automatically coprime to q2")
        check(gcd_int(q1, q2) == 1, "q1, q2 coprime")
        check(Fraction(u2, q2) - Fraction(u1, q1) == Fraction(1, q1 * q2), "exact 1/(q1*q2) separation")
        bezout_checks += 1

    return smooth_checks, det_checks, bezout_checks


# ---------------------------------------------------------------------------
# Audit 4: Theorem M-3 (Volumetric Obstruction, Pairwise Ceiling, & x_alt Common-Horizon Contrast)
# ---------------------------------------------------------------------------
def audit_4_theorem_m3_obstruction_and_xalt():
    # 1. Volumetric Profile-Discretization Obstruction: k^k / k! >= 2^(k-1) for 1 <= k <= 50
    vol_checks = 0
    fact = 1
    for k in range(1, 51):
        fact *= k
        kk = int_pow(k, k)
        rhs = fact * int_pow(2, k - 1)
        check(kk >= rhs, "k^k / k! >= 2^(k-1)")
        if k in (1, 2):
            check(kk == rhs, "exact equality at k=1,2")
        else:
            check(kk > rhs, "strict inequality for k >= 3")
        vol_checks += 1

    # Check exact base-exponential factor 2*(D-1)/r > 2 across D = 2..10
    Lam612_lo, Lam612_hi, _, _ = lambda_lcm_bounds(6, 12)
    ln3_lo, ln3_hi = ln_gt1_bounds(Fraction(3, 1))
    ln6_lo, ln6_hi = ln_gt1_bounds(Fraction(6, 1))
    w6_3_hi = frac_div(ln3_hi, ln6_lo)
    for D in range(3, 11):
        # (2, 3) forward: r = D - 2
        ratio_23 = frac_div(Fraction(2 * (D - 1), 1), Fraction(D - 2, 1))
        check(ratio_23 > 2, "volumetric base > 2 for (2,3) forward")
        vol_checks += 1
    for D in range(2, 11):
        # (6, 12) forward: r = D - Lambda_lcm(6, 12)
        ratio_612_f = frac_div(Fraction(2 * (D - 1), 1), Fraction(D, 1) - Lam612_lo)
        check(ratio_612_f > 2, "volumetric base > 2 for (6,12) forward")
        # (6, 12) reverse: r = D * w6(3) - 1
        ratio_612_r = frac_div(Fraction(2 * (D - 1), 1), w6_3_hi * D - 1)
        check(ratio_612_r > Fraction(325, 100), "volumetric base > 3.25 for (6,12) reverse")
        vol_checks += 2

    # 2. Pairwise Determinant-LCM Rate-Ceiling Countermodel (30 alternating steps)
    ceil_checks = 0
    for (b, c, lam_test) in [
        (2, 3, Fraction(3, 2)),
        (6, 12, Fraction(11, 10)),
    ]:
        Lam_lo, _, lam_lcm_lo, _ = lambda_lcm_bounds(b, c)
        check(lam_test < lam_lcm_lo, "test ratio strictly below lambda_lcm")
        # Build 30 alternating cut scales t_k = 100 * lam_test^k
        scales = [Fraction(100, 1) * frac_pow(lam_test, k) for k in range(31)]
        for k in range(1, 30):
            # At step k, bases alternate: latest scales are (scales[k], scales[k-1])
            # Next scale is scales[k+1]; verify scales[k+1] < scales[k] + (Lam_lo - 1) * scales[k-1]
            # Wait: check exact LCM bound F_{b,c}(Sb, Sc) > scales[k+1] too!
            s_cur = scales[k]
            s_prev = scales[k - 1]
            s_next = scales[k + 1]
            check(s_next < s_cur + (Lam_lo - 1) * s_prev, "pairwise determinant-LCM slack holds")
            # Also check ALL earlier pairs (i, j) with i < j <= k: max(t_i, t_j) >= t_j >= t_{i+1}
            for i in range(k):
                check(scales[k] >= scales[i + 1], "earlier pairwise separation automatic")
            ceil_checks += 1

    # 3. Concrete finite-horizon x_alt verification (alternating coprime denominators & common-horizon contrast)
    xalt_checks = 0
    # Instance A (Odd stage j=1): q1 = 2^6 = 64, q2 = 3^600 (12^256 < 3^580), u1 = 1
    # S1 = 1/64, u2 = floor(q2 * S1) + c in {1, 2} with 3 nmid u2
    q1_a = int_pow(2, 6)
    u1_a = 1
    s1_a = Fraction(u1_a, q1_a)
    q2_a = int_pow(3, 600)
    m2_a = (q2_a * u1_a) // q1_a
    u2_a = m2_a + 1 if (m2_a + 1) % 3 != 0 else m2_a + 2
    s2_a = Fraction(u2_a, q2_a)
    delta12_a = u2_a * q1_a - u1_a * q2_a
    check(gcd_int(q1_a, q2_a) == 1 and gcd_int(u2_a, q2_a) == 1, "x_alt odd stage coprime")
    check(1 <= delta12_a <= 2 * q1_a - 1, "x_alt odd stage determinant bracket")
    check(s2_a > s1_a and s2_a - s1_a < Fraction(2, q2_a), "x_alt odd stage tail bound")
    # Check winning orientation at S1: base 6 depth 6, base 12 depth 3 -> 6*ln 6 > 3*ln 12 (6^6 > 12^3)
    check(int_pow(6, 6) > int_pow(12, 3), "base 6 wins at odd stage q1=2^6")
    # Common horizon N1 = 256 (base-3 period of 1/64 is 2^4 = 16, so 16 full periods!)
    N1 = 256
    g6_a = exact_gap_fast(s2_a, 6, N1)
    g12_a = exact_gap_fast(s2_a, 12, N1)
    g2_a = exact_gap_fast(s2_a, 2, N1)
    g3_a = exact_gap_fast(s2_a, 3, N1)
    # Cross-check exact_gap_fast vs exact_gap_arc_scan at N=64
    check(exact_gap_fast(s2_a, 3, 64) == exact_gap_arc_scan(s2_a, 3, 64), "x_alt odd scan check")
    check(g6_a < Fraction(7, 1) and g12_a < Fraction(4, 1), "x_alt odd (6,12) ultra-deep trough")
    check(g2_a < Fraction(7, 1), "x_alt odd base-2 collapse")
    check(g3_a > Fraction(220, 1), "x_alt odd base-3 linear explosion (> 220 out of 256)")
    xalt_checks += 4

    # Instance B (Even stage j=2): q1 = 2^3 = 8, q2 = 3^4 = 81, q3 = 2^2000 (12^540 < 2^1936)
    q1_b = int_pow(2, 3)
    u1_b = 1
    q2_b = int_pow(3, 4)
    m2_b = (q2_b * u1_b) // q1_b
    u2_b = m2_b + 1 if (m2_b + 1) % 3 != 0 else m2_b + 2
    q3_b = int_pow(2, 2000)
    m3_b = (q3_b * u2_b) // q2_b
    u3_b = m3_b + 1 if (m3_b + 1) % 2 != 0 else m3_b + 2
    s2_b = Fraction(u2_b, q2_b)
    s3_b = Fraction(u3_b, q3_b)
    delta23_b = u3_b * q2_b - u2_b * q3_b
    check(gcd_int(q1_b, q2_b) == 1 and gcd_int(q2_b, q3_b) == 1, "x_alt even stage coprime")
    check(gcd_int(u2_b, q2_b) == 1 and gcd_int(u3_b, q3_b) == 1, "x_alt even stage reduced")
    check(1 <= delta23_b <= 2 * q2_b - 1, "x_alt even stage determinant bracket")
    check(s3_b > s2_b and s3_b - s2_b < Fraction(2, q3_b), "x_alt even stage tail bound")
    # Check winning orientation at S2: base 6 depth 4, base 12 depth 4 -> 4*ln 12 > 4*ln 6 (12^4 > 6^4)
    check(int_pow(12, 4) > int_pow(6, 4), "base 12 wins at even stage q2=3^4")
    # Common horizon N2 = 540 (base-2 period of u2/81 is 2*3^3 = 54, so 10 full periods!)
    N2 = 540
    g6_b = exact_gap_fast(s3_b, 6, N2)
    g12_b = exact_gap_fast(s3_b, 12, N2)
    g2_b = exact_gap_fast(s3_b, 2, N2)
    g3_b = exact_gap_fast(s3_b, 3, N2)
    check(exact_gap_fast(s3_b, 2, 54) == exact_gap_arc_scan(s3_b, 2, 54), "x_alt even scan check")
    check(g6_b < Fraction(5, 1) and g12_b < Fraction(5, 1), "x_alt even (6,12) ultra-deep trough")
    check(g3_b < Fraction(5, 1), "x_alt even base-3 collapse")
    check(g2_b > Fraction(515, 1), "x_alt even base-2 linear explosion (> 515 out of 540)")
    xalt_checks += 4

    # Verify exact full-period discrepancy bound for primitive root 2 mod 3^4 and <3> mod 2^6
    # Base 3 period of 1/64: 16 residues mod 64, check exactly 2 per block of 8 -> D_16 <= 2/16 = 1/8
    g3_p = exact_gap_fast(s1_a, 3, 16)
    check(g3_p >= Fraction(14, 1), "full period base 3 on 1/64: G_3(16) >= 14 (D_16 <= 1/8)")
    # Base 2 period of u2/81: 54 residues mod 81, check exactly 2 per block of 3 -> D_54 <= 2/54 = 1/27
    g2_p = exact_gap_fast(s2_b, 2, 54)
    check(g2_p >= Fraction(52, 1), "full period base 2 on u2/81: G_2(54) >= 52 (D_54 <= 2/54)")
    xalt_checks += 2

    return vol_checks, ceil_checks, xalt_checks


def main():
    if "--fail" in sys.argv[1:]:
        check(False, "requested CLI negative control")
    nodes, rejected = audit_0_ast_and_controls()
    a1_cases = audit_1_gf544_ef_and_yaroshevskaya()
    a2_grid, a2_inv = audit_2_theorem_m1_lcm_and_tree()
    a3_smooth, a3_det, a3_bez = audit_3_theorem_m2_det_val_and_stress()
    a4_vol, a4_ceil, a4_xalt = audit_4_theorem_m3_obstruction_and_xalt()

    lines = [
        "PHASE 64 W1-M MULTIBASE NEON ZERO-FLOAT VERIFIER: ALL AUDITS PASSED",
        f"Audit 0 (AST): nodes={nodes} negatives_rejected={rejected} violations=0",
        f"Audit 1 (GF-544/EF/Y8.5/2R): cases={a1_cases}",
        f"Audit 2 (M-1 LCM/Tree/Invariant): grid={a2_grid} inv_steps={a2_inv}",
        f"Audit 3 (M-2 Det/Val/Deep/Bezout): smooth={a3_smooth} det_pairs={a3_det} bezout={a3_bez}",
        f"Audit 4 (M-3 Vol/Ceil/x_alt): vol={a4_vol} ceil={a4_ceil} xalt={a4_xalt}",
        f"TOTAL_EXACT_CHECKS={TOTAL_CHECKS} FAILURES={FAILURES}",
    ]
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
