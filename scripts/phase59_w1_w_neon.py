"""Phase 59 Wave I — Lane W1-W (Protected Independent Wildcard · Neon)
Exact Zero-Float Verifier for Theorems 1-3.

Purity guarantees (enforced by embedded Audit 0):
- Standard library only: {ast, fractions, math, pathlib, sys}.
- Exact int / Fraction arithmetic only: zero float, zero complex, zero float/complex
  literals, zero ast.Div (/), zero ast.Pow (**), zero built-in pow, zero assert.
- Explicit LF-only pure-ASCII byte-identical stdout under `python -I -B` and
  `python -I -B -O`, with exit code 0 and empty stderr.
"""

import ast
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import sys


CHECKS = 0


def check(cond, msg):
    global CHECKS
    if not cond:
        raise RuntimeError(f"CHECK FAILED: {msg}")
    CHECKS += 1


def int_pow(base, exp):
    check(isinstance(exp, int) and exp >= 0, "int_pow exp nonneg int")
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * b
        b = b * b
        e >>= 1
    return res


def mod_pow(base, exp, mod):
    check(
        isinstance(base, int) and isinstance(exp, int) and exp >= 0
        and isinstance(mod, int) and mod > 0,
        "mod_pow args",
    )
    res = 1 % mod
    b = base % mod
    e = exp
    while e > 0:
        if e & 1:
            res = (res * b) % mod
        b = (b * b) % mod
        e >>= 1
    return res


def frac_div(a, b):
    fa = a if isinstance(a, F) else F(a, 1)
    fb = b if isinstance(b, F) else F(b, 1)
    check(fb.numerator != 0, "frac_div nonzero denominator")
    return F(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def floor_frac(fr):
    check(isinstance(fr, F), "floor_frac expects Fraction")
    return fr.numerator // fr.denominator


def frac_mod1(fr):
    check(isinstance(fr, F), "frac_mod1 expects Fraction")
    return fr - F(floor_frac(fr), 1)


def ceil_log_b_frac(b, fr):
    """Exact smallest integer H >= 1 such that b^H >= fr (for fr > 0)."""
    check(isinstance(b, int) and b >= 2 and isinstance(fr, F) and fr > 0, "ceil_log_b_frac args")
    h = 1
    bh = b
    while F(bh, 1) < fr:
        h += 1
        bh *= b
    return h


def mult_order(b, mod):
    check(gcd(b, mod) == 1 and mod > 1, "mult_order coprime")
    cur = b % mod
    t = 1
    while cur != 1:
        cur = (cur * b) % mod
        t += 1
    return t


def to_base_str(code, b, L):
    digs = []
    x = code
    for _ in range(L):
        digs.append(str(x % b))
        x //= b
    digs.reverse()
    return "".join(digs)


# ---------------------------------------------------------------------------
# Audit 0: Embedded Zero-Float & Purity AST Self-Audit
# ---------------------------------------------------------------------------

ALLOWED_IMPORTS = {"ast", "fractions", "math", "pathlib", "sys"}
BANNED_NAMES = {"float", "complex", "pow"}


def audit_ast_source(src):
    tree = ast.parse(src)
    violations = []
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Assert):
            violations.append("assert")
        elif isinstance(node, ast.Div):
            violations.append("ast.Div")
        elif isinstance(node, ast.Pow):
            violations.append("ast.Pow")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                violations.append("float_or_complex_literal")
        elif isinstance(node, ast.Name):
            if node.id in BANNED_NAMES:
                violations.append(f"banned_name:{node.id}")
        elif isinstance(node, ast.Attribute):
            if node.attr in BANNED_NAMES:
                violations.append(f"banned_attr:{node.attr}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_IMPORTS:
                    violations.append(f"import:{root}")
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root not in ALLOWED_IMPORTS:
                violations.append(f"from_import:{root}")
    return node_count, violations


def run_audit_0():
    src = Path(__file__).read_text(encoding="utf-8")
    nodes, violations = audit_ast_source(src)
    check(len(violations) == 0, f"self AST clean, got {violations}")
    neg_samples = [
        ("float_call", "x = float(1)\n"),
        ("complex_call", "x = complex(1, 2)\n"),
        ("float_lit", "x = 0.5\n"),
        ("complex_lit", "x = 1j\n"),
        ("ast_div", "x = 1 / 2\n"),
        ("ast_pow", "x = 2 ** 3\n"),
        ("pow_call", "x = pow(2, 3)\n"),
        ("assert_stmt", "assert True\n"),
        ("banned_import", "import numpy\n"),
        ("banned_attr", "x = y.float\n"),
    ]
    rejected = 0
    for label, code in neg_samples:
        _, v = audit_ast_source(code)
        check(len(v) > 0, f"negative control {label} must fail AST")
        rejected += 1
    return nodes, rejected


# ---------------------------------------------------------------------------
# Audit 1: Theorem 1 — Universal Inner/Outer Gap-Horizon Dichotomy,
# Outer-Digit Shift Identity, & Complete Base-4 Atlas (m in {1, 2, 3, 5, 7, 9})
# ---------------------------------------------------------------------------

def exact_finite_horizon_arc(b, m, d, lo, hi, max_H):
    """Exact minimal H such that open arc (lo, hi) subset (0, 1) is disjoint
    from m * K_b^{(H)}(d) mod 1, plus exact per-carry horizon tuple."""
    allowed = [dig for dig in range(b) if dig != d]
    worst_H = 0
    per_carry = []
    lo_n, lo_d = lo.numerator, lo.denominator
    hi_n, hi_d = hi.numerator, hi.denominator
    mlo_d = m * lo_d
    mhi_d = m * hi_d
    for j in range(m):
        plo_n = j * lo_d + lo_n
        phi_n = j * hi_d + hi_n
        nodes = [0]
        h = 0
        bh = 1
        while nodes and h < max_H:
            h += 1
            bh *= b
            phi_nb = phi_n * bh
            plo_nb = plo_n * bh
            nxt = []
            for a in nodes:
                ab = a * b
                for dig in allowed:
                    na = ab + dig
                    if na * mhi_d < phi_nb and (na + 1) * mlo_d > plo_nb:
                        nxt.append(na)
            nodes = nxt
        if nodes:
            return None, None
        per_carry.append(h)
        if h > worst_H:
            worst_H = h
    return worst_H, tuple(per_carry)


def open_cantor_disjoint(b, m, d, lo, hi, max_H):
    """Exact check whether open arc (lo, hi) subset (0, 1) is disjoint from
    m * K_b(d) mod 1 using exact Cantor hulls [(a + vmin)/(b^h), (a + vmax)/(b^h)]."""
    allowed = [dig for dig in range(b) if dig != d]
    bm1 = b - 1
    vmin_n = allowed[0]
    vmax_n = allowed[-1]
    lo_n, lo_d = lo.numerator, lo.denominator
    hi_n, hi_d = hi.numerator, hi.denominator
    mlo_d = m * lo_d
    mhi_d = m * hi_d
    for j in range(m):
        plo_n = j * lo_d + lo_n
        phi_n = j * hi_d + hi_n
        nodes = [0]
        h = 0
        bh = 1
        while nodes and h < max_H:
            h += 1
            bh *= b
            phi_nb = phi_n * bh * bm1
            plo_nb = plo_n * bh * bm1
            nxt = []
            for a in nodes:
                ab = a * b
                for dig in allowed:
                    na = ab + dig
                    nab = na * bm1
                    if (nab + vmin_n) * mhi_d < phi_nb and (nab + vmax_n) * mlo_d > plo_nb:
                        nxt.append(na)
            nodes = nxt
        if nodes:
            return False
    return True


def max_cyclic_gap_upper_bound(b, m, digits, s):
    """Exact global upper bound on the largest open gap in T \\ U_{d in digits} (m K_b(d) mod 1)
    by scanning all exact Cantor endpoints m * (a + v/(b-1)) / b^s mod 1, including wraparound."""
    bs = int_pow(b, s)
    bm1 = b - 1
    mod_den = bs * bm1
    pts = set()
    for d in digits:
        allowed = [dig for dig in range(b) if dig != d]
        vmin_n = allowed[0]
        vmax_n = allowed[-1]
        codes = [0]
        for _ in range(s):
            codes = [c * b + dig for c in codes for dig in allowed]
        for c in codes:
            cb = c * bm1
            pts.add((m * (cb + vmin_n)) % mod_den)
            pts.add((m * (cb + vmax_n)) % mod_den)
    spts = sorted(pts)
    check(len(spts) >= 2, "cyclic scan nondegenerate")
    max_g = mod_den - spts[-1] + spts[0]
    for i in range(len(spts) - 1):
        g = spts[i + 1] - spts[i]
        if g > max_g:
            max_g = g
    return F(max_g, mod_den), len(spts)


def base_b_expansion(fr, b, max_len=40):
    """Exact periodic/terminating base-b expansion of fr in [0, 1)."""
    check(F(0, 1) <= fr < F(1, 1), "expansion arg in [0, 1)")
    r = fr
    seen = {}
    digs = []
    for pos in range(max_len):
        if r in seen:
            return digs, (seen[r], pos)
        seen[r] = pos
        r = r * b
        d = floor_frac(r)
        digs.append(d)
        r = r - F(d, 1)
    return digs, None


def rational_in_cantor(fr, b, d):
    """Exact decision whether rational fr in [0, 1] belongs to K_b(d),
    checking the exact remainder cycle and BOTH expansions when terminating."""
    check(isinstance(fr, F) and F(0, 1) <= fr <= F(1, 1), "rational_in_cantor range")
    check(isinstance(b, int) and b >= 2 and isinstance(d, int) and 0 <= d < b, "rational_in_cantor args")
    if fr == F(0, 1):
        return d != 0
    if fr == F(1, 1):
        return d != b - 1
    p = fr.numerator
    q = fr.denominator
    seen = {}
    digs = []
    pos = 0
    while p != 0 and p not in seen:
        seen[p] = pos
        p = p * b
        dig = p // q
        digs.append(dig)
        p = p % q
        pos += 1
    if p == 0:
        # Terminating expansion has two base-b representations:
        # (1) d_1 ... d_k 0-bar, and (2) d_1 ... (d_k - 1) (b-1)-bar.
        exp1_ok = (d != 0) and (d not in digs)
        last_dec = digs[-1] - 1
        exp2_ok = (d != b - 1) and (d not in digs[:-1]) and (d != last_dec)
        return exp1_ok or exp2_ok
    return d not in digs


def find_outer_endpoint_witness(b, m, lo, hi):
    """Exact search over all carries j in 0..m-1 for an outer endpoint witness:
    right endpoint hi in m * K_b(0) mod 1, or left endpoint lo in m * K_b(b - 1) mod 1.
    Covers both terminating expansions and boundary endpoints y = 0, 1."""
    for j in range(m):
        y0 = frac_div(F(j, 1) + hi, m)
        if rational_in_cantor(y0, b, 0):
            return (0, j, y0)
    for j in range(m):
        yb = frac_div(F(j, 1) + lo, m)
        if rational_in_cantor(yb, b, b - 1):
            return (b - 1, j, yb)
    return None


def certify_word_census(b, m, L, witness_depth):
    """Exact zero-gap certificate classifying EVERY cell c in 0..b^L - 1 into:
    (1) Rejected: explicit genuine Cantor point y in K_b(d) strictly inside (c/b^L, (c+1)/b^L);
    (2) Open-only (infinite horizon): certified open-disjoint from m*K_b(d) mod 1 for all d,
        AND certified outer endpoint witness in K_b(0) (right boundary) or K_b(b-1) (left boundary);
    (3) Finite-horizon: exact depth-by-depth minimal horizons (H_0, ..., H_{b-1}) for all d.
    No depth-cap negative heuristic is used anywhere."""
    check(witness_depth >= L, "witness_depth >= L")
    bL = int_pow(b, L)
    bs = int_pow(b, witness_depth)
    bm1 = b - 1
    mod_den = bs * bm1
    step = int_pow(b, witness_depth - L) * bm1
    rej_wit = [None] * bL
    for d in range(b):
        allowed = [dig for dig in range(b) if dig != d]
        vmin = allowed[0]
        vmax = allowed[-1]
        codes = [0]
        for _ in range(witness_depth):
            codes = [c * b + dig for c in codes for dig in allowed]
        for c in codes:
            cb = c * bm1
            for v in (vmin, vmax):
                r = (m * (cb + v)) % mod_den
                if r % step != 0:
                    cell = r // step
                    if rej_wit[cell] is None:
                        rej_wit[cell] = (d, c, v)
    rej_cnt = 0
    open_only_cnt = 0
    fin_words = []
    for cell in range(bL):
        lo = F(cell, bL)
        hi = F(cell + 1, bL)
        w = rej_wit[cell]
        if w is not None:
            d, c, v = w
            y = F(c * bm1 + v, mod_den)
            check(rational_in_cantor(y, b, d), f"m={m} L={L} cell={cell} genuine witness in K_{b}({d})")
            img = frac_mod1(m * y)
            check(lo < img < hi, f"m={m} L={L} cell={cell} witness strictly inside open cylinder")
            rej_cnt += 1
        else:
            for d in range(b):
                check(
                    open_cantor_disjoint(b, m, d, lo, hi, 10),
                    f"m={m} L={L} cell={cell} open-disjoint for d={d}",
                )
            ep = find_outer_endpoint_witness(b, m, lo, hi)
            if ep is not None:
                d_ep, j_ep, y_ep = ep
                check(d_ep in (0, b - 1) and 0 <= j_ep < m, "valid outer endpoint witness carry/digit")
                check(rational_in_cantor(y_ep, b, d_ep), f"m={m} L={L} cell={cell} outer ep in K_{b}({d_ep})")
                if d_ep == 0:
                    check(m * y_ep == F(j_ep, 1) + hi, f"m={m} L={L} cell={cell} right ep hit")
                else:
                    check(m * y_ep == F(j_ep, 1) + lo, f"m={m} L={L} cell={cell} left ep hit")
                open_only_cnt += 1
            else:
                hs = []
                for d in range(b):
                    h, _ = exact_finite_horizon_arc(b, m, d, lo, hi, 12)
                    check(h is not None, f"m={m} L={L} cell={cell} finite horizon for d={d}")
                    hs.append(h)
                fin_words.append((to_base_str(cell, b, L), tuple(hs)))
    check(rej_cnt + open_only_cnt + len(fin_words) == bL, f"m={m} L={L} exact trichotomy partition")
    return rej_cnt, open_only_cnt, fin_words


def run_audit_1():
    # 1. Universal Outer-Digit Shift Identity: m K_b(0) mod 1 == m K_b(b-1) mod 1 whenever (b-1) | m
    shift_checks = 0
    for b, m, s in [(3, 2, 3), (4, 3, 3), (4, 9, 3), (5, 4, 2), (10, 9, 1)]:
        check(m % (b - 1) == 0, "outer-digit shift divisibility")
        bs = int_pow(b, s)
        s0 = set()
        sb = set()
        codes0 = [0]
        codesb = [0]
        for _ in range(s):
            codes0 = [c * b + dig for c in codes0 for dig in range(1, b)]
            codesb = [c * b + dig for c in codesb for dig in range(0, b - 1)]
        for c in codes0:
            for v in (F(1, b - 1), F(1, 1)):
                s0.add(frac_mod1(frac_div(m * (F(c, 1) + v), bs)))
        for c in codesb:
            for v in (F(0, 1), F(b - 2, b - 1)):
                sb.add(frac_mod1(frac_div(m * (F(c, 1) + v), bs)))
        check(s0 == sb, f"outer-digit shift set equality for b={b} m={m}")
        shift_checks += 1

    # 2. All 30 exact globally certified base-4 gaps for m in {1, 2, 3, 5, 7, 9}
    # Format: (m, digits_tuple, lo, hi, expected_len, scan_s, expected_inner_H_or_None)
    atlas_specs = [
        # m = 1
        (1, (0,), F(0, 1), F(1, 3), F(1, 3), 1, None),
        (1, (1,), F(1, 4), F(1, 2), F(1, 4), 1, 1),
        (1, (2,), F(1, 2), F(3, 4), F(1, 4), 1, 1),
        (1, (3,), F(2, 3), F(1, 1), F(1, 3), 1, None),
        (1, (0, 1, 2, 3), F(57, 64), F(43, 48), F(1, 192), 4, None),
        # m = 2
        (2, (0,), F(0, 1), F(1, 6), F(1, 6), 2, None),
        (2, (1,), F(5, 8), F(3, 4), F(1, 8), 2, 2),
        (2, (2,), F(3, 4), F(7, 8), F(1, 8), 2, 2),
        (2, (3,), F(5, 6), F(1, 1), F(1, 6), 2, None),
        (2, (0, 1, 2, 3), F(121, 128), F(91, 96), F(1, 384), 5, None),
        # m = 3
        (3, (0,), F(5, 8), F(11, 16), F(1, 16), 4, None),
        (3, (1,), F(19, 64), F(11, 32), F(3, 64), 4, 3),
        (3, (2,), F(21, 32), F(45, 64), F(3, 64), 4, 3),
        (3, (3,), F(5, 8), F(11, 16), F(1, 16), 4, None),
        (3, (0, 1, 2, 3), F(443, 512), F(111, 128), F(1, 512), 6, None),
        # m = 5
        (5, (0,), F(39, 64), F(119, 192), F(1, 96), 6, None),
        (5, (1,), F(117, 256), F(61, 128), F(5, 256), 4, 4),
        (5, (2,), F(93, 128), F(191, 256), F(5, 256), 4, 4),
        (5, (3,), F(181, 192), F(61, 64), F(1, 96), 6, None),
        (5, (0, 1, 2, 3), F(549, 1024), F(69, 128), F(3, 1024), 6, None),
        # m = 7
        (7, (0,), F(5, 32), F(17, 96), F(1, 48), 5, None),
        (7, (1,), F(3, 4), F(97, 128), F(1, 128), 5, 4),
        (7, (2,), F(31, 128), F(1, 4), F(1, 128), 5, 4),
        (7, (3,), F(79, 96), F(27, 32), F(1, 48), 5, None),
        (7, (0, 1, 2, 3), F(11459, 12288), F(1911, 2048), F(7, 12288), 7, None),
        # m = 9
        (9, (0,), F(15, 16), F(241, 256), F(1, 256), 7, None),
        (9, (1,), F(85, 256), F(45, 128), F(5, 256), 5, 4),
        (9, (2,), F(83, 128), F(171, 256), F(5, 256), 5, 4),
        (9, (3,), F(15, 16), F(241, 256), F(1, 256), 7, None),
        (9, (0, 1, 2, 3), F(1363, 4096), F(1366, 4096), F(3, 4096), 7, None),
    ]
    global_gaps = 0
    inner_dichotomy_exact = 0
    for m, digs, lo, hi, exp_len, s_scan, exp_H in atlas_specs:
        check(hi - lo == exp_len, f"m={m} digs={digs} arc len")
        # Lower bound: exact Cantor-hull disjointness for every d in digs
        for d in digs:
            check(open_cantor_disjoint(4, m, d, lo, hi, 9), f"m={m} d={d} open disjoint")
        # Global upper bound: exact cyclic-endpoint scan
        ub, npts = max_cyclic_gap_upper_bound(4, m, digs, s_scan)
        check(ub == exp_len, f"m={m} digs={digs} global ub={ub} != {exp_len}")
        global_gaps += 1
        # Inner-digit automatic finite-horizon check + universal bound H <= ceil(log_4(m / |I|))
        if exp_H is not None:
            check(len(digs) == 1 and digs[0] in (1, 2), "inner digit")
            h_act, pc = exact_finite_horizon_arc(4, m, digs[0], lo, hi, 10)
            check(h_act == exp_H, f"m={m} d={digs[0]} exact H={h_act} != {exp_H}")
            h_ub = ceil_log_b_frac(4, frac_div(m, exp_len))
            check(h_act <= h_ub, f"m={m} d={digs[0]} H <= ceil(log_4(m/|I|))")
            if h_act == h_ub:
                inner_dichotomy_exact += 1
            if m == 9 and digs[0] == 1:
                check(pc == (4, 3, 1, 1, 1, 2, 3, 2, 4), "m=9 d=1 per-carry horizons")
            if m == 9 and digs[0] == 2:
                check(pc == (4, 2, 3, 2, 1, 1, 1, 3, 4), "m=9 d=2 per-carry horizons")

    # Non-monotonicity chain: 1/192 > 3/1024 > 1/384 > 1/512 > 3/4096 > 7/12288
    check(
        F(1, 192) > F(3, 1024) > F(1, 384) > F(1, 512) > F(3, 4096) > F(7, 12288),
        "strict non-monotonicity chain of full-alphabet gaps",
    )
    # 9x single-digit gap 5/256 is 80x wider than I_{1^6} = 1/4096, and 3/4096 < 1/1024 rules out all L <= 5 words
    check(F(5, 256) == 80 * F(1, 4096), "5/256 == 80 * 1/4096")
    check(F(3, 4096) < F(1, 1024), "gamma_{4,all}(9) = 3/4096 < 1/1024 forbids L <= 5 words")

    # 3. Outer-digit unbounded-horizon analytic witnesses & delayed interior sequences
    outer_ep_witnesses = [
        (3, 0, F(5, 8), F(11, 16), 2, F(43, 48)),
        (5, 0, F(39, 64), F(119, 192), 3, F(139, 192)),
        (7, 0, F(5, 32), F(17, 96), 5, F(71, 96)),
        (9, 0, F(15, 16), F(241, 256), 8, F(763, 768)),
    ]
    for m, d, lo, hi, j_car, y_ep in outer_ep_witnesses:
        check(m * y_ep == F(j_car, 1) + hi, f"outer witness m={m} hits right ep")
        digs_ep, rep_ep = base_b_expansion(y_ep, 4)
        check(rep_ep is not None and 0 not in digs_ep and digs_ep[rep_ep[0]:rep_ep[1]] == [1], f"m={m} witness in K_4(0) ending in 1-bar")
        # Delayed witnesses y_h = y_ep - 4^{-h} for h = 8..14 avoid 0 through position h-1 and map into (lo, hi)
        for h in range(8, 15):
            yh = y_ep - F(1, int_pow(4, h))
            img = frac_mod1(m * yh)
            check(lo < img < hi, f"delayed witness m={m} h={h} in open gap")
            dh, _ = base_b_expansion(yh, 4, max_len=h + 2)
            check(0 not in dh[:h - 1] and dh[h - 1] == 0, f"delayed witness m={m} h={h} first 0 at pos {h}")

    # Two-sided analytic endpoints of the 9x full-alphabet maximal gap (1363/4096, 1366/4096)
    y_left = F(3185, 12288)
    y_right = F(3641, 6144)
    check(9 * y_left == F(2, 1) + F(1363, 4096), "3185/12288 hits left endpoint 1363/4096 at j=2")
    check(9 * y_right == F(5, 1) + F(1366, 4096), "3641/6144 hits right endpoint 1366/4096 at j=5")
    dl, repl = base_b_expansion(y_left, 4)
    dr, repr_ = base_b_expansion(y_right, 4)
    check(dl == [1, 0, 0, 2, 1, 1, 2] and repl == (6, 7), "3185/12288 = 0.100211(2)_4 in K_4(3)")
    check(dr == [2, 1, 1, 3, 2, 3, 1] and repr_ == (6, 7), "3641/6144 = 0.211323(1)_4 in K_4(0)")
    for h in range(8, 17):
        zh = y_left + F(1, int_pow(4, h))
        check(F(1363, 4096) < frac_mod1(9 * zh) < F(1364, 4096), f"left delayed z_{h} in I_111103")
        dz, _ = base_b_expansion(zh, 4, max_len=h + 2)
        check(3 not in dz[:h - 1] and dz[h - 1] == 3, f"z_{h} first digit 3 at pos {h}")
        yh = y_right - F(1, int_pow(4, h))
        check(F(1365, 4096) < frac_mod1(9 * yh) < F(1366, 4096), f"right delayed y_{h} in I_111111")
        dy, _ = base_b_expansion(yh, 4, max_len=h + 2)
        check(0 not in dy[:h - 1] and dy[h - 1] == 0, f"y_{h} first digit 0 at pos {h}")

    # One-sided effective shrinking verification on (1363/4096, 1366/4096):
    # Right-shrunk by 1/4096 gives (1363/4096, 1365/4096) -> finite horizon for d=0 <= ceil(log_4(9*4096)) = 8 (exact 7)
    h0_shr, _ = exact_finite_horizon_arc(4, 9, 0, F(1363, 4096), F(1365, 4096), 10)
    h3_shr, _ = exact_finite_horizon_arc(4, 9, 3, F(1364, 4096), F(1366, 4096), 10)
    check(h0_shr == 7 and h0_shr <= ceil_log_b_frac(4, F(9 * 4096, 1)), "one-sided right-shrunk d=0 H=7<=8")
    check(h3_shr == 7 and h3_shr <= ceil_log_b_frac(4, F(9 * 4096, 1)), "one-sided left-shrunk d=3 H=7<=8")

    # 4. Exact zero-gap exhaustive word census across m in {1, 2, 3, 5, 7, 9}
    # Format: (m, L_min, exp_open_only_Lmin, exp_fin_Lmin, sample_word_and_horizons_or_None)
    expected_min_words = [
        (1, 4, 0, 24, None),
        (2, 5, 0, 96, ("00312", (2, 3, 4, 5))),
        (3, 5, 20, 30, ("11020", (3, 3, 5, 4))),
        (5, 5, 0, 12, ("03201", (4, 5, 5, 5))),
        (7, 6, 0, 40, ("101020", (6, 7, 5, 5))),
        (9, 6, 28, 2, None),
    ]
    total_cert_rej = 0
    total_cert_open_only = 0
    m9_open_L6 = 0
    m9_fin_L6 = []
    for m, L_min, exp_oo, exp_fin, sample in expected_min_words:
        # At L = L_min - 1: EVERY cell has an explicit genuine Cantor point strictly inside
        # (certifying zero open-cylinder and zero finite-horizon triggers for all L < L_min).
        bLm1 = int_pow(4, L_min - 1)
        rej_prev, oo_prev, fin_prev = certify_word_census(4, m, L_min - 1, L_min + 1)
        check(
            rej_prev == bLm1 and oo_prev == 0 and len(fin_prev) == 0,
            f"m={m} L={L_min - 1} all {bLm1} cells must be certified rejected",
        )
        total_cert_rej += rej_prev
        # At L = L_min: exact trichotomy into Rejected / Open-Only (infinite horizon) / Finite-Horizon
        rej_cur, oo_cur, fin_cur = certify_word_census(4, m, L_min, L_min + 2)
        check(oo_cur == exp_oo, f"m={m} L={L_min} open_only={oo_cur} != {exp_oo}")
        check(len(fin_cur) == exp_fin, f"m={m} L={L_min} fin_cnt={len(fin_cur)} != {exp_fin}")
        total_cert_rej += rej_cur
        total_cert_open_only += oo_cur
        if sample is not None:
            check(sample in fin_cur, f"m={m} L={L_min} sample {sample} in finite-horizon list")
        if m == 9:
            m9_open_L6 = oo_cur + len(fin_cur)
            m9_fin_L6 = fin_cur

    check(m9_open_L6 == 30, f"m=9 L=6 open-cylinder count {m9_open_L6} != 30")
    check(
        m9_fin_L6 == [("111110", (7, 4, 5, 7)), ("222223", (7, 5, 4, 7))],
        f"m=9 L=6 unique finite-horizon words mismatch: {m9_fin_L6}",
    )
    return (
        global_gaps,
        shift_checks,
        inner_dichotomy_exact,
        total_cert_rej,
        total_cert_open_only,
        m9_open_L6,
        len(m9_fin_L6),
    )


# ---------------------------------------------------------------------------
# Audit 2: Theorem 2 — Universal All-Base Period-2 Prime-Power Law (p | b + 1)
# ---------------------------------------------------------------------------

def run_audit_2():
    # 1. Verify coset law, exact order P = 2*p^k, sharp coset gap Delta(p^e, r),
    # and boundary cancellation p^e - 1 <= b across 14 towers spanning b in {2..35}.
    towers = [
        # (b, p, e, k, r, is_sub_base)
        (2, 3, 1, 1, 1, False),
        (2, 3, 1, 2, 1, False),
        (4, 5, 1, 1, 1, False),
        (4, 5, 1, 1, 2, False),
        (4, 5, 1, 1, 4, False),
        (4, 5, 1, 2, 1, False),
        (5, 3, 1, 1, 1, True),   # separate sub-base boundary case m=3 < 5
        (6, 7, 1, 1, 1, False),
        (8, 3, 2, 2, 1, False),
        (9, 5, 1, 2, 1, False),
        (10, 11, 1, 1, 1, False),
        (10, 11, 1, 1, 2, False),
        (11, 3, 1, 2, 1, True),  # generic sub-base m=9 < 11 via Delta=2!
        (12, 13, 1, 1, 1, False),
        (35, 3, 2, 3, 2, True),  # generic sub-base m=27 < 35 via Delta=5!
    ]
    for b, p, e, k, r, is_sub in towers:
        pe = int_pow(p, e)
        check((b + 1) % pe == 0 and ((b + 1) // pe) % p != 0, f"exact valuation b={b} p={p}")
        u = (b + 1) // pe
        check(1 <= r < pe and r % p != 0, "valid r")
        check(pe - 1 <= b, "universal boundary cancellation p^e - 1 <= b")
        M = int_pow(p, e + k)
        P = 2 * int_pow(p, k)
        check(mult_order(b, M) == P, f"ord_M(b) == 2*p^k for b={b} M={M}")
        # Verify <b mod M> == {x in [1, M) : x % p^e in {1, p^e - 1}}
        orb = set()
        cur = 1
        for _ in range(P):
            orb.add(cur)
            cur = (cur * b) % M
        expected_sub = {x for x in range(1, M) if x % pe in (1, pe - 1)}
        check(orb == expected_sub, f"coset identity for b={b} M={M}")
        # Verify 0.\overline{c1 c2}_b == r / p^e
        c1 = r * u - 1
        c2 = b - r * u
        check(0 <= c1 <= b - 1 and 0 <= c2 <= b - 1 and c1 + c2 == b - 1, "digits c1, c2 valid")
        check(F(c1 * b + c2, b * b - 1) == F(r, pe), "0.(c1 c2)_b == r/p^e")
        # Verify coset r*<b> meets every open base-b digit interval (d*M/b, (d+1)*M/b)
        coset = {x for x in range(1, M) if x % pe in (r, pe - r)}
        for d in range(b):
            check(any(d * M < b * a < (d + 1) * M for a in coset), f"digit {d} covered b={b} M={M}")
        r_pr = r if r < pe - r else pe - r
        delta = 2 * r_pr if 2 * r_pr >= pe - 2 * r_pr else pe - 2 * r_pr
        if (b, p, e, k) != (5, 3, 1, 1):
            check(M > b * delta, f"generic gap inequality M > b*Delta for b={b} M={M}")
        if is_sub:
            check(int_pow(p, k) < b, f"sub-base multiplier p^k < b for b={b}")

    # 2. Exact sharp periodic minimal lengths for b=2 m=3, b=4 m=5, and b=10 m=11
    # b=2 m=3: '01' (L=2, horizons (3,4)) and '10' (L=2, horizons (4,3))
    for code, exp_hs in [(1, (3, 4)), (2, (4, 3))]:
        hs = tuple(exact_finite_horizon_arc(2, 3, d, F(code, 4), F(code + 1, 4), 10)[0] for d in range(2))
        check(hs == exp_hs, f"b=2 m=3 code={code} horizons {hs} != {exp_hs}")

    # b=4 m=5: '1212121' (L=7, horizons (7,6,7,6)) and '030303030' (L=9, horizons (5,8,9,6))
    for digs, exp_hs in [
        ([1, 2, 1, 2, 1, 2, 1], (7, 6, 7, 6)),
        ([2, 1, 2, 1, 2, 1, 2], (6, 7, 6, 7)),
        ([0, 3, 0, 3, 0, 3, 0, 3, 0], (5, 8, 9, 6)),
    ]:
        L = len(digs)
        code = 0
        for dg in digs:
            code = code * 4 + dg
        bL = int_pow(4, L)
        hs = tuple(exact_finite_horizon_arc(4, 5, d, F(code, bL), F(code + 1, bL), 12)[0] for d in range(4))
        check(hs == exp_hs, f"b=4 m=5 word {digs} horizons {hs} != {exp_hs}")

    # b=10 m=11: common-prefix exact certification for (18)^9 1 and (36)^9 3 (L=19, H=19!)
    b10_m11_horizons = {}
    for c1, c2, exp_max_h in [(1, 8, 19), (3, 6, 19)]:
        L = 19
        digs = [c1 if i % 2 == 0 else c2 for i in range(L)]
        code = 0
        for dg in digs:
            code = code * 10 + dg
        bL = int_pow(10, L)
        den = 11 * bL
        max_h = 0
        for j in range(11):
            r_lo = j * bL + code
            r_hi = j * bL + code + 1
            seen = {}
            for pos in range(1, 25):
                r_lo *= 10
                r_hi *= 10
                d_lo = r_lo // den
                d_hi = (r_hi - 1) // den
                if d_lo == d_hi:
                    if d_lo not in seen:
                        seen[d_lo] = pos
                    r_lo -= d_lo * den
                    r_hi -= d_lo * den
                else:
                    break
            check(len(seen) == 10, f"b=10 m=11 ({c1}{c2}) carry j={j} covers all 10 digits")
            if max(seen.values()) > max_h:
                max_h = max(seen.values())
        check(max_h == exp_max_h, f"b=10 m=11 ({c1}{c2}) max_H={max_h} != {exp_max_h}")
        b10_m11_horizons[(c1, c2)] = max_h

    # 3. Exact threshold-(k-1) failure counterexamples
    # b=8 m=3: 1/27 = 0.\overline{022755}_8 omits {1, 3, 4, 6} while 3 * 1/27 = 1/9 = 0.\overline{07}_8
    d8, rep8 = base_b_expansion(F(1, 27), 8)
    check(d8 == [0, 2, 2, 7, 5, 5] and rep8 == (0, 6), "1/27 in base 8 = 0.(022755)_8")
    check(set(range(8)) - set(d8) == {1, 3, 4, 6}, "1/27 omits {1,3,4,6} in base 8")
    # b=9 m=5: 1/25 in base 9 omits digit 4
    d9, rep9 = base_b_expansion(F(1, 25), 9)
    check(rep9 is not None and 4 not in d9, "1/25 omits digit 4 in base 9")
    # b=14 m=5: 1/25 in base 14 omits {1, 4, 9, 12}
    d14, rep14 = base_b_expansion(F(1, 25), 14)
    check(rep14 is not None and (set(range(14)) - set(d14)) == {1, 4, 9, 12}, "1/25 omits {1,4,9,12} in base 14")

    return len(towers), b10_m11_horizons[(1, 8)]


# ---------------------------------------------------------------------------
# Audit 3: Theorem 3 — Classical Quadratic Square-Residue Full-Alphabet
# Forcing, Exact Nonvanishing, Carry-Coupling, & Finite Prefix Certificates
# ---------------------------------------------------------------------------

def exact_sqrt_bracket(D, prec_den):
    lo = isqrt(D * prec_den * prec_den)
    while lo * lo >= D * prec_den * prec_den:
        lo -= 1
    hi = lo + 1
    check(lo * lo < D * prec_den * prec_den < hi * hi, f"exact sqrt({D}) bracket")
    return F(lo, prec_den), F(hi, prec_den)


def certify_quad_residue_bands(b, D_slope, H, n0, digits, target_bands, prec_den=100000000):
    """Exact zero-float proof that every band (lo_b, hi_b) in target_bands is
    completely disjoint from U_{d in digits} {-f_h(u) : u in K_b^{(H)}(d)} for ALL n >= n0."""
    alo, ahi = exact_sqrt_bracket(D_slope, prec_den)
    bH = int_pow(b, H)
    bn0 = int_pow(b, n0)
    # Check monotonicity condition sqrt(D_slope) > 2 / b^n0
    check(alo > F(2, bn0), "f_h strictly increasing on [0, 1] for all n >= n0")
    segs = []
    for d in digits:
        allowed = [dig for dig in range(b) if dig != d]
        codes = [0]
        for _ in range(H):
            codes = [c * b + dig for c in codes for dig in allowed]
        for c in codes:
            u0 = F(c, bH)
            u1 = F(c + 1, bH)
            lo = -ahi * u1
            hi = -alo * u0 + frac_div(u0 * u0, bn0)
            k = floor_frac(lo)
            lo = lo - F(k, 1)
            hi = hi - F(k, 1)
            if hi <= F(1, 1):
                segs.append((lo, hi))
            else:
                check(hi - lo < F(1, 1), "segment wraps less than full circle")
                segs.append((lo, F(1, 1)))
                segs.append((F(0, 1), hi - F(1, 1)))
    segs.sort()
    merged = []
    for lo, hi in segs:
        if not merged or lo > merged[-1][1]:
            merged.append([lo, hi])
        elif hi > merged[-1][1]:
            merged[-1][1] = hi
    for tb_lo, tb_hi in target_bands:
        check(F(0, 1) <= tb_lo < tb_hi <= F(1, 1), "valid target band")
        for mlo, mhi in merged:
            # Disjoint iff mhi <= tb_lo or mlo >= tb_hi
            check(mhi <= tb_lo or mlo >= tb_hi, f"band ({tb_lo}, {tb_hi}) intersects ({mlo}, {mhi})")


def sqrt_digits_exact(D, b, N):
    bN = int_pow(b, N)
    P = isqrt(D * bN * bN)
    P0 = P // bN
    frac = P % bN
    digs = [0] * N
    tmp = frac
    for i in range(N - 1, -1, -1):
        digs[i] = tmp % b
        tmp //= b
    return P0, digs


def phi_digits_exact(m, b, N):
    bN = int_pow(b, N)
    P = (m * bN + isqrt(5 * m * m * bN * bN)) // 2
    P0 = P // bN
    frac = P % bN
    digs = [0] * N
    tmp = frac
    for i in range(N - 1, -1, -1):
        digs[i] = tmp % b
        tmp //= b
    return P0, digs


def ln2_base4_digits_exact(m, N, terms=360):
    """Exact zero-float base-4 digits of m * ln(2) via ln(2) = 2 * artanh(1/3)."""
    B = int_pow(4, terms)
    lo_sum = 0
    hi_sum = 0
    p9 = 3
    for k in range(terms):
        d = (2 * k + 1) * p9
        q = (2 * B) // d
        lo_sum += q
        hi_sum += q + 1
        p9 *= 9
    # Geometric tail bound: sum_{k >= terms} 2 / ((2k+1)*3^(2k+1)) < (9/8) * 2 / ((2*terms+1)*p9) < 3 / ((2*terms+1)*p9)
    tail = (3 * B) // ((2 * terms + 1) * p9) + 1
    hi_sum += tail
    mlo = m * lo_sum
    mhi = m * hi_sum
    check(mlo // B == mhi // B, f"m={m} ln2 integer part exact")
    mlo %= B
    mhi %= B
    digs = []
    for _ in range(N):
        mlo *= 4
        mhi *= 4
        d1 = mlo // B
        d2 = mhi // B
        check(d1 == d2, f"m={m} ln2 digit {len(digs)} exact")
        digs.append(d1)
        mlo -= d1 * B
        mhi -= d2 * B
    return digs


def count_arc_hits_safe(digs, b, lo_num, hi_num, den, win=6):
    bW = int_pow(b, win)
    hits = []
    for n in range(len(digs) - win + 1):
        c = 0
        for j in range(win):
            c = c * b + digs[n + j]
        if c * den >= lo_num * bW and (c + 1) * den <= hi_num * bW:
            hits.append(n)
    return hits


def run_audit_3():
    # 1. Exact cut-dependent certification of ALL quadratic-residue bands
    # phi base-3 ALL-3-TRIT bands (H=7, n >= 10)
    phi_b3_bands = [
        (F(345, 1000), F(419, 1000)),
        (F(669, 1000), F(709, 1000)),
        (F(172, 1000), F(212, 1000)),
    ]
    certify_quad_residue_bands(3, 5, 7, 10, [0, 1, 2], phi_b3_bands)

    # sqrt(2) base-4 ALL-4-DIGIT bands (H=6, n >= 10) + macro paired bands (H=5, n >= 8)
    s2_b4_all = [
        (F(6715, 10000), F(6739, 10000)),
        (F(5085, 10000), F(5109, 10000)),
        (F(1522, 10000), F(1546, 10000)),
    ]
    certify_quad_residue_bands(4, 8, 6, 10, [0, 1, 2, 3], s2_b4_all)
    certify_quad_residue_bands(4, 8, 5, 8, [1, 3], [(F(647, 1000), F(701, 1000))])
    certify_quad_residue_bands(4, 8, 5, 8, [0, 2], [(F(470, 1000), F(525, 1000))])

    # phi base-4 ALL-4-DIGIT band (H=6, n >= 10) + macro single-digit bands (H=5, n >= 8)
    certify_quad_residue_bands(4, 5, 6, 10, [0, 1, 2, 3], [(F(7598, 10000), F(7638, 10000))])
    certify_quad_residue_bands(4, 5, 5, 8, [1], [(F(44, 1000), F(183, 1000))])
    certify_quad_residue_bands(4, 5, 5, 8, [2], [(F(581, 1000), F(720, 1000))])

    # 5*sqrt(2) (Y^2 = 50) base-4 single-digit band (H=6, n >= 10)
    certify_quad_residue_bands(4, 200, 6, 10, [1], [(F(370, 1000), F(372, 1000))])

    # 2. Exact nonvanishing edge cases & sharp exceptional zeros (n = 1..40)
    for n in range(1, 41):
        bn = int_pow(4, n)
        P_s2 = isqrt(2 * bn * bn)
        P_phi = (bn + isqrt(5 * bn * bn)) // 2
        # sqrt(2) raw nonzero for ALL n >= 1; reflected zero ONLY at n = 1
        check((P_s2 * P_s2) % bn != 0, f"sqrt(2) raw nonzero at n={n}")
        if n == 1:
            check(((P_s2 + 1) * (P_s2 + 1)) % bn == 0, "sqrt(2) reflected zero at n=1")
        else:
            check(((P_s2 + 1) * (P_s2 + 1)) % bn != 0, f"sqrt(2) reflected nonzero at n={n}")
        # phi raw zero ONLY at n = 1; reflected zero ONLY at n = 3
        if n == 1:
            check((P_phi * P_phi) % bn == 0, "phi raw zero at n=1")
        else:
            check((P_phi * P_phi) % bn != 0, f"phi raw nonzero at n={n}")
        if n == 3:
            check(((P_phi + 1) * (P_phi + 1)) % bn == 0, "phi reflected zero at n=3")
        else:
            check(((P_phi + 1) * (P_phi + 1)) % bn != 0, f"phi reflected nonzero at n={n}")

    # 3. Exact carry-coupling identities for 5*sqrt(2) and 9*sqrt(2) on n = 1..40
    for m in (5, 9):
        for n in range(1, 41):
            bn = int_pow(4, n)
            Pn = isqrt(2 * bn * bn)
            Pm = isqrt(2 * m * m * bn * bn)
            cn = Pm - m * Pn
            check(0 <= cn < m, f"carry range m={m} n={n}")
            Dn = 2 * bn * bn - Pn * Pn
            Dm = 2 * m * m * bn * bn - Pm * Pm
            check(Dm == m * m * Dn - 2 * m * cn * Pn - cn * cn, f"exact D_n carry coupling m={m} n={n}")

    # 3b. Exact rational-denominator lattice parameter screen (q < 100)
    b3_small = []
    for q in range(2, 100):
        if q % 3 == 0:
            continue
        t_q = mult_order(3, q)
        c_q = (int_pow(3, t_q) - 1) // q
        k_q = q // gcd(q, c_q)
        if k_q < 14:
            b3_small.append((q, k_q))
    check(len(b3_small) == 15 and (11, 1) in b3_small, f"b3 K<14 screen count={len(b3_small)}")

    b4_small19 = []
    b4_small8 = []
    for q in range(3, 100, 2):
        t_q = mult_order(4, q)
        c_q = (int_pow(4, t_q) - 1) // q
        k_q = q // gcd(q, c_q)
        if k_q < 19:
            b4_small19.append((q, k_q))
        if k_q < 8:
            b4_small8.append((q, k_q))
    check(len(b4_small19) == 11, f"b4 K<19 screen count={len(b4_small19)}")
    check(b4_small8 == [(3, 3), (5, 5), (7, 7), (21, 7)], f"b4 K<8 exact exceptions {b4_small8}")

    # 4. Strictly labeled Finite certificate prefix measurements (zero floats!)
    # (a) phi base-3 ALL-3-TRIT band (345/1000, 419/1000) on n = 10..600
    P0_p3, d_p3 = phi_digits_exact(1, 3, 610)
    P = P0_p3
    bn = 1
    hits_p3 = 0
    for n in range(1, 601):
        P = P * 3 + d_p3[n - 1]
        bn *= 3
        if n < 10:
            continue
        rem = (P * P) % bn
        if 345 * bn < rem * 1000 < 419 * bn:
            hits_p3 += 1
            check(set(d_p3[n:n + 7]) == {0, 1, 2}, f"phi_b3 ALL-3 hit at n={n}")
    check(hits_p3 == 46, f"phi_b3 hits={hits_p3} != 46")

    # (b) sqrt(2) base-4 ALL-4-DIGIT 3 bands on n = 10..1200 + paired bands on n = 10..800
    P0_s2, d_s2 = sqrt_digits_exact(2, 4, 1210)
    P = P0_s2
    bn = 1
    hits_s2_all = 0
    hits_s2_13 = 0
    hits_s2_02 = 0
    for n in range(1, 1201):
        P = P * 4 + d_s2[n - 1]
        bn *= 4
        if n < 10:
            continue
        rem = (P * P) % bn
        for lo_n, hi_n in ((6715, 6739), (5085, 5109), (1522, 1546)):
            if lo_n * bn < rem * 10000 < hi_n * bn:
                hits_s2_all += 1
                check(set(d_s2[n:n + 6]) == {0, 1, 2, 3}, f"sqrt2_b4 ALL-4 hit at n={n}")
        if n <= 800:
            if 647 * bn < rem * 1000 < 701 * bn:
                hits_s2_13 += 1
                check({1, 3}.issubset(set(d_s2[n:n + 5])), f"sqrt2_b4 {{1,3}} hit at n={n}")
            if 470 * bn < rem * 1000 < 525 * bn:
                hits_s2_02 += 1
                check({0, 2}.issubset(set(d_s2[n:n + 5])), f"sqrt2_b4 {{0,2}} hit at n={n}")
    check(hits_s2_all == 5 and hits_s2_13 == 47 and hits_s2_02 == 42, "sqrt2_b4 finite hits exact")

    # (c) phi base-4 ALL-4-DIGIT band + macro single-digit bands on n = 10..800
    P0_p4, d_p4 = phi_digits_exact(1, 4, 810)
    P = P0_p4
    bn = 1
    hits_p4_all = 0
    hits_p4_1 = 0
    hits_p4_2 = 0
    for n in range(1, 801):
        P = P * 4 + d_p4[n - 1]
        bn *= 4
        if n < 10:
            continue
        rem = (P * P) % bn
        if 7598 * bn < rem * 10000 < 7638 * bn:
            hits_p4_all += 1
            check(set(d_p4[n:n + 6]) == {0, 1, 2, 3}, f"phi_b4 ALL-4 hit at n={n}")
        if 44 * bn < rem * 1000 < 183 * bn:
            hits_p4_1 += 1
            check(1 in d_p4[n:n + 5], f"phi_b4 d=1 hit at n={n}")
        if 581 * bn < rem * 1000 < 720 * bn:
            hits_p4_2 += 1
            check(2 in d_p4[n:n + 5], f"phi_b4 d=2 hit at n={n}")
    check(hits_p4_all == 5 and hits_p4_1 == 88 and hits_p4_2 == 89, "phi_b4 finite hits exact")

    # (d) Base-4 companion gap hits on 300-digit prefixes of sqrt(2), phi, ln(2) via 5x and 9x
    _, d_5s2 = sqrt_digits_exact(50, 4, 300)
    _, d_9s2 = sqrt_digits_exact(162, 4, 300)
    _, d_5p4 = phi_digits_exact(5, 4, 300)
    _, d_9p4 = phi_digits_exact(9, 4, 300)
    d_ln2 = ln2_base4_digits_exact(1, 300)
    d_5ln2 = ln2_base4_digits_exact(5, 300)
    d_9ln2 = ln2_base4_digits_exact(9, 300)
    comp_hits = 0
    comp_by_const = {}
    for cname, dx, d5x, d9x in [
        ("sqrt2", d_s2[:300], d_5s2, d_9s2),
        ("phi", d_p4[:300], d_5p4, d_9p4),
        ("ln2", d_ln2, d_5ln2, d_9ln2),
    ]:
        h9_1 = count_arc_hits_safe(d9x, 4, 85, 90, 256, 6)
        h9_2 = count_arc_hits_safe(d9x, 4, 166, 171, 256, 6)
        h5_1 = count_arc_hits_safe(d5x, 4, 117, 122, 256, 6)
        h5_a = count_arc_hits_safe(d5x, 4, 549, 552, 1024, 6)
        for idx in h9_1:
            check(1 in dx[idx:idx + 4], f"{cname} 9x d=1 hit at {idx}")
        for idx in h9_2:
            check(2 in dx[idx:idx + 4], f"{cname} 9x d=2 hit at {idx}")
        for idx in h5_1:
            check(1 in dx[idx:idx + 4], f"{cname} 5x d=1 hit at {idx}")
        for idx in h5_a:
            check(set(dx[idx:idx + 6]) == {0, 1, 2, 3}, f"{cname} 5x ALL hit at {idx}")
        c_tot = len(h9_1) + len(h9_2) + len(h5_1) + len(h5_a)
        comp_by_const[cname] = c_tot
        comp_hits += c_tot
    # Verify exact breakdown 23 + 19 + 19 = 61, including cut n=294 of 9*ln(2) ("222222") / ln(2) ("233122")
    check(comp_by_const == {"sqrt2": 23, "phi": 19, "ln2": 19}, f"companion per-constant {comp_by_const}")
    check(d_9ln2[294:300] == [2, 2, 2, 2, 2, 2], "9*ln(2) cut n=294 is 222222")
    check(d_ln2[294:300] == [2, 3, 3, 1, 2, 2], "ln(2) cut n=294 is 233122")
    check(comp_hits == 61, f"companion 300-digit hits {comp_hits} != 61")

    # (e) Exact verified 222223 hit at position 1848 of 9*phi (forces all 4 base-4 digits of phi in [1849..1855]!)
    _, d_p4_2k = phi_digits_exact(1, 4, 1860)
    _, d_9p4_2k = phi_digits_exact(9, 4, 1860)
    check(d_9p4_2k[1848:1854] == [2, 2, 2, 2, 2, 3], "9*phi has 222223 at index 1848")
    check(set(d_p4_2k[1848:1855]) == {0, 1, 2, 3}, "phi has all 4 base-4 digits in [1849..1855]")

    return hits_p3, hits_s2_all, hits_p4_all, comp_hits


def main():
    nodes, neg_rej = run_audit_0()
    gg, sc, ide, cert_rej, cert_oo, m9_open, m9_fin = run_audit_1()
    towers, b10_h = run_audit_2()
    hp3, hs2a, hp4a, chits = run_audit_3()

    lines = [
        "PHASE 59 W1-W NEON ZERO-FLOAT VERIFIER: ALL AUDITS PASSED",
        f"Audit 0 (AST): nodes={nodes} negatives_rejected={neg_rej} violations=0",
        f"Audit 1 (Base-4 Atlas & Dichotomy): global_gaps={gg} shift_id={sc} inner_eq={ide} cert_rej={cert_rej} cert_open_only={cert_oo} m9_L6_open={m9_open} m9_L6_fin={m9_fin}",
        f"Audit 2 (Period-2 p|b+1 Law): towers={towers} b10_m11_L19_H={b10_h} counterexamples=3",
        f"Audit 3 (Classical Quad & Coupling): phi_b3_all={hp3} sqrt2_b4_all={hs2a} phi_b4_all={hp4a} comp_hits={chits}",
        f"TOTAL_EXACT_CHECKS={CHECKS} FAILURES=0",
    ]
    out = ("\n".join(lines) + "\n").encode("ascii")
    sys.stdout.buffer.write(out)


if __name__ == "__main__":
    main()
