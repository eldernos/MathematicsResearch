"""Phase 58 Wave I — Lane W1-W (Protected Independent Wildcard · Neon)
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


def frac_pow(fr, exp):
    check(isinstance(fr, F) and isinstance(exp, int) and exp >= 0, "frac_pow args")
    return F(int_pow(fr.numerator, exp), int_pow(fr.denominator, exp))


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


def floor_frac(fr):
    check(isinstance(fr, F), "floor_frac expects Fraction")
    return fr.numerator // fr.denominator


def ceil_isqrt(n):
    check(isinstance(n, int) and n >= 0, "ceil_isqrt nonneg int")
    r = isqrt(n)
    return r if r * r == n else r + 1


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
        "x = 1.5",
        "x = 1j",
        "x = float(3)",
        "x = complex(1, 2)",
        "x = 1 / 3",
        "x = 2 ** 10",
        "x = pow(2, 10)",
        "assert True",
        "import numpy",
        "from decimal import Decimal",
    ]
    for s in neg_samples:
        _, v = audit_ast_source(s)
        check(len(v) > 0, f"negative control rejected: {s}")
    return nodes, len(neg_samples)


# ---------------------------------------------------------------------------
# Audit 1: Theorem 1 — Exact Zero-Float Weighted-Fourier Dual Certificates &
#          Jackson O((log T)/sqrt(T)) Asymptotic Identities
# ---------------------------------------------------------------------------

def atan_bounds(inv_q, terms):
    check(inv_q >= 5 and terms >= 2 and terms % 2 == 0, "atan_bounds args")
    s = F(0, 1)
    q2 = inv_q * inv_q
    pw = inv_q
    for k in range(terms):
        term = F(1, (2 * k + 1) * pw)
        s = s + term if k % 2 == 0 else s - term
        pw *= q2
    nxt = F(1, (2 * terms + 1) * pw)
    return s, s + nxt


def make_pi_bounds():
    a5_lo, a5_hi = atan_bounds(5, 12)
    a239_lo, a239_hi = atan_bounds(239, 4)
    pi_lo = 16 * a5_lo - 4 * a239_hi
    pi_hi = 16 * a5_hi - 4 * a239_lo
    check(
        F(314159265358979, int_pow(10, 14)) < pi_lo < pi_hi < F(314159265358980, int_pow(10, 14)),
        "pi Machin enclosure",
    )
    return pi_lo, pi_hi


def cos_taylor_bounds(x, K=9):
    # Valid for 0 <= x <= 4: x^2 <= 16 < 5*6 = 30, so terms strictly decrease for k >= 2.
    # K odd => sum_{k=0}^K is strict LOWER bound, sum_{k=0}^{K+1} is strict UPPER bound.
    check(F(0, 1) <= x <= F(4, 1) and K >= 3 and K % 2 == 1, "cos_taylor_bounds domain")
    s = F(0, 1)
    num = F(1, 1)
    fact = 1
    x2 = x * x
    for k in range(K + 1):
        term = num * F(1, fact)
        s = s + term if k % 2 == 0 else s - term
        num *= x2
        fact *= (2 * k + 1) * (2 * k + 2)
    lo = s
    hi = s + num * F(1, fact)
    check(lo < hi, "cos_taylor_bounds bracket")
    return lo, hi


def cos_pi_L_bounds(L_frac, pi_lo, pi_hi):
    check(F(0, 1) < L_frac < F(1, 1), "L in (0,1)")
    c_lo, _ = cos_taylor_bounds(pi_hi * L_frac, 9)
    _, c_hi = cos_taylor_bounds(pi_lo * L_frac, 9)
    D_R = 1000000
    t_lo = c_lo * D_R
    t_hi = c_hi * D_R
    lo_n = t_lo.numerator // t_lo.denominator
    hi_n = (t_hi.numerator + t_hi.denominator - 1) // t_hi.denominator
    if lo_n < -D_R:
        lo_n = -D_R
    if hi_n > D_R:
        hi_n = D_R
    check(F(lo_n, D_R) <= c_lo and c_hi <= F(hi_n, D_R) and lo_n <= hi_n, "cos(pi*L) rounded enclosure sound")
    return lo_n, hi_n, D_R


def build_cheb_and_comb(max_H):
    T_cheb = [[1], [0, 1]]
    for h in range(2, max_H + 1):
        cur = [0] * (h + 1)
        for k, v in enumerate(T_cheb[h - 1]):
            cur[k + 1] += 2 * v
        for k, v in enumerate(T_cheb[h - 2]):
            cur[k] -= v
        T_cheb.append(cur)
    comb = [[0] * (max_H + 1) for _ in range(max_H + 1)]
    for i in range(max_H + 1):
        comb[i][0] = 1
        for j in range(1, i + 1):
            comb[i][j] = comb[i - 1][j - 1] + comb[i - 1][j]
    lcm_row = [1] * (max_H + 1)
    for h in range(1, max_H + 1):
        L_h = 1
        for k in range(h + 1):
            g = gcd(L_h, comb[h][k])
            L_h = (L_h // g) * comb[h][k]
        lcm_row[h] = L_h
    return T_cheb, comb, lcm_row


def poly_to_bernstein_int(coeffs_num, den_c, a_num, b_num, den_ab, comb, lcm_row):
    H = len(coeffs_num) - 1
    d_num = b_num - a_num
    check(d_num > 0 and den_c > 0 and den_ab > 0, "bernstein domain")
    p = [0] * (H + 1)
    pw_poly = [1]
    den_pows = [1] * (H + 1)
    for k in range(1, H + 1):
        den_pows[k] = den_pows[k - 1] * den_ab
    for k in range(H + 1):
        scale = coeffs_num[k] * den_pows[H - k]
        for i, v in enumerate(pw_poly):
            p[i] += scale * v
        if k < H:
            nxt = [0] * (len(pw_poly) + 1)
            for i, v in enumerate(pw_poly):
                nxt[i] += v * a_num
                nxt[i + 1] += v * d_num
            pw_poly = nxt
    L_H = lcm_row[H]
    B = []
    for m in range(H + 1):
        s = 0
        for k in range(m + 1):
            s += p[k] * comb[m][k] * (L_H // comb[H][k])
        B.append(s)
    return B, den_c * den_pows[H] * L_H


def de_casteljau_split_int(B):
    H = len(B) - 1
    tri = [list(B)]
    for r in range(1, H + 1):
        prev = tri[-1]
        tri.append([prev[i] + prev[i + 1] for i in range(H - r + 1)])
    left = [tri[r][0] << (H - r) for r in range(H + 1)]
    right = [tri[H - r][r] << r for r in range(H + 1)]
    return left, right


def certify_poly_le_int(coeffs_num, den_c, a_num, b_num, den_ab, rhs_int, comb, lcm_row, max_splits=64):
    B0, tot_den = poly_to_bernstein_int(coeffs_num, den_c, a_num, b_num, den_ab, comb, lcm_row)
    if rhs_int != 0:
        sh = rhs_int * tot_den
        B0 = [x - sh for x in B0]
    stack = [B0]
    splits = 0
    while stack:
        B = stack.pop()
        if max(B) <= 0:
            continue
        if B[0] > 0 or B[-1] > 0 or splits >= max_splits:
            return False, splits
        splits += 1
        Lb, Rb = de_casteljau_split_int(B)
        stack.append(Rb)
        stack.append(Lb)
    return True, splits


def parse_cert(blob):
    lines = blob.splitlines()
    meta_s, w_s = lines[0].split("|")
    parts = meta_s.split(",")
    name = parts[0]
    D0 = F(int(parts[1]), int(parts[2]))
    T_tgt = int(parts[3])
    H = int(parts[4])
    DEN = int(parts[5])
    GRID = int(parts[6])
    w_int = [int(x) for x in w_s.split(",")]
    check(len(w_int) == H and all(w > 0 for w in w_int), f"{name} weights valid")
    rows = []
    for ln in lines[1:]:
        vals = [int(x) for x in ln.split(",")]
        check(len(vals) == 3 + H, f"{name} row length")
        rows.append((vals[0], vals[1], vals[2], vals[3:]))
    return name, D0, T_tgt, H, DEN, GRID, w_int, rows


def psi_T(T, d):
    S = d - F(1, T)
    if S <= 0:
        return F(1, T * T)
    k = floor_frac(T * S * F(1, 2))
    ss = F(0, 1)
    for j in range(k + 1):
        term = S * F(1, 2) - F(j, T)
        if term > 0:
            ss += term * term
    return F(1, T * T) + F(24, T) * ss


def mult_order(b, p):
    cur = b % p
    t = 1
    while cur != 1:
        cur = (cur * b) % p
        t += 1
    return t


def run_audit_1():
    pi_lo, pi_hi = make_pi_bounds()
    T_cheb, comb, lcm_row = build_cheb_and_comb(24)

    all_blobs = [CERT_T26_THIRD, CERT_P29_325, CERT_P19_380, CERT_P17_397, CERT_T58_QUARTER]
    total_rows = 0
    total_splits = 0
    summary = {}

    for blob in all_blobs:
        name, D0, T_tgt, H, DEN, GRID, w_int, rows = parse_cert(blob)
        W = sum(w_int)
        check(H <= T_tgt, f"{name}: H <= T automatically forces H < p for every prime p with ord_p(b) >= T")
        check(F(rows[0][0], GRID) == D0 and rows[-1][1] == GRID, f"{name}: full interval [D0, 1] covered")
        cert_splits = 0
        for idx_r, (i0, i1, a0, a_h) in enumerate(rows):
            check(i0 < i1, f"{name} row {idx_r} non-empty")
            if idx_r > 0:
                check(i0 == rows[idx_r - 1][1], f"{name} row {idx_r} contiguous")
            L0 = F(i0, GRID)
            L1 = F(i1, GRID)
            num = F(a0, DEN) - (L1 - D0)
            check(num > 0, f"{name} row {idx_r} num > 0")
            den = F(0, 1)
            for h in range(H):
                den += F(a_h[h] * a_h[h], DEN * DEN * w_int[h])
            check(T_tgt * num * num > 4 * W * den, f"{name} row {idx_r} strict dual ratio > W/T")

            Q_num = [0] * (H + 1)
            Q_num[0] = a0
            for h in range(1, H + 1):
                ah_val = 2 * a_h[h - 1]
                for k, cv in enumerate(T_cheb[h]):
                    Q_num[k] += ah_val * cv
            lo_n, hi_n, D_R = cos_pi_L_bounds(L0, pi_lo, pi_hi)
            ok1, sp1 = certify_poly_le_int(Q_num, DEN, -D_R, hi_n, D_R, 0, comb, lcm_row)
            ok2, sp2 = certify_poly_le_int(Q_num, DEN, lo_n, D_R, D_R, 1, comb, lcm_row)
            check(ok1 and ok2, f"{name} row {idx_r} Bernstein certified")
            cert_splits += sp1 + sp2

        total_rows += len(rows)
        total_splits += cert_splits
        summary[name] = (D0, T_tgt, H, len(rows), cert_splits)

    # Verify strict improvements over LeVeque 1965 & Phase 57 discrete psi_T:
    check(summary["T26_third"][0] == F(19999, 60000) < F(1, 3), "T26_third strictly < 1/3")
    check(summary["p29_325"][0] == F(13, 40) < F(3303, 10000) < F(1, 3), "p29 beats Phase 57 3303/10000")
    check(
        F(1, 3) - F(13, 40) == F(1, 120) and F(1, 120) == F(250, 91) * F(91, 30000),
        "p29 margin exact 250/91x Phase 57",
    )
    check(summary["p19_380"][0] == F(19, 50) < F(479, 1250), "p19 beats Phase 57 479/1250")
    check(summary["p17_397"][0] == F(397, 1000) < F(1993, 5000), "p17 beats Phase 57 1993/5000")
    check(summary["T58_quarter"][0] == F(14999, 60000) < F(1, 4), "T58_quarter strictly < 1/4")

    # Concrete prime order verifications showing failures of LeVeque / discrete psi_T cleared by Theorem 1:
    check(mult_order(3, 109) == 27, "ord_109(3) = 27")
    phi_3_109 = F(1, 27) * (1 - F(1, 109 * 109)) + F(1, 109 * 109)
    check(phi_3_109 > F(1, 27), "continuous LeVeque fails at base-3 p=109")

    check(mult_order(2, 2731) == 26, "ord_2731(2) = 26")
    phi_2_2731 = F(1, 26) * (1 - F(1, 2731 * 2731)) + F(1, 2731 * 2731)
    check(psi_T(26, F(1, 3)) < phi_2_2731, "discrete psi_26 ALSO fails 1/3 at base-2 p=2731")

    check(mult_order(2, 59) == 58 and mult_order(2, 61) == 60 and mult_order(2, 67) == 66, "base-2 orders at 59,61,67")
    for p_q, T_q in ((59, 58), (61, 60)):
        phi_q = F(1, T_q) * (1 - F(1, p_q * p_q)) + F(1, p_q * p_q)
        check(psi_T(T_q, F(1, 4)) < phi_q, f"discrete psi_{T_q} fails 1/4 at base-2 p={p_q}")
    check(59 - 1 == 58, "59 is smallest possible prime with ord >= 58")

    # Jackson O((log T)/sqrt(T)) exact algebraic identities:
    for K in range(2, 51):
        lhs = K * K + 2 * sum((K - m) * (K - m) for m in range(1, K))
        check(3 * lhs == K * (2 * K * K + 1), f"Jackson norm K={K}")
    for T in range(4, 201):
        K = ceil_isqrt(T)
        check(2 * K - 2 < T, f"Jackson degree 2*ceil(sqrt({T}))-2 < {T}")

    return len(all_blobs), total_rows, total_splits


# ---------------------------------------------------------------------------
# Audit 2: Theorem 2 — Complete BA-266 Closure at p = 23 & 1-Block q >= -12
# ---------------------------------------------------------------------------

def exact_disc_frac(pts):
    s = sorted(pts)
    m = len(s)
    mx = F(0, 1)
    mn = F(0, 1)
    for i, x in enumerate(s):
        hi = F(i + 1, m) - x
        lo = F(i, m) - x
        if hi > mx:
            mx = hi
        if lo < mn:
            mn = lo
    return mx - mn


def fifth_root_bounds(val):
    check(val > 0, "fifth_root positive")
    D = 10000000
    lo = 0
    hi = D
    while frac_pow(F(hi, D), 5) <= val:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if frac_pow(F(mid, D), 5) <= val:
            lo = mid
        else:
            hi = mid
    check(frac_pow(F(lo, D), 5) <= val < frac_pow(F(hi, D), 5), "fifth_root exact bracket")
    return F(lo, D), F(hi, D)


def run_audit_2():
    pows3_23 = [mod_pow(3, r, 23) for r in range(11)]
    inv3 = mod_pow(3, 21, 23)
    check((3 * inv3) % 23 == 1, "inv3 mod 23")
    inv3_pows = [mod_pow(inv3, r, 23) for r in range(11)]

    x_ss = F(662, 88573)
    ds_ss = [
        exact_disc_frac([(int_pow(3, r) * x_ss + F((pows3_23[r] * k) % 23, 23)) % 1 for r in range(11)])
        for k in range(23)
    ]
    s5_ss = sum((frac_pow(F(d.denominator, d.numerator), 5) for d in ds_ss), F(0, 1))
    check(s5_ss < 23 * int_pow(3, 5), "x** M_-5 > 1/3")

    # Exact closure of R1-W-Recheck-Sol's reapplied-offset non-uniform weight w = 1/5 on {1,2,3,8,18}
    S_idx = (1, 2, 3, 8, 18)
    for r in range(11):
        avg_r = F(0, 1)
        for j in range(23):
            for k in S_idx:
                d = ds_ss[(j + inv3_pows[r] * k) % 23]
                avg_r += F(1, 5) * frac_pow(F(d.denominator, d.numerator), 5)
        check(avg_r == s5_ss, f"phase r={r} exact shift-average identity")

    gt_third_cnt = 0
    lt_third_cnt = 0
    j0_hi = None
    j22_lo = None
    for j in range(23):
        sum_lo = F(0, 1)
        sum_hi = F(0, 1)
        for r in range(11):
            mean_neg5 = F(0, 1)
            for k in S_idx:
                d = ds_ss[(j + inv3_pows[r] * k) % 23]
                mean_neg5 += F(1, 5) * frac_pow(F(d.denominator, d.numerator), 5)
            inv_m = F(mean_neg5.denominator, mean_neg5.numerator)
            r_lo, r_hi = fifth_root_bounds(inv_m)
            sum_lo += r_lo
            sum_hi += r_hi
        avg_lo = sum_lo * F(1, 11)
        avg_hi = sum_hi * F(1, 11)
        if avg_lo > F(1, 3):
            gt_third_cnt += 1
        elif avg_hi < F(1, 3):
            lt_third_cnt += 1
        else:
            check(False, f"unresolved bracket at j={j}")
        if j == 0:
            j0_hi = avg_hi
        if j == 22:
            j22_lo = avg_lo
    check(gt_third_cnt == 14 and lt_third_cnt == 9, f"exact 14/23 shifts > 1/3, got {gt_third_cnt}/{lt_third_cnt}")
    check(j0_hi < F(1831787, 5500000) < F(1, 3), "j=0 reproduces R1-W-Recheck-Sol < 1831787/5500000 < 1/3")
    check(j22_lo > F(37, 100) > F(1, 3), "j=22 strictly > 37/100 > 1/3")

    # Tiny-denominator 1-block witness u_** = 665/47996 at p = 23:
    u_ss = F(665, 47996)
    pts_u = [(int_pow(3, r) * u_ss) % 1 for r in range(11)]
    ds_u = [
        exact_disc_frac([(pts_u[r] + F((pows3_23[r] * k) % 23, 23)) % 1 for r in range(11)])
        for k in range(23)
    ]
    min_u = min(ds_u)
    avg_u = sum(ds_u, F(0, 1)) * F(1, 23)
    cnt_gt_third = sum(1 for d in ds_u if d > F(1, 3))
    check(min_u == F(1859831, 6071494), f"u_** exact min_k = 1859831/6071494, got {min_u}")
    check(min_u > F(3, 10) > F(75, 253), "u_** min_k > 3/10 > max period-11 min 75/253")
    check(avg_u > F(358, 1000) > F(1, 3), "u_** arithmetic mean > 0.358 > 1/3")
    check(cnt_gt_third == 14, f"u_** has 14/23 translates > 1/3, got {cnt_gt_third}")

    for q in range(1, 13):
        sq = sum((frac_pow(F(d.denominator, d.numerator), q) for d in ds_u), F(0, 1))
        check(sq < 23 * int_pow(3, q), f"u_** M_-{q} > 1/3")
    s13 = sum((frac_pow(F(d.denominator, d.numerator), 13) for d in ds_u), F(0, 1))
    check(s13 > 23 * int_pow(3, 13), "u_** M_-13 < 1/3 (exact integer cutoff q = -12)")

    return gt_third_cnt, min_u, cnt_gt_third


# ---------------------------------------------------------------------------
# Audit 3: Theorem 3 — Universal All-Base Prime-Power Full-Alphabet Law &
#          Exact Companion Discrepancy-Gap Bridges
# ---------------------------------------------------------------------------

def intersects_K(L_bound, R_bound, b, d):
    check(L_bound < R_bound, "open interval non-empty")
    min_K = F(1, b - 1) if d == 0 else F(0, 1)
    max_K = F(b - 2, b - 1) if d == b - 1 else F(1, 1)
    cur = [(0, 1)]
    while cur:
        nxt = []
        for num, den in cur:
            lo = F(num, den) + min_K * F(1, den)
            hi = F(num, den) + max_K * F(1, den)
            if hi <= L_bound or lo >= R_bound:
                continue
            if L_bound <= lo and hi <= R_bound and lo < hi:
                return True
            for e in range(b):
                if e == d:
                    continue
                nxt.append((num * b + e, den * b))
        cur = nxt
    return False


def exact_carry_horizons_arc(lo_arc, hi_arc, m, b, d, max_depth=16):
    horizons = []
    for j in range(m):
        lo = (lo_arc + j) * F(1, m)
        hi = (hi_arc + j) * F(1, m)
        if intersects_K(lo, hi, b, d):
            return None
        cur = [(0, 1)]
        found = None
        for dep in range(1, max_depth + 1):
            nxt = []
            for num, den in cur:
                for e in range(b):
                    if e == d:
                        continue
                    if F(num * b + e + 1, den * b) > lo and F(num * b + e, den * b) < hi:
                        nxt.append((num * b + e, den * b))
            if not nxt:
                found = dep
                break
            cur = nxt
        horizons.append(found if found is not None else ("gt", max_depth))
    return tuple(horizons)


def max_cyclic_gap_upper_bound(b, d, m, s):
    check(b >= 3 and 0 <= d < b and m >= 1 and s >= 1, "max_cyclic_gap_upper_bound args")
    allowed = [e for e in range(b) if e != d]
    v_min = allowed[0]
    v_max = allowed[-1]
    bs = int_pow(b, s)
    den = (b - 1) * bs
    prefixes = [0]
    for _ in range(s):
        nxt = []
        for a in prefixes:
            ab = a * b
            for e in allowed:
                nxt.append(ab + e)
        prefixes = nxt
    pts_set = set()
    for a in prefixes:
        base_num = a * (b - 1)
        for v in (v_min, v_max):
            num = m * (base_num + v)
            pts_set.add(F(num % den, den))
    pts = sorted(pts_set)
    check(len(pts) >= 1, "non-empty finite image subset")
    max_gap = F(1, 1) - pts[-1] + pts[0]
    for i in range(len(pts) - 1):
        g = pts[i + 1] - pts[i]
        if g > max_gap:
            max_gap = g
    return len(pts), max_gap


def check_coset_full_alphabet(b, p, e, k):
    pe = int_pow(p, e)
    pk = int_pow(p, k)
    M = pe * pk
    check((b - 1) % pe == 0 and ((b - 1) // pe) % p != 0, f"v_{p}({b}-1)={e}")
    check(mod_pow(b, pk, M) == 1, f"b^{pk} = 1 mod {M}")
    check(mod_pow(b, pk // p, M) != 1, f"b^{pk // p} != 1 mod {M}")
    for r in range(1, pe):
        if gcd(r, p) != 1:
            continue
        seen = set()
        cur = r
        for _ in range(pk):
            d = (b * cur) // M
            cur = (b * cur) % M
            seen.add(d)
        check(len(seen) == b, f"base {b} p={p} e={e} k={k} coset {r} hits all {b} digits")
        check(cur == r, f"base {b} coset {r} returns after {pk} steps")


def exact_sqrt_digits(n, b, count):
    scale = int_pow(b, count)
    val = isqrt(n * scale * scale)
    check(val * val < n * scale * scale < (val + 1) * (val + 1), f"sqrt({n}) exact isqrt bracket")
    frac_int = val % scale
    digs = []
    cur = frac_int
    for _ in range(count):
        digs.append(cur % b)
        cur //= b
    digs.reverse()
    return digs


def exact_phi_digits(b, count):
    scale = int_pow(b, count)
    s5 = isqrt(5 * scale * scale)
    check(s5 * s5 < 5 * scale * scale < (s5 + 1) * (s5 + 1), "sqrt(5) exact bracket")
    q = (s5 - scale) // 2
    check(
        (2 * q + scale) * (2 * q + scale) < 5 * scale * scale < (2 * q + 2 + scale) * (2 * q + 2 + scale),
        "phi exact bracket",
    )
    digs = []
    cur = q
    for _ in range(count):
        digs.append(cur % b)
        cur //= b
    digs.reverse()
    return digs


def exact_mul_phi_digits(m, b, count):
    scale = int_pow(b, count)
    s5m = isqrt(5 * m * m * scale * scale)
    check(s5m * s5m < 5 * m * m * scale * scale < (s5m + 1) * (s5m + 1), f"{m}*sqrt(5) exact bracket")
    tot = (m * scale + s5m) // 2
    check(
        (2 * tot - m * scale) * (2 * tot - m * scale) < 5 * m * m * scale * scale
        < (2 * tot + 2 - m * scale) * (2 * tot + 2 - m * scale),
        f"{m}*phi exact bracket",
    )
    frac_int = tot % scale
    digs = []
    cur = frac_int
    for _ in range(count):
        digs.append(cur % b)
        cur //= b
    digs.reverse()
    return digs


def run_audit_3():
    # 3a. Universal All-Base Prime-Power Coset Verification:
    towers = [
        (4, 3, 1, 2), (4, 3, 1, 3), (4, 3, 1, 4),
        (5, 2, 2, 3), (5, 2, 2, 4), (5, 2, 2, 5),
        (6, 5, 1, 2),
        (8, 7, 1, 2),
        (9, 2, 3, 4), (9, 2, 3, 5),
        (10, 3, 2, 3), (10, 3, 2, 4),
    ]
    for b, p, e, k in towers:
        check_coset_full_alphabet(b, p, e, k)

    # Subcase B (p=2, e=1, b = 3 mod 4): separate base case b=3 (f=2, k=3),
    # plus generic-range cases b=7 (f=3, k=6) and b=11 (f=2, k=6)
    for b_sb, f_sb, k_sb in ((3, 2, 3), (7, 3, 6), (11, 2, 6)):
        M = int_pow(2, k_sb + 1)
        P = int_pow(2, k_sb + 1 - f_sb)
        check(mod_pow(b_sb, P, M) == 1 and mod_pow(b_sb, P // 2, M) != 1, f"Subcase B order b={b_sb}")
        for a in range(1, M, 2):
            seen = set()
            cur = a
            for _ in range(P):
                seen.add((b_sb * cur) // M)
                cur = (b_sb * cur) % M
            check(len(seen) == b_sb, f"Subcase B b={b_sb} a={a} hits all {b_sb} digits")

    # 3b. Sharp counterexamples at threshold k-1 and exact minimal lengths:
    cur = 1
    b4_ninth = []
    for _ in range(3):
        b4_ninth.append((4 * cur) // 9)
        cur = (4 * cur) % 9
    check(b4_ninth == [0, 1, 3] and cur == 1 and (2 not in b4_ninth), "1/9 = 0.bar(013)_4 in K_4(2)")

    Q5 = int_pow(4, 5)
    c5 = (Q5 - 1) // 3
    check(exact_carry_horizons_arc(F(c5, Q5), F(c5 + 1, Q5), 9, 4, 0) is None, "b=4 m=9 1^5 escapes K_4(0)")
    Q6 = int_pow(4, 6)
    c6 = (Q6 - 1) // 3
    h6_d0 = exact_carry_horizons_arc(F(c6, Q6), F(c6 + 1, Q6), 9, 4, 0, max_depth=14)
    h6_d1 = exact_carry_horizons_arc(F(c6, Q6), F(c6 + 1, Q6), 9, 4, 1, max_depth=14)
    h6_d2 = exact_carry_horizons_arc(F(c6, Q6), F(c6 + 1, Q6), 9, 4, 2, max_depth=14)
    h6_d3 = exact_carry_horizons_arc(F(c6, Q6), F(c6 + 1, Q6), 9, 4, 3, max_depth=14)
    check(h6_d0 is not None and h6_d0[5] == ("gt", 14), f"b=4 m=9 1^6 d=0 unbounded at j=5, got {h6_d0}")
    check(max(h6_d1) == 4 and max(h6_d2) == 5 and max(h6_d3) == 7, "b=4 m=9 1^6 sharp horizons (4,5,7) for d=1,2,3")
    ep_j5 = F(5 * Q6 + c6 + 1, 9 * Q6)
    check(ep_j5 == F(3641, 6144), f"exact endpoint 3641/6144, got {ep_j5}")
    pref_code = 2 * int_pow(4, 5) + 1 * int_pow(4, 4) + 1 * int_pow(4, 3) + 3 * int_pow(4, 2) + 2 * 4 + 3
    check(ep_j5 == F(pref_code, Q6) + F(1, 3 * Q6), "3641/6144 = 0.211323 bar(1)_4 exact")
    lo_j5 = F(5 * Q6 + c6, 9 * Q6)
    check(ep_j5 - lo_j5 == F(1, 9 * Q6) and F(1, int_pow(4, 8)) < ep_j5 - lo_j5 < F(1, int_pow(4, 7)), "exact delay onset h >= 8")
    for h_del in range(8, 16):
        yh = ep_j5 - F(1, int_pow(4, h_del))
        check(lo_j5 < yh < ep_j5, f"b=4 m=9 1^6 delayed witness h={h_del}")
    Q7 = int_pow(4, 7)
    c7 = (Q7 - 1) // 3
    h7 = [max(exact_carry_horizons_arc(F(c7, Q7), F(c7 + 1, Q7), 9, 4, d, max_depth=14)) for d in range(4)]
    h7_2 = [max(exact_carry_horizons_arc(F(2 * c7, Q7), F(2 * c7 + 1, Q7), 9, 4, d, max_depth=14)) for d in range(4)]
    check(h7 == [8, 4, 5, 7] and h7_2 == [7, 5, 4, 8], f"b=4 m=9 1^7/2^7 sharp finite horizons, got {h7}/{h7_2}")

    # Base 5: m=4 counterexample 1/16 = 0.bar(0124)_5 in K_5(3), and m=8 minimal 1^7 with horizons (7,8,5,5,8)
    cur = 1
    b5_16 = []
    for _ in range(4):
        b5_16.append((5 * cur) // 16)
        cur = (5 * cur) % 16
    check(b5_16 == [0, 1, 2, 4] and cur == 1 and (3 not in b5_16), "1/16 = 0.bar(0124)_5 in K_5(3)")
    Q5_6 = int_pow(5, 6)
    c5_6 = (Q5_6 - 1) // 4
    check(any(exact_carry_horizons_arc(F(c5_6, Q5_6), F(c5_6 + 1, Q5_6), 8, 5, d, 12) is None for d in range(5)), "b=5 m=8 1^6 escapes")
    Q5_7 = int_pow(5, 7)
    c5_7 = (Q5_7 - 1) // 4
    h5_7 = [max(exact_carry_horizons_arc(F(c5_7, Q5_7), F(c5_7 + 1, Q5_7), 8, 5, d, 12)) for d in range(5)]
    check(h5_7 == [7, 8, 5, 5, 8], f"b=5 m=8 1^7 horizons, got {h5_7}")

    # Base 10: classic counterexample at m=9: 1/81 = 0.bar(012345679)_10 in K_10(8)
    cur = 1
    b10_81 = []
    for _ in range(9):
        b10_81.append((10 * cur) // 81)
        cur = (10 * cur) % 81
    check(b10_81 == [0, 1, 2, 3, 4, 5, 6, 7, 9] and cur == 1 and (8 not in b10_81), "1/81 = 0.bar(012345679)_10 omits 8")
    # Base 10, m=27: certify 1^25 forces all 10 decimal digits purely via common prefix (horizon <= 26)
    Q10_25 = int_pow(10, 25)
    c10_25 = (Q10_25 - 1) // 9
    max_h10 = 0
    for j in range(27):
        lo = F(j * Q10_25 + c10_25, 27 * Q10_25)
        hi = F(j * Q10_25 + c10_25 + 1, 27 * Q10_25)
        seen = set()
        a_lo, a_hi = lo, hi
        for t in range(1, 28):
            d1 = (10 * a_lo).numerator // (10 * a_lo).denominator
            num2, den2 = (10 * a_hi).numerator, (10 * a_hi).denominator
            d2 = (num2 - 1) // den2
            check(d1 == d2, f"b=10 m=27 j={j} t={t} common prefix")
            seen.add(d1)
            a_lo = 10 * a_lo - d1
            a_hi = 10 * a_hi - d1
            if len(seen) == 10:
                if t > max_h10:
                    max_h10 = t
                break
        check(len(seen) == 10, f"b=10 m=27 1^25 j={j} forces all 10 digits")
    check(max_h10 == 26, f"b=10 m=27 1^25 max common-prefix horizon = 26, got {max_h10}")

    # 3c. Exact Companion Discrepancy-Gap Bridges gamma_{b, d}(m):
    check(exact_carry_horizons_arc(F(2, 9), F(1, 3), 2, 3, 1) == (2, 1), "b=3 m=2 (2/9,1/3) K_3(1) gap")
    check(exact_carry_horizons_arc(F(2, 3), F(7, 9), 2, 3, 1) == (1, 2), "b=3 m=2 (2/3,7/9) K_3(1) gap")
    # On full maximal gap (1/3, 2/3) of 2*K_3(0) = 2*K_3(2) = K_3(1), j=1 touches 5/6=0.2 bar(1)_3 in K_3(0)
    # and j=0 touches 1/6=0.0 bar(1)_3 in K_3(2); interior subarc (4/9, 5/9) has sharp finite horizon 2!
    check(exact_carry_horizons_arc(F(1, 3), F(2, 3), 2, 3, 0, max_depth=12) == (1, ("gt", 12)), "b=3 m=2 (1/3,2/3) K_3(0) full gap")
    check(exact_carry_horizons_arc(F(1, 3), F(2, 3), 2, 3, 2, max_depth=12) == (("gt", 12), 1), "b=3 m=2 (1/3,2/3) K_3(2) full gap")
    check(exact_carry_horizons_arc(F(4, 9), F(5, 9), 2, 3, 0) == (1, 2), "b=3 m=2 (4/9,5/9) K_3(0) finite horizon")
    check(exact_carry_horizons_arc(F(4, 9), F(5, 9), 2, 3, 2) == (2, 1), "b=3 m=2 (4/9,5/9) K_3(2) finite horizon")
    check(exact_carry_horizons_arc(F(4, 9), F(5, 9), 4, 3, 1) == (2, 1, 1, 2), "b=3 m=4 (4/9,5/9) K_3(1) gap")
    h8_gap = exact_carry_horizons_arc(F(38, 81), F(43, 81), 8, 3, 1)
    check(h8_gap == (3, 2, 4, 1, 1, 4, 2, 3), f"b=3 m=8 (38/81,43/81) K_3(1) horizons, got {h8_gap}")
    check(F(25, 81) == F(2, 9) + F(2, 27) + F(1, 81) and (8 * F(25, 81)) % 1 == F(38, 81), "38/81 exact boundary in 8*K_3(1)")
    check(F(56, 81) == F(2, 3) + F(2, 81) and (8 * F(56, 81)) % 1 == F(43, 81), "43/81 exact boundary in 8*K_3(1)")

    check(not intersects_K(F(0, 1), F(1, 3), 4, 0), "b=4 m=1 (0,1/3) disjoint K_4(0)")
    check(not intersects_K(F(2, 3), F(1, 1), 4, 3), "b=4 m=1 (2/3,1) disjoint K_4(3)")
    check(not intersects_K(F(1, 4), F(1, 2), 4, 1), "b=4 m=1 (1/4,1/2) disjoint K_4(1)")
    check(exact_carry_horizons_arc(F(0, 1), F(1, 6), 2, 4, 0, 12)[0] == 1, "b=4 m=2 (0,1/6) j=0 horizon 1")
    check(not intersects_K(F(1, 2), F(7, 12), 4, 0) and F(7, 12) == F(2, 4) + F(1, 12), "b=4 m=2 (0,1/6) j=1 exact endpoint 7/12 = 0.2 bar(1)_4")
    check(exact_carry_horizons_arc(F(5, 8), F(3, 4), 2, 4, 1, 12) == (1, 2), "b=4 m=2 (5/8,3/4) K_4(1) horizons (1,2)")

    # Global cyclic-endpoint upper bounds certifying exact largest-gap maximality:
    n_3_1_8, g_3_1_8 = max_cyclic_gap_upper_bound(3, 1, 8, 5)
    check(n_3_1_8 == 63 and g_3_1_8 == F(5, 81), f"global gamma_(3,1)(8) <= 5/81 at s=5 (63 pts), got {n_3_1_8}, {g_3_1_8}")
    n_4_1_2, g_4_1_2 = max_cyclic_gap_upper_bound(4, 1, 2, 2)
    check(n_4_1_2 == 8 and g_4_1_2 == F(1, 8), f"global gamma_(4,1)(2) <= 1/8 at s=2 (8 pts), got {n_4_1_2}, {g_4_1_2}")
    _, g_4_0_1 = max_cyclic_gap_upper_bound(4, 0, 1, 1)
    check(g_4_0_1 == F(1, 3), f"global gamma_(4,0)(1) <= 1/3 at s=1, got {g_4_0_1}")
    _, g_4_3_1 = max_cyclic_gap_upper_bound(4, 3, 1, 1)
    check(g_4_3_1 == F(1, 3), f"global gamma_(4,3)(1) <= 1/3 at s=1, got {g_4_3_1}")
    _, g_4_0_2 = max_cyclic_gap_upper_bound(4, 0, 2, 2)
    check(g_4_0_2 == F(1, 6), f"global gamma_(4,0)(2) <= 1/6 at s=2, got {g_4_0_2}")
    _, g_3_0_2 = max_cyclic_gap_upper_bound(3, 0, 2, 1)
    check(g_3_0_2 == F(1, 3), f"global gamma_(3,0)(2) <= 1/3 at s=1, got {g_3_0_2}")
    _, g_3_2_2 = max_cyclic_gap_upper_bound(3, 2, 2, 1)
    check(g_3_2_2 == F(1, 3), f"global gamma_(3,2)(2) <= 1/3 at s=1, got {g_3_2_2}")

    # 3d. Finite certificate check on first 300 exact base-4 and base-3 digits of sqrt(2) and phi:
    s2_b4 = exact_sqrt_digits(2, 4, 300)
    s2_2_b4 = exact_sqrt_digits(8, 4, 300)
    phi_b4 = exact_phi_digits(4, 300)
    phi_2_b4 = exact_mul_phi_digits(2, 4, 300)
    b4_hits = 0
    for x_digs, mx_digs in ((s2_b4, s2_2_b4), (phi_b4, phi_2_b4)):
        for n in range(295):
            if mx_digs[n] == 2 and mx_digs[n + 1] in (2, 3):
                check(1 in x_digs[n:n + 2], f"b=4 m=2 (5/8,3/4) forces 1 at n={n}")
                b4_hits += 1

    s2_b3 = exact_sqrt_digits(2, 3, 300)
    s2_8_b3 = exact_sqrt_digits(128, 3, 300)
    phi_b3 = exact_phi_digits(3, 300)
    phi_8_b3 = exact_mul_phi_digits(8, 3, 300)
    b3_gap_hits = 0
    for x_digs, mx_digs in ((s2_b3, s2_8_b3), (phi_b3, phi_8_b3)):
        for n in range(292):
            code4 = mx_digs[n] * 27 + mx_digs[n + 1] * 9 + mx_digs[n + 2] * 3 + mx_digs[n + 3]
            if 38 <= code4 <= 42:
                check(1 in x_digs[n:n + 4], f"b=3 m=8 (38/81,43/81) forces 1 within 4 at n={n}")
                b3_gap_hits += 1
    check(b4_hits >= 50 and b3_gap_hits >= 20, f"classical finite hits b4={b4_hits} b3={b3_gap_hits}")

    return len(towers), max_h10, b4_hits, b3_gap_hits


# ---------------------------------------------------------------------------
# Embedded Exact Rational Weighted-Fourier Dual Certificate Data (Theorem 1)
# Format:
#   Line 0: name,D0_num,D0_den,T,H,DEN,GRID|w_1,...,w_H
#   Lines 1+: i0,i1,a0,a_1,...,a_H  (representing [i0/GRID, i1/GRID] and
#             P(t) = (a0 + 2*sum_{h=1}^H a_h cos(2*pi*h*t)) / DEN)
# ---------------------------------------------------------------------------

CERT_T26_THIRD = """
T26_third,19999,60000,26,20,50000,60000|476,154,101,73,48,32,22,16,12,11,9,8,8,7,6,5,4,3,3,2
19999,20000,11420,10258,7209,3474,415,-1117,-1140,-370,330,487,182,-189,-301,-130,111,203,112,-36,-109,-84,-27
20000,20160,11473,10304,7232,3469,390,-1147,-1163,-381,329,488,181,-193,-306,-132,111,205,113,-37,-110,-85,-27
20160,20320,11631,10420,7254,3401,286,-1222,-1174,-347,361,485,148,-223,-305,-106,135,206,95,-54,-114,-78,-22
20320,20480,11785,10534,7274,3330,180,-1294,-1181,-310,392,479,114,-250,-301,-79,158,205,77,-69,-115,-71,-18
20480,20640,11944,10656,7296,3255,68,-1368,-1185,-270,423,470,77,-277,-294,-48,180,200,54,-85,-113,-58,-9
20640,20740,12088,10771,7312,3175,-39,-1429,-1175,-224,450,455,40,-299,-283,-18,199,192,29,-103,-108,-38,8
20740,20840,12193,10853,7325,3122,-114,-1475,-1173,-196,467,444,14,-313,-274,2,211,185,12,-112,-102,-26,17
20840,20940,12301,10935,7337,3069,-188,-1520,-1170,-168,484,433,-11,-327,-264,22,221,175,-5,-120,-95,-14,24
20940,21040,12415,11018,7347,3013,-263,-1564,-1166,-139,500,420,-37,-339,-254,43,230,164,-21,-126,-88,-2,31
21040,21140,12525,11100,7357,2956,-338,-1606,-1161,-110,515,406,-62,-350,-241,63,237,152,-38,-131,-79,10,36
21140,21240,12640,11184,7365,2898,-413,-1647,-1154,-82,529,392,-88,-360,-227,84,241,140,-52,-134,-71,21,42
21240,21340,12754,11268,7372,2837,-489,-1686,-1146,-54,541,376,-112,-368,-214,102,245,128,-67,-138,-62,32,47
21340,21440,12869,11347,7376,2776,-563,-1723,-1134,-24,553,360,-135,-374,-199,121,248,115,-82,-141,-53,42,51
21440,21540,12971,11417,7374,2714,-632,-1754,-1117,8,566,345,-157,-377,-182,139,250,101,-97,-143,-45,50,53
21540,21640,13070,11483,7369,2652,-701,-1782,-1099,40,577,329,-178,-380,-164,157,250,85,-111,-143,-36,58,54
21640,21740,13168,11546,7363,2589,-768,-1808,-1080,74,588,313,-199,-380,-145,175,249,70,-123,-142,-27,65,54
21740,21840,13262,11608,7355,2525,-835,-1833,-1059,107,599,296,-219,-379,-125,191,246,53,-135,-139,-17,71,54
21840,21940,13352,11668,7344,2461,-899,-1855,-1036,140,608,279,-237,-377,-105,207,242,37,-145,-136,-8,76,54
21940,22040,13449,11727,7334,2397,-965,-1876,-1012,173,616,261,-254,-373,-86,222,239,21,-155,-132,2,81,54
22040,22140,13542,11785,7321,2332,-1029,-1895,-986,206,623,244,-270,-369,-66,235,233,5,-165,-128,11,85,53
22140,22240,13630,11842,7308,2266,-1092,-1912,-960,237,629,226,-286,-363,-45,247,226,-10,-172,-123,21,89,52
22240,22340,13723,11897,7294,2201,-1154,-1927,-933,269,634,207,-302,-356,-24,259,218,-26,-179,-117,30,93,50
22340,22440,13811,11952,7281,2137,-1215,-1943,-904,304,640,187,-317,-347,-2,270,207,-44,-184,-108,38,92,47
22440,22540,13899,12008,7266,2071,-1277,-1958,-876,335,644,168,-332,-338,20,279,197,-60,-187,-100,47,93,45
22540,22640,13992,12063,7250,2004,-1337,-1969,-846,366,646,149,-343,-328,40,287,186,-75,-192,-92,55,95,42
22640,22740,14081,12117,7234,1938,-1397,-1980,-815,397,648,129,-356,-316,61,294,173,-90,-194,-83,62,94,39
22740,22840,14167,12172,7219,1872,-1456,-1991,-784,430,649,107,-368,-303,84,299,158,-106,-193,-72,68,91,36
22840,22940,14260,12227,7201,1804,-1516,-2000,-753,458,648,87,-378,-290,103,304,146,-119,-194,-63,75,91,33
22940,23000,14337,12274,7183,1742,-1567,-2002,-718,487,645,66,-387,-276,122,306,130,-133,-192,-53,81,89,30
23000,23060,14391,12307,7173,1702,-1601,-2007,-699,506,645,52,-393,-265,136,306,119,-141,-189,-46,83,86,28
23060,23120,14444,12339,7162,1661,-1636,-2010,-677,524,642,40,-397,-256,147,307,110,-149,-188,-40,86,84,26
23120,23180,14498,12372,7151,1619,-1670,-2013,-657,540,640,28,-401,-247,158,308,101,-156,-187,-34,89,83,25
23180,23240,14551,12406,7140,1577,-1706,-2016,-636,556,637,15,-405,-238,169,308,92,-163,-185,-27,92,81,23
23240,23300,14605,12440,7129,1536,-1741,-2020,-616,574,635,2,-409,-226,182,307,81,-169,-181,-20,93,78,21
23300,23360,14663,12480,7120,1491,-1779,-2022,-593,591,630,-12,-412,-215,193,306,70,-177,-177,-11,96,71,13
23360,23420,14721,12520,7111,1447,-1817,-2025,-569,609,626,-26,-415,-203,205,305,58,-184,-171,-2,96,64,6
23420,23480,14778,12560,7101,1403,-1854,-2027,-546,627,621,-40,-417,-190,217,302,46,-190,-165,7,97,57,-1
23480,23540,14839,12600,7091,1358,-1892,-2030,-523,644,616,-54,-419,-177,229,299,34,-195,-158,16,97,50,-7
23540,23600,14897,12641,7080,1312,-1930,-2031,-500,660,610,-69,-421,-164,240,296,22,-200,-151,25,96,43,-13
23600,23660,14959,12681,7069,1267,-1968,-2033,-476,677,604,-83,-422,-150,251,292,10,-204,-143,33,95,35,-18
23660,23720,15021,12721,7058,1220,-2005,-2033,-453,692,597,-96,-423,-137,262,288,-2,-208,-136,42,94,28,-24
23720,23780,15082,12763,7045,1172,-2042,-2031,-429,706,590,-109,-422,-124,271,284,-13,-212,-129,50,94,20,-30
23780,23840,15146,12803,7032,1124,-2077,-2029,-405,721,582,-122,-422,-110,280,279,-24,-215,-123,57,94,13,-36
23840,23900,15197,12831,7015,1081,-2105,-2021,-378,735,575,-135,-422,-98,286,271,-36,-218,-115,66,95,9,-39
23900,23960,15247,12859,6997,1038,-2132,-2012,-351,749,566,-148,-421,-87,292,263,-49,-221,-107,74,96,5,-41
23960,24020,15299,12887,6979,995,-2160,-2003,-324,763,558,-161,-420,-75,298,255,-61,-223,-98,82,96,1,-43
24020,24080,15350,12915,6961,951,-2187,-1993,-297,776,549,-174,-419,-63,304,246,-73,-225,-89,90,96,-4,-45
24080,24140,15398,12942,6943,908,-2213,-1983,-270,789,539,-188,-418,-50,308,236,-86,-225,-79,98,95,-8,-46
24140,24200,15450,12970,6924,864,-2240,-1974,-243,802,530,-200,-415,-38,313,227,-97,-226,-70,105,93,-13,-48
24200,24260,15502,12997,6905,821,-2265,-1963,-216,814,520,-213,-413,-26,318,217,-109,-225,-60,111,91,-17,-49
24260,24320,15550,13024,6886,777,-2290,-1952,-189,825,509,-226,-410,-13,321,206,-120,-224,-50,117,89,-22,-51
24320,24380,15603,13051,6866,733,-2316,-1941,-162,836,499,-238,-407,-1,325,196,-131,-223,-41,123,87,-27,-52
24380,24440,15656,13077,6846,690,-2340,-1929,-136,847,488,-250,-403,11,328,185,-141,-221,-31,129,84,-31,-53
24440,24500,15706,13104,6826,646,-2365,-1917,-109,857,476,-262,-399,24,330,175,-152,-219,-21,134,80,-36,-54
24500,24560,15758,13131,6806,602,-2390,-1905,-82,867,465,-273,-394,36,333,163,-162,-217,-10,138,76,-40,-54
24560,24620,15807,13156,6785,559,-2413,-1892,-54,876,453,-285,-389,48,334,152,-172,-214,1,142,72,-44,-54
24620,24680,15861,13183,6765,515,-2438,-1879,-27,886,441,-296,-384,61,336,140,-181,-210,11,145,68,-48,-54
24680,24740,15910,13208,6743,472,-2460,-1866,-1,895,429,-308,-379,73,337,127,-191,-205,20,148,63,-52,-54
24740,24800,15962,13234,6722,427,-2483,-1854,25,903,416,-319,-373,86,337,114,-199,-200,30,149,59,-56,-54
24800,24860,16015,13259,6701,385,-2505,-1839,52,912,404,-330,-367,99,337,101,-208,-194,40,151,54,-59,-54
24860,24920,16066,13286,6679,340,-2528,-1826,78,920,391,-340,-359,112,337,88,-215,-188,49,152,49,-63,-54
24920,24980,16116,13310,6657,297,-2548,-1809,104,927,378,-350,-353,122,335,76,-223,-183,58,155,45,-66,-54
24980,25040,16168,13336,6635,252,-2570,-1794,130,933,366,-359,-345,135,334,64,-229,-178,66,156,40,-69,-53
25040,25100,16217,13361,6612,209,-2591,-1778,156,938,352,-367,-338,145,332,52,-236,-172,76,157,35,-72,-52
25100,25160,16269,13385,6590,166,-2610,-1761,182,943,338,-376,-330,155,330,40,-242,-166,85,158,30,-75,-52
25160,25220,16320,13410,6567,122,-2631,-1745,208,949,325,-384,-322,166,328,28,-248,-159,92,158,25,-78,-51
25220,25280,16368,13436,6544,77,-2653,-1729,234,955,311,-393,-312,180,324,14,-253,-150,100,156,19,-79,-49
25280,25340,16425,13461,6522,35,-2673,-1714,260,961,297,-403,-303,192,320,-1,-257,-141,108,154,14,-80,-48
25340,25400,16471,13486,6499,-9,-2692,-1695,286,965,282,-409,-294,201,316,-13,-262,-134,116,153,9,-81,-46
25400,25460,16526,13510,6476,-52,-2709,-1677,311,968,269,-417,-285,211,312,-26,-266,-126,124,153,4,-83,-45
25460,25520,16576,13535,6452,-96,-2728,-1658,336,971,255,-423,-276,220,307,-38,-270,-119,131,151,-1,-85,-44
25520,25580,16627,13561,6428,-141,-2748,-1641,362,974,240,-429,-265,231,302,-51,-273,-110,138,148,-7,-85,-42
25580,25640,16681,13587,6405,-185,-2768,-1624,388,978,225,-437,-253,243,296,-65,-275,-100,143,143,-12,-85,-40
25640,25700,16732,13611,6381,-228,-2786,-1605,413,980,210,-443,-243,252,290,-77,-277,-91,150,141,-17,-85,-39
25700,25760,16781,13635,6357,-272,-2801,-1585,438,981,196,-448,-233,260,284,-89,-279,-83,156,138,-21,-86,-38
25760,25820,16835,13661,6333,-316,-2819,-1564,463,982,181,-453,-223,268,277,-101,-281,-74,162,135,-27,-85,-36
25820,25880,16885,13686,6309,-359,-2837,-1545,489,984,165,-459,-210,278,268,-115,-280,-63,166,130,-31,-84,-33
25880,25940,16935,13711,6284,-403,-2853,-1525,514,985,149,-464,-198,287,260,-128,-280,-53,170,126,-35,-83,-32
25940,26000,16989,13736,6260,-447,-2869,-1504,539,985,134,-468,-187,294,253,-139,-280,-44,175,122,-39,-82,-30
26000,26060,17041,13761,6235,-491,-2885,-1482,563,984,119,-471,-176,301,245,-151,-280,-34,180,117,-44,-81,-28
26060,26120,17094,13786,6210,-535,-2901,-1461,588,984,102,-476,-163,310,235,-164,-278,-24,183,112,-47,-79,-26
26120,26180,17148,13818,6186,-583,-2920,-1439,614,983,86,-478,-149,317,226,-176,-276,-13,186,104,-52,-75,-19
26180,26240,17205,13852,6161,-633,-2939,-1416,640,980,70,-479,-135,325,217,-188,-275,-2,189,96,-58,-70,-11
26240,26300,17261,13885,6136,-682,-2957,-1393,666,979,53,-481,-121,332,206,-200,-271,9,190,87,-63,-65,-4
26300,26360,17321,13917,6111,-731,-2976,-1370,692,976,37,-482,-105,340,195,-212,-268,21,191,77,-66,-59,3
26360,26420,17380,13950,6085,-780,-2993,-1346,718,974,20,-483,-90,346,184,-224,-263,32,191,68,-70,-53,10
26420,26480,17438,13983,6058,-829,-3009,-1322,743,971,3,-484,-74,353,171,-234,-257,42,191,60,-73,-47,17
26480,26540,17495,14011,6031,-875,-3022,-1296,768,966,-15,-485,-60,358,159,-244,-251,53,190,51,-77,-41,22
26540,26600,17537,14031,6003,-915,-3027,-1266,791,958,-35,-487,-47,361,147,-252,-242,66,190,41,-81,-38,25
26600,26660,17585,14051,5974,-955,-3032,-1237,814,950,-54,-488,-34,364,136,-260,-233,78,189,33,-85,-35,29
26660,26720,17634,14073,5944,-998,-3039,-1209,838,943,-71,-488,-22,366,123,-268,-225,90,189,25,-88,-33,30
26720,26780,17688,14094,5914,-1041,-3046,-1180,860,935,-89,-488,-9,368,110,-276,-217,101,189,17,-92,-31,32
26780,26840,17735,14113,5885,-1081,-3049,-1150,882,926,-107,-488,3,369,98,-282,-207,113,187,8,-95,-28,34
26840,26900,17781,14132,5855,-1121,-3053,-1120,903,916,-126,-488,16,370,85,-288,-197,123,185,-1,-98,-25,36
26900,26960,17829,14151,5824,-1162,-3056,-1089,924,906,-144,-487,29,371,73,-293,-187,134,182,-10,-101,-21,37
26960,27020,17876,14170,5794,-1202,-3059,-1059,944,896,-162,-486,41,371,60,-298,-176,143,178,-18,-103,-18,39
27020,27080,17921,14188,5763,-1242,-3061,-1028,964,885,-179,-484,54,371,48,-302,-165,153,174,-27,-104,-14,41
27080,27140,17972,14207,5732,-1282,-3063,-998,984,873,-197,-482,66,371,35,-306,-154,162,170,-36,-106,-10,43
27140,27200,18021,14226,5701,-1322,-3065,-967,1003,862,-214,-479,79,370,23,-309,-143,170,165,-44,-107,-6,45
27200,27260,18066,14243,5670,-1361,-3065,-936,1021,850,-231,-476,91,369,10,-311,-132,178,160,-53,-107,-2,46
27260,27320,18116,14262,5639,-1402,-3067,-905,1039,837,-247,-473,104,367,-3,-314,-121,186,154,-61,-107,3,47
27320,27380,18167,14280,5607,-1443,-3069,-874,1058,825,-263,-468,116,365,-15,-316,-110,193,148,-70,-106,8,48
27380,27440,18211,14298,5576,-1482,-3069,-842,1075,811,-280,-464,128,362,-27,-317,-98,200,142,-78,-105,12,48
27440,27500,18262,14316,5543,-1522,-3069,-811,1092,798,-295,-459,140,360,-40,-319,-86,206,135,-85,-104,17,50
27500,27560,18311,14333,5511,-1561,-3068,-780,1109,784,-311,-454,151,356,-52,-319,-74,212,128,-93,-103,21,51
27560,27660,18366,14355,5474,-1608,-3071,-747,1129,774,-326,-450,163,353,-64,-320,-63,218,121,-99,-101,25,52
27660,27760,18446,14384,5419,-1672,-3068,-695,1155,750,-352,-441,181,346,-84,-318,-42,226,109,-110,-98,31,53
27760,27860,18529,14413,5365,-1739,-3067,-643,1182,727,-377,-430,202,337,-106,-316,-21,231,95,-119,-92,38,52
27860,27960,18612,14442,5310,-1803,-3065,-591,1208,702,-402,-418,221,328,-127,-312,0,235,79,-127,-85,44,51
27960,28060,18689,14470,5254,-1866,-3057,-538,1230,676,-424,-406,238,318,-145,-307,20,240,66,-135,-81,50,51
28060,28160,18775,14499,5197,-1933,-3053,-484,1252,650,-444,-393,254,307,-164,-302,39,242,51,-143,-73,56,50
28160,28260,18858,14528,5141,-1997,-3047,-432,1275,625,-467,-378,271,294,-183,-294,59,242,36,-147,-66,60,48
28260,28360,18938,14557,5084,-2061,-3040,-379,1296,597,-487,-363,287,280,-201,-285,79,242,21,-151,-58,63,46
28360,28460,19023,14584,5026,-2124,-3030,-326,1314,570,-506,-349,301,267,-217,-275,97,241,7,-156,-51,68,45
28460,28560,19104,14614,4969,-2188,-3023,-272,1334,542,-525,-332,316,251,-235,-264,117,237,-9,-156,-42,69,42
28560,28620,19180,14638,4915,-2244,-3010,-221,1347,511,-542,-313,329,235,-250,-252,134,232,-23,-157,-33,71,40
28620,28680,19227,14655,4879,-2281,-3002,-190,1356,494,-551,-303,336,226,-258,-244,144,230,-32,-158,-29,73,39
28680,28780,19287,14677,4841,-2328,-3000,-154,1371,478,-562,-293,343,215,-267,-236,155,227,-40,-158,-23,73,36
28780,28840,19361,14702,4786,-2384,-2986,-103,1383,447,-577,-273,355,197,-281,-221,172,218,-54,-155,-15,73,34
28840,28900,19413,14719,4750,-2421,-2978,-71,1390,429,-586,-262,360,186,-288,-213,181,214,-62,-155,-10,74,33
28900,28960,19464,14736,4714,-2459,-2970,-39,1398,411,-594,-251,366,175,-295,-204,190,210,-70,-153,-5,74,31
28960,29020,19518,14761,4677,-2502,-2964,-4,1408,392,-601,-238,372,163,-304,-194,200,203,-79,-149,3,72,23
29020,29080,19573,14786,4640,-2546,-2958,31,1417,373,-609,-224,377,149,-312,-184,209,196,-87,-144,11,69,15
29080,29140,19631,14811,4602,-2588,-2951,65,1426,353,-617,-210,383,135,-319,-172,218,189,-95,-139,18,66,8
29140,29200,19686,14835,4565,-2629,-2944,100,1434,333,-623,-197,388,121,-325,-161,226,181,-103,-133,24,62,0
29200,29260,19743,14859,4526,-2672,-2936,135,1442,314,-629,-183,392,107,-332,-149,234,172,-110,-127,31,58,-6
29260,29320,19803,14883,4487,-2715,-2928,170,1449,294,-635,-168,396,92,-338,-138,241,164,-116,-120,37,54,-13
29320,29380,19860,14907,4448,-2757,-2917,205,1453,274,-639,-155,398,79,-343,-127,248,156,-124,-114,44,50,-20
29380,29480,19913,14924,4407,-2794,-2901,242,1457,251,-647,-142,401,69,-345,-114,254,146,-133,-109,51,49,-24
29480,29580,19997,14949,4341,-2852,-2877,298,1461,215,-656,-119,404,48,-349,-92,264,129,-145,-101,59,48,-27
29580,29680,20074,14971,4277,-2904,-2847,353,1461,177,-664,-97,407,28,-350,-69,270,110,-156,-92,68,45,-30
29680,29780,20151,14992,4213,-2957,-2817,408,1459,139,-670,-73,409,7,-350,-47,275,91,-166,-81,77,42,-33
29780,29880,20236,15013,4148,-3008,-2787,461,1456,101,-676,-50,410,-13,-349,-24,279,71,-175,-70,85,38,-36
29880,29980,20317,15034,4083,-3059,-2756,515,1453,64,-680,-26,410,-34,-347,-2,281,51,-181,-57,92,34,-39
29980,30080,20397,15054,4017,-3110,-2724,567,1448,27,-683,-3,409,-55,-343,21,281,31,-186,-45,97,29,-41
30080,30180,20476,15074,3951,-3160,-2691,619,1441,-10,-684,21,407,-75,-339,42,279,11,-189,-32,102,23,-44
30180,30280,20563,15094,3885,-3210,-2657,671,1433,-46,-684,44,404,-95,-333,63,277,-8,-192,-18,107,17,-46
30280,30380,20639,15113,3817,-3258,-2622,722,1424,-81,-682,67,399,-114,-326,84,273,-26,-193,-5,111,11,-48
30380,30480,20723,15131,3751,-3306,-2586,772,1412,-118,-679,89,394,-132,-318,103,269,-46,-194,9,113,4,-49
30480,30580,20804,15150,3683,-3354,-2549,821,1402,-153,-675,111,387,-150,-309,122,263,-64,-192,21,115,-3,-51
30580,30680,20885,15167,3616,-3401,-2513,870,1390,-188,-672,135,380,-170,-298,143,253,-83,-188,34,114,-9,-50
30680,30780,20965,15186,3547,-3450,-2477,920,1378,-223,-665,157,370,-188,-287,162,245,-100,-182,47,111,-16,-50
30780,30880,21048,15203,3480,-3493,-2437,967,1363,-256,-659,178,361,-204,-274,179,235,-117,-178,59,111,-22,-51
30880,30980,21131,15220,3410,-3540,-2398,1015,1348,-289,-650,198,350,-220,-262,196,225,-132,-172,71,108,-28,-51
30980,31080,21214,15238,3342,-3585,-2360,1062,1333,-324,-642,220,337,-239,-246,214,211,-147,-162,82,103,-33,-49
31080,31180,21295,15254,3273,-3628,-2318,1108,1314,-356,-632,239,325,-253,-232,228,199,-162,-155,92,100,-39,-48
31180,31280,21377,15271,3204,-3671,-2276,1153,1295,-388,-621,258,312,-266,-216,243,185,-176,-146,102,95,-44,-47
31280,31380,21458,15289,3134,-3715,-2235,1199,1277,-420,-609,278,297,-281,-198,257,169,-188,-134,110,88,-47,-44
31380,31480,21543,15306,3062,-3759,-2192,1244,1257,-449,-596,294,282,-294,-182,269,155,-199,-124,119,82,-53,-43
31480,31580,21625,15323,2992,-3801,-2149,1288,1237,-481,-582,313,265,-307,-162,281,137,-208,-111,125,74,-55,-41
31580,31680,21706,15340,2922,-3842,-2104,1331,1214,-510,-568,329,249,-317,-143,291,121,-218,-100,131,68,-58,-39
31680,31780,21790,15357,2850,-3883,-2059,1373,1191,-540,-552,345,231,-327,-123,300,103,-226,-87,136,60,-60,-36
31780,31880,21874,15377,2778,-3927,-2014,1417,1167,-570,-535,361,211,-337,-102,309,83,-231,-72,139,50,-61,-30
31880,31980,21965,15407,2700,-3975,-1965,1463,1141,-597,-516,373,190,-346,-81,316,65,-238,-56,142,36,-62,-16
31980,32080,22059,15434,2623,-4022,-1916,1508,1114,-626,-496,387,168,-354,-59,323,45,-242,-40,142,22,-60,-3
32080,32180,22153,15461,2544,-4070,-1867,1553,1087,-653,-475,399,144,-361,-35,328,24,-244,-23,139,8,-57,8
32180,32280,22235,15477,2472,-4101,-1814,1589,1052,-681,-451,413,123,-366,-13,328,1,-242,-4,138,-4,-56,16
32280,32380,22311,15489,2401,-4128,-1759,1621,1015,-707,-427,426,103,-368,8,325,-21,-240,15,138,-16,-57,22
32380,32480,22397,15502,2324,-4162,-1704,1657,982,-731,-405,436,83,-368,31,323,-43,-239,31,138,-25,-56,24
32480,32580,22477,15513,2251,-4188,-1648,1688,945,-755,-381,446,62,-367,52,318,-64,-235,49,136,-35,-56,27
32580,32680,22556,15522,2179,-4213,-1591,1718,906,-777,-356,455,42,-366,73,312,-85,-229,66,132,-45,-54,30
32680,32780,22633,15531,2106,-4238,-1534,1746,867,-798,-330,463,22,-363,93,304,-105,-221,82,128,-55,-52,33
32780,32880,22713,15539,2033,-4261,-1476,1773,828,-818,-304,470,2,-360,113,296,-124,-213,98,122,-65,-49,36
32880,32980,22796,15547,1959,-4284,-1419,1799,788,-836,-278,476,-19,-355,132,286,-143,-203,113,115,-74,-46,39
32980,33080,22871,15554,1886,-4304,-1361,1823,748,-853,-251,481,-39,-349,150,274,-160,-192,127,108,-83,-42,42
33080,33180,22955,15562,1812,-4325,-1302,1846,708,-868,-224,485,-59,-343,168,263,-176,-180,139,99,-91,-38,45
33180,33280,23033,15568,1738,-4346,-1244,1869,668,-884,-197,488,-80,-335,187,248,-191,-166,151,89,-97,-32,46
33280,33380,23117,15575,1665,-4367,-1186,1893,626,-898,-169,490,-102,-326,205,234,-206,-151,161,76,-102,-26,47
33380,33480,23192,15581,1590,-4385,-1127,1912,585,-910,-141,491,-121,-316,221,218,-219,-136,170,66,-107,-21,49
33480,33580,23275,15587,1515,-4405,-1067,1933,543,-921,-114,489,-140,-305,236,204,-231,-121,179,54,-111,-14,50
33580,33680,23357,15592,1441,-4422,-1009,1952,502,-934,-85,488,-161,-293,252,185,-242,-103,184,42,-113,-8,50
33680,33780,23436,15597,1367,-4439,-948,1969,459,-942,-58,485,-180,-280,265,168,-252,-87,190,30,-115,-2,50
33780,33880,23517,15603,1289,-4456,-888,1987,418,-950,-30,482,-199,-266,279,150,-260,-70,194,18,-116,5,50
33880,33980,23601,15608,1215,-4472,-828,2003,375,-958,-2,477,-217,-251,291,130,-267,-52,196,5,-116,11,49
33980,34080,23681,15612,1139,-4486,-767,2017,332,-963,25,471,-234,-236,301,111,-273,-35,199,-7,-115,17,49
34080,34180,23764,15617,1064,-4501,-706,2031,289,-969,54,464,-252,-219,312,90,-278,-16,198,-19,-113,22,47
34180,34280,23846,15622,988,-4514,-644,2043,245,-972,81,456,-268,-202,320,69,-281,2,198,-31,-111,27,46
34280,34380,23928,15627,911,-4527,-582,2055,202,-975,109,447,-284,-184,328,49,-283,19,195,-42,-107,32,44
34380,34480,24011,15632,833,-4541,-520,2067,158,-977,137,436,-300,-164,335,27,-283,37,191,-53,-102,36,42
34480,34580,24093,15637,755,-4553,-456,2077,114,-976,162,425,-313,-146,340,6,-283,54,187,-64,-97,41,40
34580,34680,24177,15642,677,-4565,-393,2087,70,-976,190,412,-327,-124,344,-16,-280,72,181,-74,-91,43,38
34680,34780,24265,15657,592,-4582,-325,2097,23,-973,217,397,-340,-103,348,-39,-277,90,172,-85,-79,49,25
34780,34880,24358,15671,504,-4598,-255,2107,-24,-970,242,379,-352,-79,352,-61,-272,107,161,-95,-66,52,12
34880,34980,24454,15685,416,-4613,-186,2116,-70,-966,269,362,-364,-54,353,-84,-265,123,149,-103,-52,55,0
34980,35080,24550,15697,327,-4627,-117,2123,-117,-959,294,343,-374,-29,352,-107,-257,138,136,-109,-38,55,-11
35080,35180,24631,15700,248,-4627,-50,2119,-165,-947,320,326,-382,-9,347,-126,-246,155,122,-118,-28,59,-18
35180,35280,24717,15700,170,-4625,15,2114,-212,-936,346,309,-389,12,341,-147,-233,171,109,-126,-20,61,-21
35280,35380,24798,15699,93,-4621,80,2105,-259,-923,372,291,-395,32,333,-166,-219,185,95,-134,-10,63,-24
35380,35480,24880,15697,16,-4617,145,2096,-305,-909,397,272,-400,52,325,-184,-203,197,79,-140,0,64,-27
35480,35580,24960,15695,-61,-4611,209,2087,-350,-893,421,253,-405,73,315,-201,-186,208,63,-144,10,64,-30
35580,35680,25041,15692,-137,-4605,273,2075,-395,-877,444,233,-408,93,303,-217,-168,217,47,-146,20,64,-33
35680,35780,25124,15689,-215,-4598,336,2064,-439,-860,466,212,-411,113,291,-233,-150,224,30,-147,31,62,-35
35780,35880,25207,15685,-292,-4590,400,2050,-481,-842,487,191,-411,132,279,-246,-132,230,14,-148,41,60,-39
35880,35980,25287,15681,-368,-4580,462,2034,-523,-822,506,170,-411,150,265,-258,-113,236,-3,-148,50,59,-41
35980,36080,25372,15676,-446,-4572,526,2020,-565,-802,524,149,-409,167,252,-270,-94,239,-19,-145,60,55,-44
36080,36180,25451,15671,-521,-4561,588,2002,-605,-781,542,127,-407,185,236,-280,-74,241,-35,-142,69,51,-45
36180,36280,25540,15666,-600,-4552,650,1988,-646,-761,560,104,-404,205,219,-290,-53,240,-50,-136,76,45,-47
36280,36380,25618,15660,-675,-4539,710,1968,-685,-737,575,83,-400,220,203,-297,-34,240,-66,-131,84,41,-48
36380,36480,25703,15655,-753,-4527,772,1950,-723,-715,589,61,-394,237,185,-303,-15,237,-80,-124,91,36,-50
36480,36580,25785,15649,-828,-4514,833,1930,-761,-691,603,38,-388,252,167,-309,6,233,-94,-116,96,31,-50
36580,36680,25867,15642,-904,-4500,893,1908,-797,-666,615,17,-380,265,149,-313,25,229,-107,-109,102,25,-51
36680,36780,25949,15636,-980,-4486,952,1887,-835,-641,627,-7,-372,280,128,-315,46,222,-120,-99,105,19,-49
36780,36880,26030,15629,-1058,-4471,1013,1864,-870,-616,636,-28,-362,293,110,-317,64,215,-131,-90,109,13,-50
36880,36980,26114,15622,-1133,-4456,1072,1841,-905,-590,646,-51,-351,305,89,-317,84,206,-142,-79,111,7,-49
36980,37080,26193,15616,-1209,-4439,1132,1816,-940,-562,654,-72,-339,316,68,-315,102,196,-152,-68,112,1,-48
37080,37180,26276,15608,-1284,-4421,1190,1790,-972,-535,662,-94,-327,326,48,-313,120,186,-161,-58,114,-4,-47
37180,37280,26359,15602,-1361,-4403,1249,1764,-1006,-506,668,-116,-314,335,25,-308,138,174,-168,-46,113,-9,-45
37280,37380,26441,15594,-1436,-4384,1307,1735,-1037,-477,673,-137,-300,343,4,-303,155,162,-175,-35,112,-14,-43
37380,37480,26521,15587,-1513,-4364,1365,1706,-1068,-448,677,-158,-285,350,-17,-297,172,148,-181,-24,110,-19,-41
37480,37580,26609,15584,-1595,-4345,1426,1677,-1099,-417,679,-179,-268,356,-39,-290,188,134,-186,-10,105,-26,-35
37580,37680,26700,15586,-1682,-4328,1491,1647,-1132,-386,679,-200,-247,363,-64,-281,203,116,-187,5,96,-34,-23
37680,37780,26792,15586,-1769,-4309,1556,1615,-1164,-353,678,-222,-226,367,-88,-271,218,98,-187,20,85,-40,-11
37780,37880,26884,15586,-1858,-4287,1620,1580,-1192,-320,673,-240,-206,369,-109,-261,232,82,-188,35,75,-47,2
37880,37980,26973,15580,-1936,-4259,1675,1542,-1218,-284,671,-262,-186,371,-131,-246,243,61,-185,49,67,-53,11
37980,38080,27056,15569,-2012,-4228,1729,1501,-1242,-248,667,-280,-167,369,-151,-229,254,40,-184,63,61,-57,15
38080,38180,27136,15557,-2085,-4194,1780,1458,-1264,-211,663,-299,-148,366,-170,-211,262,20,-182,76,55,-61,18
38180,38280,27214,15543,-2156,-4159,1828,1414,-1283,-173,657,-318,-129,362,-187,-192,269,-2,-178,89,48,-65,21
38280,38380,27294,15529,-2227,-4124,1877,1370,-1301,-136,649,-335,-109,358,-204,-173,274,-22,-172,101,40,-68,24
38380,38480,27375,15515,-2298,-4088,1924,1325,-1318,-99,641,-352,-90,352,-220,-153,277,-42,-165,113,31,-70,27
38480,38580,27456,15500,-2370,-4051,1971,1280,-1334,-63,631,-367,-69,345,-235,-133,279,-62,-157,123,22,-72,31
38580,38680,27537,15485,-2440,-4013,2016,1234,-1348,-26,621,-382,-50,337,-249,-113,280,-81,-148,132,12,-73,34
38680,38780,27617,15469,-2512,-3975,2062,1188,-1361,9,609,-396,-29,329,-263,-92,279,-99,-137,140,2,-72,37
38780,38880,27702,15453,-2582,-3938,2107,1142,-1375,46,596,-410,-7,319,-276,-70,276,-117,-124,145,-8,-70,39
38880,38980,27785,15436,-2653,-3898,2151,1096,-1386,81,583,-422,14,308,-288,-49,272,-133,-112,150,-18,-69,42
38980,39080,27865,15419,-2723,-3858,2193,1048,-1394,115,569,-433,34,297,-298,-28,268,-148,-101,155,-28,-67,45
39080,39180,27945,15402,-2792,-3819,2235,1001,-1404,152,553,-444,55,283,-308,-5,260,-164,-85,156,-37,-63,45
39180,39280,28027,15384,-2863,-3776,2277,954,-1411,184,537,-452,76,270,-316,15,254,-176,-72,158,-46,-61,48
39280,39380,28111,15366,-2932,-3736,2318,906,-1419,220,521,-461,97,255,-324,37,243,-189,-57,157,-54,-55,48
39380,39480,28193,15347,-3002,-3694,2357,857,-1423,253,502,-468,116,241,-329,58,235,-201,-43,157,-63,-51,50
39480,39580,28273,15329,-3070,-3651,2396,808,-1427,287,484,-474,136,224,-334,79,223,-211,-28,155,-70,-46,50
39580,39680,28353,15311,-3139,-3608,2434,759,-1431,320,465,-480,157,207,-338,101,210,-219,-12,151,-76,-40,50
39680,39780,28439,15292,-3210,-3565,2474,710,-1434,352,445,-484,177,189,-341,121,197,-226,3,145,-83,-35,50
39780,39880,28519,15273,-3279,-3520,2512,659,-1435,384,424,-486,196,171,-342,141,183,-232,17,140,-88,-29,49
39880,39980,28603,15254,-3348,-3475,2548,608,-1434,416,402,-488,214,152,-342,160,168,-238,32,134,-93,-24,49
39980,40080,28684,15235,-3416,-3429,2583,557,-1433,448,380,-489,232,132,-340,178,152,-241,46,127,-97,-19,48
40080,40180,28765,15216,-3485,-3382,2618,505,-1430,479,357,-489,249,112,-338,196,135,-243,60,120,-100,-13,46
40180,40280,28848,15197,-3554,-3335,2652,453,-1426,510,333,-488,266,91,-333,213,117,-245,74,111,-102,-8,45
40280,40340,28920,15178,-3615,-3289,2679,403,-1417,538,308,-485,282,70,-328,229,99,-243,86,101,-103,-3,43
40340,40400,28976,15172,-3664,-3259,2704,369,-1413,555,292,-481,292,56,-325,239,88,-243,95,92,-102,5,36
40400,40460,29029,15164,-3713,-3229,2728,335,-1410,574,276,-477,302,41,-321,250,75,-240,103,83,-100,12,29
40460,40520,29082,15157,-3759,-3199,2750,300,-1406,592,259,-473,312,26,-315,259,62,-238,111,73,-97,18,22
40520,40580,29137,15149,-3808,-3169,2774,266,-1401,610,243,-468,321,11,-310,269,50,-234,118,64,-94,24,15
40580,40640,29198,15141,-3858,-3136,2797,230,-1395,625,226,-463,328,-2,-306,278,39,-232,126,54,-92,30,7
40640,40700,29255,15132,-3908,-3103,2818,197,-1390,643,210,-457,337,-18,-299,286,26,-227,131,44,-88,37,0
40700,40760,29306,15121,-3948,-3070,2833,162,-1380,660,191,-452,345,-31,-292,292,12,-221,138,34,-86,42,-5
40760,40860,29357,15107,-3991,-3034,2849,124,-1370,679,172,-449,353,-43,-284,297,-2,-215,146,24,-85,46,-8
40860,40960,29442,15083,-4058,-2976,2872,66,-1353,706,144,-440,363,-65,-269,306,-25,-205,157,11,-83,51,-12
40960,41060,29526,15058,-4123,-2917,2893,9,-1334,731,115,-431,372,-85,-253,313,-47,-195,167,-2,-81,56,-14
41060,41160,29607,15033,-4183,-2858,2910,-48,-1311,755,85,-421,381,-105,-237,317,-69,-182,176,-17,-78,61,-17
41160,41260,29686,15007,-4244,-2798,2925,-104,-1288,777,55,-409,389,-124,-220,320,-89,-167,183,-32,-73,66,-20
41260,41360,29767,14981,-4305,-2737,2940,-160,-1264,798,25,-397,395,-143,-203,322,-109,-152,188,-46,-68,70,-24
41360,41460,29847,14954,-4364,-2677,2952,-215,-1238,818,-5,-384,401,-161,-185,322,-128,-136,192,-60,-62,73,-27
41460,41560,29931,14927,-4425,-2616,2966,-270,-1213,836,-33,-370,405,-179,-167,321,-146,-120,194,-73,-54,76,-31
41560,41660,30012,14899,-4483,-2555,2977,-324,-1186,853,-62,-355,408,-195,-149,319,-163,-104,195,-86,-46,78,-34
41660,41760,30092,14870,-4544,-2493,2988,-378,-1159,869,-90,-340,410,-212,-130,316,-178,-87,194,-98,-38,79,-37
41760,41860,30176,14842,-4602,-2432,2998,-430,-1133,885,-119,-324,412,-229,-109,310,-194,-68,191,-108,-29,79,-40
41860,41960,30259,14813,-4659,-2371,3007,-483,-1104,899,-146,-307,412,-243,-89,304,-208,-51,188,-118,-21,78,-42
41960,42060,30337,14783,-4716,-2308,3014,-534,-1075,911,-172,-290,411,-258,-69,297,-220,-34,184,-127,-12,78,-44
42060,42160,30424,14754,-4776,-2246,3024,-586,-1047,923,-198,-272,409,-273,-48,289,-232,-16,177,-135,-2,75,-46
42160,42260,30506,14724,-4833,-2184,3030,-636,-1018,934,-224,-254,406,-286,-28,279,-242,2,170,-140,7,73,-49
42260,42360,30587,14694,-4889,-2121,3035,-686,-987,942,-249,-235,402,-297,-8,269,-252,19,163,-147,16,70,-50
42360,42460,30667,14664,-4945,-2059,3040,-736,-956,951,-274,-216,397,-309,13,257,-260,37,154,-151,24,66,-50
42460,42560,30752,14634,-5001,-1997,3045,-785,-925,959,-299,-197,391,-320,34,244,-266,54,144,-154,33,62,-51
42560,42660,30832,14604,-5057,-1934,3048,-834,-893,965,-323,-177,384,-329,55,230,-272,71,134,-156,40,57,-51
42660,42760,30911,14574,-5112,-1871,3050,-882,-860,970,-346,-157,375,-337,75,216,-276,87,122,-157,48,53,-51
42760,42860,30995,14544,-5168,-1807,3052,-930,-827,974,-368,-136,366,-345,95,201,-279,102,111,-158,55,48,-51
42860,42920,31066,14515,-5216,-1748,3049,-973,-792,974,-389,-114,356,-351,114,184,-280,117,98,-156,61,43,-50
42920,42980,31116,14497,-5249,-1710,3049,-1001,-772,975,-402,-102,349,-355,126,174,-280,126,90,-155,65,40,-49
42980,43040,31166,14479,-5283,-1671,3049,-1030,-751,977,-415,-89,342,-358,138,163,-280,134,82,-153,68,36,-49
43040,43100,31213,14461,-5316,-1632,3049,-1058,-730,978,-427,-75,334,-360,150,152,-279,142,74,-151,71,33,-48
43100,43160,31263,14443,-5349,-1593,3048,-1086,-709,978,-440,-62,326,-363,161,141,-278,150,66,-149,73,30,-47
43160,43220,31312,14425,-5383,-1554,3047,-1114,-688,977,-451,-49,318,-364,172,130,-277,158,58,-147,76,27,-46
43220,43280,31367,14411,-5425,-1511,3049,-1146,-665,976,-462,-35,308,-367,185,119,-275,166,47,-141,79,18,-39
43280,43340,31419,14396,-5466,-1468,3050,-1178,-642,975,-473,-20,297,-368,198,106,-272,173,36,-134,81,9,-32
43340,43400,31478,14380,-5508,-1425,3052,-1210,-618,974,-484,-5,286,-369,211,93,-269,180,25,-127,82,1,-26
43400,43460,31532,14365,-5548,-1382,3050,-1240,-594,970,-495,9,275,-369,222,80,-266,187,15,-121,83,-7,-18
43460,43520,31591,14349,-5590,-1337,3049,-1270,-570,967,-505,24,263,-369,234,68,-262,193,4,-113,85,-16,-11
43520,43580,31649,14331,-5631,-1292,3048,-1301,-546,964,-515,38,251,-368,245,54,-257,199,-6,-105,84,-23,-4
43580,43640,31703,14313,-5669,-1248,3045,-1330,-521,959,-524,53,238,-367,256,40,-251,203,-17,-96,84,-30,2
43640,43700,31751,14295,-5696,-1207,3034,-1354,-492,951,-536,68,229,-365,263,27,-243,208,-29,-89,86,-36,5
43700,43760,31799,14275,-5726,-1164,3023,-1378,-465,945,-545,82,218,-362,271,13,-235,214,-40,-83,88,-40,8
43760,43820,31854,14252,-5758,-1120,3015,-1404,-439,939,-555,95,207,-358,279,-2,-228,219,-50,-79,90,-43,9
43820,43880,31904,14231,-5785,-1078,3003,-1428,-411,932,-565,109,196,-354,286,-16,-219,223,-61,-73,91,-46,10
43880,43940,31947,14210,-5811,-1036,2990,-1450,-383,923,-574,123,185,-349,292,-29,-209,226,-72,-66,92,-50,12
43940,44000,31999,14188,-5838,-994,2978,-1473,-356,915,-583,136,174,-345,298,-43,-200,229,-82,-59,93,-54,14
44000,44060,32045,14166,-5864,-952,2964,-1495,-328,905,-591,150,163,-340,303,-56,-189,231,-93,-52,94,-58,15
44060,44120,32095,14144,-5891,-909,2951,-1516,-300,896,-599,163,151,-335,308,-69,-179,232,-102,-44,94,-61,17
44120,44180,32141,14122,-5917,-867,2936,-1537,-272,885,-606,176,140,-329,312,-82,-168,233,-112,-37,93,-65,19
44180,44240,32191,14099,-5943,-824,2922,-1558,-245,875,-613,189,128,-323,316,-94,-158,233,-121,-29,93,-68,21
44240,44300,32239,14076,-5969,-781,2907,-1578,-217,864,-619,202,117,-317,320,-106,-147,232,-130,-21,91,-72,24
44300,44360,32288,14053,-5995,-739,2892,-1597,-190,853,-625,215,105,-310,323,-119,-136,232,-138,-13,90,-74,26
44360,44420,32337,14030,-6022,-695,2878,-1618,-163,841,-630,227,93,-304,326,-130,-125,230,-146,-4,88,-77,28
44420,44480,32388,14007,-6047,-653,2862,-1637,-135,829,-635,239,81,-297,329,-141,-114,229,-154,4,85,-79,30
44480,44540,32437,13983,-6072,-611,2847,-1656,-108,817,-640,251,68,-289,331,-154,-101,226,-160,13,82,-81,32
44540,44600,32483,13959,-6096,-569,2831,-1674,-81,805,-645,264,55,-281,333,-165,-88,222,-166,21,78,-82,33
44600,44660,32535,13935,-6123,-525,2816,-1693,-55,793,-648,275,43,-273,335,-176,-77,219,-171,29,75,-84,36
44660,44720,32585,13911,-6147,-483,2798,-1710,-29,780,-651,286,31,-265,335,-186,-66,215,-177,37,72,-86,38
44720,44780,32632,13887,-6171,-441,2781,-1727,-2,767,-655,298,18,-255,336,-197,-53,210,-182,44,68,-86,39
44780,44840,32683,13863,-6194,-399,2764,-1744,25,754,-657,308,6,-247,336,-206,-41,206,-187,52,64,-87,41
44840,44900,32729,13838,-6218,-357,2746,-1759,51,740,-659,318,-6,-238,335,-215,-29,201,-191,59,60,-88,43
44900,44960,32780,13813,-6244,-314,2731,-1777,77,727,-662,329,-20,-227,335,-225,-17,194,-193,66,55,-87,44
44960,45020,32833,13788,-6270,-270,2714,-1794,103,713,-662,338,-32,-218,334,-234,-6,190,-197,73,50,-87,46
45020,45080,32880,13764,-6293,-228,2696,-1810,129,699,-664,349,-46,-207,332,-243,7,182,-198,80,45,-86,47
45080,45140,32932,13739,-6316,-186,2677,-1824,155,684,-664,358,-57,-198,330,-250,18,177,-202,87,40,-86,49
45140,45200,32982,13715,-6339,-144,2659,-1840,181,670,-665,367,-70,-187,328,-258,31,169,-203,93,35,-85,49
45200,45260,33029,13690,-6362,-102,2640,-1854,207,655,-665,376,-82,-176,325,-266,43,162,-204,98,31,-84,50
45260,45320,33076,13665,-6384,-60,2620,-1868,232,640,-664,384,-94,-166,322,-272,54,155,-205,104,26,-83,51
45320,45380,33128,13641,-6407,-18,2601,-1882,258,624,-664,393,-106,-155,318,-279,65,147,-205,110,21,-81,52
45380,45440,33178,13616,-6430,24,2582,-1896,283,609,-663,401,-118,-143,314,-285,77,139,-205,115,16,-79,52
45440,45500,33226,13591,-6453,66,2563,-1909,309,593,-661,409,-131,-131,309,-291,88,131,-204,119,11,-77,52
45500,45560,33274,13567,-6476,108,2543,-1922,334,577,-659,416,-143,-120,304,-296,100,122,-203,123,6,-75,52
45560,45620,33321,13542,-6498,150,2523,-1935,359,561,-657,423,-154,-108,299,-301,111,113,-201,127,2,-73,53
45620,45680,33373,13517,-6521,192,2502,-1947,384,544,-655,430,-166,-96,293,-306,121,105,-199,131,-3,-71,53
45680,45740,33423,13492,-6543,234,2482,-1959,410,528,-651,436,-177,-84,287,-310,132,96,-197,135,-8,-68,52
45740,45800,33472,13468,-6565,276,2460,-1971,435,511,-648,442,-189,-72,281,-313,142,86,-195,138,-12,-66,52
45800,45840,33515,13445,-6584,315,2438,-1980,459,493,-643,447,-200,-59,274,-315,151,76,-191,141,-16,-63,52
45840,45880,33548,13428,-6599,343,2424,-1987,475,482,-641,451,-208,-51,270,-317,158,70,-189,143,-19,-61,51
45880,45920,33578,13412,-6614,371,2409,-1994,492,470,-638,454,-215,-42,264,-319,164,64,-186,144,-22,-60,51
45920,45960,33616,13395,-6629,400,2395,-2002,508,458,-635,458,-223,-33,259,-320,171,57,-183,145,-25,-57,51
45960,46000,33648,13378,-6644,428,2380,-2009,525,446,-632,461,-230,-25,254,-321,177,51,-180,146,-28,-55,50
46000,46040,33679,13362,-6660,458,2365,-2016,542,434,-628,463,-237,-16,248,-322,183,44,-177,147,-31,-52,49
46040,46080,33719,13347,-6681,491,2351,-2026,559,422,-623,466,-245,-6,243,-324,190,37,-173,146,-35,-46,45
46080,46120,33752,13332,-6701,523,2336,-2035,578,408,-618,468,-253,4,236,-325,197,29,-167,145,-39,-39,41
46120,46160,33791,13317,-6722,556,2321,-2044,595,395,-613,470,-261,14,230,-326,203,21,-162,144,-43,-33,37
46160,46180,33824,13304,-6738,585,2305,-2050,611,381,-607,472,-268,24,223,-327,209,14,-155,143,-47,-27,32
46180,46220,33848,13294,-6751,605,2297,-2057,622,375,-605,473,-272,30,219,-327,213,10,-153,143,-49,-24,30
46220,46260,33884,13279,-6771,637,2280,-2063,640,361,-600,474,-278,39,212,-328,219,2,-148,142,-52,-17,25
46260,46300,33923,13263,-6790,670,2263,-2070,657,348,-594,475,-286,49,206,-328,225,-6,-143,141,-55,-11,20
46300,46340,33961,13247,-6810,703,2247,-2077,675,334,-588,476,-293,59,199,-327,230,-13,-136,139,-58,-5,16
46340,46380,34001,13230,-6830,736,2230,-2085,692,320,-582,477,-300,69,191,-326,236,-21,-130,136,-61,1,12
46380,46420,34043,13212,-6849,770,2213,-2092,710,307,-576,478,-307,80,183,-326,241,-28,-124,133,-64,7,8
46420,46460,34071,13197,-6862,798,2194,-2093,726,291,-569,479,-313,88,176,-323,245,-36,-117,132,-67,12,5
46460,46500,34103,13181,-6873,825,2172,-2093,742,274,-562,480,-319,95,170,-320,249,-45,-110,131,-72,17,2
46500,46540,34133,13164,-6883,853,2151,-2093,757,258,-554,482,-324,102,162,-317,252,-53,-103,130,-76,21,-1
46540,46580,34165,13147,-6894,880,2131,-2093,773,241,-547,483,-330,110,154,-313,255,-62,-96,129,-79,25,-3
46580,46620,34197,13130,-6904,908,2110,-2093,789,225,-540,484,-336,118,146,-308,259,-70,-89,127,-82,29,-4
46620,46660,34231,13111,-6917,938,2089,-2095,805,210,-533,484,-341,126,138,-305,263,-78,-83,126,-84,32,-5
46660,46700,34268,13091,-6929,968,2069,-2097,820,196,-527,484,-345,134,129,-301,267,-85,-78,126,-87,34,-6
46700,46740,34304,13070,-6942,998,2049,-2099,836,182,-521,484,-349,142,120,-298,270,-93,-73,126,-89,36,-7
46740,46780,34341,13050,-6954,1028,2028,-2101,851,168,-514,484,-353,150,112,-294,274,-101,-67,125,-91,38,-8
46780,46840,34377,13030,-6966,1059,2006,-2102,868,152,-508,485,-358,158,103,-289,276,-108,-60,123,-94,40,-9
46840,46900,34424,13002,-6979,1099,1974,-2100,889,129,-496,485,-364,168,90,-281,279,-120,-49,120,-97,45,-10
46900,46960,34473,12973,-6993,1140,1941,-2098,911,105,-484,484,-371,179,78,-272,281,-130,-39,116,-100,49,-12
46960,47020,34520,12945,-7006,1180,1909,-2095,932,82,-471,483,-376,189,65,-264,282,-141,-27,112,-102,53,-14
47020,47080,34569,12916,-7019,1221,1876,-2092,952,58,-458,481,-382,200,53,-255,283,-151,-16,107,-104,57,-16
47080,47140,34619,12887,-7033,1262,1844,-2089,972,35,-446,479,-387,210,40,-246,283,-160,-5,101,-106,61,-18
47140,47200,34667,12857,-7046,1302,1811,-2085,991,12,-432,477,-392,220,27,-236,283,-169,6,96,-107,65,-20
47200,47260,34715,12828,-7058,1342,1777,-2080,1010,-11,-419,474,-396,229,15,-227,282,-177,16,91,-108,69,-22
47260,47320,34768,12797,-7072,1384,1744,-2076,1029,-32,-406,471,-400,239,3,-217,281,-184,27,85,-109,73,-25
47320,47380,34813,12767,-7084,1424,1710,-2071,1046,-55,-392,467,-403,247,-9,-207,280,-192,36,78,-109,77,-27
47380,47440,34863,12737,-7095,1463,1677,-2066,1064,-77,-378,464,-407,256,-22,-196,277,-198,47,72,-109,79,-29
47440,47500,34914,12707,-7106,1502,1644,-2060,1082,-99,-364,460,-410,265,-35,-185,274,-205,57,65,-108,82,-31
47500,47560,34962,12677,-7118,1543,1610,-2054,1098,-121,-350,455,-412,273,-46,-175,271,-211,67,58,-107,85,-33
47560,47620,35014,12645,-7131,1584,1576,-2050,1116,-142,-336,449,-414,282,-59,-165,268,-215,76,50,-106,88,-36
47620,47680,35064,12615,-7142,1623,1543,-2043,1132,-163,-322,444,-416,290,-72,-153,263,-220,85,43,-104,90,-37
47680,47740,35114,12584,-7153,1662,1509,-2035,1147,-184,-308,438,-417,297,-83,-142,259,-225,95,37,-102,92,-40
47740,47800,35162,12553,-7165,1702,1476,-2029,1163,-205,-293,432,-418,304,-96,-130,254,-229,103,29,-99,92,-42
47800,47860,35209,12521,-7176,1741,1442,-2021,1178,-226,-279,426,-419,310,-107,-118,249,-232,111,22,-96,94,-44
47860,47920,35262,12490,-7186,1779,1409,-2014,1192,-246,-264,420,-419,317,-119,-106,243,-235,119,15,-94,95,-46
47920,47980,35311,12459,-7197,1818,1375,-2006,1207,-267,-250,413,-419,323,-131,-94,237,-238,127,7,-90,95,-47
47980,48040,35361,12428,-7207,1856,1341,-1998,1221,-287,-235,406,-418,329,-142,-82,231,-240,135,0,-87,96,-48
48040,48100,35407,12397,-7217,1895,1307,-1989,1235,-307,-220,398,-417,334,-153,-70,224,-241,142,-7,-83,96,-50
48100,48160,35459,12366,-7228,1933,1273,-1981,1248,-327,-205,391,-416,339,-164,-58,217,-242,148,-14,-80,96,-51
48160,48220,35510,12335,-7238,1971,1239,-1972,1261,-346,-190,383,-414,344,-175,-45,210,-243,155,-21,-76,96,-52
48220,48280,35560,12304,-7248,2010,1206,-1963,1274,-366,-175,374,-412,349,-186,-33,202,-243,160,-28,-71,95,-53
48280,48340,35610,12273,-7258,2048,1171,-1954,1287,-385,-161,366,-409,352,-196,-21,194,-243,166,-34,-68,95,-54
48340,48400,35659,12241,-7268,2086,1137,-1944,1299,-403,-146,357,-407,356,-206,-9,186,-242,171,-41,-63,94,-55
48400,48460,35706,12210,-7278,2125,1103,-1935,1311,-423,-130,348,-403,359,-216,4,177,-241,175,-47,-59,92,-55
48460,48520,35760,12179,-7288,2163,1068,-1925,1322,-441,-115,339,-400,362,-226,17,169,-239,180,-54,-55,92,-56
48520,48580,35809,12148,-7297,2200,1033,-1915,1334,-459,-99,329,-396,364,-235,29,160,-237,184,-60,-50,90,-56
48580,48640,35856,12118,-7307,2238,998,-1904,1345,-478,-85,319,-391,367,-244,41,150,-235,187,-66,-46,89,-56
48640,48700,35909,12087,-7316,2276,963,-1893,1356,-496,-69,309,-385,370,-253,53,141,-231,191,-72,-42,87,-55
48700,48760,35957,12056,-7326,2314,929,-1882,1366,-514,-54,298,-379,371,-262,65,131,-228,193,-77,-37,86,-55
48760,48820,36007,12024,-7336,2353,893,-1870,1377,-532,-38,288,-373,372,-270,78,121,-224,196,-82,-32,83,-55
48820,48880,36059,11993,-7346,2392,858,-1859,1387,-550,-22,276,-367,373,-278,90,111,-220,197,-87,-27,81,-55
48880,48940,36113,11963,-7365,2439,819,-1848,1399,-569,-5,263,-358,373,-288,104,99,-214,197,-93,-17,71,-50
48940,49000,36170,11932,-7383,2486,779,-1836,1410,-587,11,249,-349,373,-298,118,87,-208,197,-98,-8,61,-45
49000,49060,36225,11904,-7399,2529,740,-1821,1419,-607,30,235,-341,372,-306,133,74,-201,197,-102,0,51,-38
49060,49120,36284,11872,-7415,2576,699,-1808,1430,-625,47,220,-330,371,-315,146,61,-193,196,-107,8,41,-32
49120,49180,36346,11839,-7432,2622,658,-1795,1439,-643,64,205,-320,370,-323,160,48,-185,194,-110,17,31,-26
49180,49240,36407,11806,-7448,2670,616,-1780,1447,-659,80,190,-310,367,-330,172,37,-177,191,-115,26,21,-20
49240,49300,36468,11771,-7464,2717,574,-1765,1455,-676,97,175,-298,364,-337,185,24,-169,188,-117,34,11,-14
49300,49360,36533,11736,-7479,2763,532,-1749,1463,-693,114,160,-286,361,-344,198,11,-160,184,-119,41,1,-8
49360,49420,36577,11706,-7482,2795,493,-1725,1463,-710,134,144,-277,357,-346,207,-3,-147,180,-123,49,-6,-4
49420,49480,36626,11675,-7485,2828,453,-1701,1463,-726,154,129,-268,353,-348,217,-18,-135,175,-127,57,-12,-1
49480,49540,36675,11642,-7487,2860,413,-1677,1463,-742,174,114,-258,348,-350,226,-32,-123,171,-130,64,-19,2
49540,49600,36726,11607,-7490,2895,372,-1653,1463,-758,191,100,-248,342,-351,236,-46,-112,167,-134,70,-23,4
49600,49660,36784,11570,-7494,2933,330,-1631,1466,-773,207,86,-237,335,-352,246,-59,-102,165,-138,75,-26,5
49660,49760,36847,11528,-7500,2975,284,-1609,1470,-790,224,74,-227,329,-353,256,-73,-92,163,-141,80,-30,6
49760,49860,36936,11467,-7503,3033,215,-1569,1469,-813,252,51,-208,317,-353,270,-96,-73,156,-146,89,-36,8
49860,49960,37017,11408,-7502,3084,148,-1526,1464,-835,281,26,-190,304,-350,281,-117,-51,145,-148,97,-43,10
49960,50060,37103,11349,-7501,3135,82,-1481,1457,-856,309,2,-172,291,-347,290,-137,-31,134,-149,105,-51,14
50060,50160,37187,11288,-7499,3185,15,-1437,1449,-874,336,-22,-153,278,-342,298,-156,-10,122,-148,113,-59,17
50160,50260,37267,11228,-7495,3234,-50,-1392,1440,-892,363,-47,-133,264,-336,305,-174,11,107,-145,118,-65,21
50260,50420,37368,11160,-7496,3294,-123,-1348,1436,-912,390,-70,-114,248,-330,312,-192,31,94,-142,123,-72,25
50420,50580,37504,11061,-7489,3371,-228,-1276,1418,-936,428,-108,-81,223,-317,319,-216,62,70,-133,128,-83,31
50580,50740,37636,10963,-7479,3444,-329,-1201,1396,-956,465,-145,-48,196,-302,321,-237,92,45,-123,131,-91,37
50740,50900,37767,10865,-7468,3515,-430,-1127,1372,-973,499,-180,-16,168,-284,321,-255,120,21,-111,131,-98,42
50900,51060,37904,10764,-7458,3590,-532,-1053,1350,-988,529,-214,18,138,-265,319,-270,144,-3,-95,128,-104,48
51060,51220,38035,10665,-7446,3659,-631,-979,1323,-999,558,-246,50,107,-243,313,-282,168,-27,-80,123,-107,53
51220,51380,38164,10568,-7433,3727,-730,-904,1295,-1008,586,-278,82,76,-218,304,-291,188,-49,-63,117,-108,55
51380,51540,38295,10470,-7420,3794,-828,-828,1265,-1015,610,-308,113,44,-191,293,-297,206,-70,-47,109,-108,58
51540,51700,38428,10374,-7408,3860,-926,-751,1233,-1020,632,-336,145,11,-164,278,-299,221,-91,-31,101,-106,60
51700,51860,38567,10283,-7411,3944,-1038,-663,1191,-1020,653,-364,180,-27,-131,258,-300,239,-115,-5,76,-86,48
51860,52020,38718,10182,-7413,4033,-1157,-571,1150,-1017,669,-390,216,-69,-94,236,-295,250,-137,22,48,-61,35
52020,52260,38891,10069,-7411,4127,-1284,-472,1104,-1013,685,-415,248,-108,-56,211,-289,259,-155,46,20,-36,21
52260,52500,39080,9927,-7372,4198,-1424,-325,1004,-977,700,-454,294,-157,-4,162,-256,254,-179,86,-21,-6,7
52500,52740,39292,9766,-7322,4267,-1567,-178,904,-940,708,-483,331,-202,49,108,-218,244,-197,121,-55,17,-3
52740,52980,39526,9583,-7266,4343,-1715,-34,813,-907,711,-502,360,-245,106,51,-178,233,-212,147,-77,29,-7
52980,53380,39760,9395,-7200,4409,-1864,120,709,-866,715,-524,388,-282,157,-8,-128,206,-214,168,-104,49,-14
53380,53780,40100,9112,-7079,4476,-2059,347,532,-772,690,-538,422,-333,230,-98,-40,144,-191,183,-138,82,-32
53780,54180,40432,8829,-6953,4533,-2242,564,357,-669,649,-535,440,-369,290,-179,47,74,-152,177,-155,106,-47
54180,54580,40765,8551,-6829,4590,-2426,781,179,-555,592,-513,438,-388,336,-251,129,3,-103,152,-154,119,-58
54580,55220,41194,8225,-6728,4721,-2700,1077,-52,-414,512,-462,407,-387,379,-332,228,-97,-19,85,-99,76,-37
55220,55860,41750,7763,-6470,4709,-2906,1415,-414,-109,298,-328,325,-340,361,-354,302,-215,122,-49,7,7,-5
55860,56860,42433,7173,-6118,4649,-3092,1734,-747,161,109,-196,218,-243,282,-317,321,-285,219,-143,78,-33,9
56860,57860,43209,6461,-5628,4461,-3181,2005,-1084,474,-141,-3,55,-88,134,-194,246,-270,255,-212,154,-97,43
57860,59460,43968,5788,-5159,4251,-3225,2239,-1418,825,-458,269,-187,149,-114,65,-8,-41,70,-75,62,-40,17
59460,60000,45154,4659,-4198,3537,-2780,2040,-1404,924,-609,433,-353,324,-313,298,-271,231,-184,137,-95,58,-26
""".strip()

CERT_P29_325 = """
p29_325,13,40,28,20,50000,3000|472,154,99,74,48,33,23,16,13,11,9,9,8,8,6,5,4,3,3,2
975,987,11232,10146,7251,3642,592,-1053,-1221,-519,233,502,273,-117,-316,-216,27,185,157,20,-87,-96,-41
987,999,11467,10320,7287,3543,434,-1172,-1248,-473,287,510,230,-166,-327,-183,70,202,141,-7,-101,-92,-35
999,1011,11700,10490,7318,3437,273,-1287,-1265,-421,337,510,186,-210,-331,-148,112,215,123,-33,-111,-87,-28
1011,1019,11905,10640,7335,3330,123,-1383,-1265,-360,387,503,137,-250,-325,-106,150,220,99,-58,-117,-77,-21
1019,1027,12059,10754,7352,3254,13,-1456,-1270,-319,421,497,101,-277,-317,-72,176,219,79,-72,-116,-69,-17
1027,1035,12226,10885,7376,3172,-107,-1532,-1270,-274,452,485,64,-302,-308,-40,201,215,56,-91,-112,-50,-1
1035,1043,12399,11021,7397,3084,-229,-1608,-1268,-229,481,469,23,-326,-294,-5,223,205,30,-106,-105,-30,16
1043,1048,12555,11139,7409,2999,-341,-1669,-1254,-179,508,449,-19,-346,-276,30,239,190,1,-118,-94,-10,27
1048,1053,12671,11223,7419,2941,-418,-1713,-1249,-148,525,436,-45,-358,-263,53,249,179,-15,-124,-85,2,34
1053,1058,12788,11309,7429,2881,-497,-1756,-1241,-119,538,421,-69,-368,-251,73,258,170,-31,-130,-77,15,41
1058,1063,12896,11389,7433,2819,-573,-1794,-1228,-87,551,407,-92,-375,-237,92,264,159,-47,-136,-70,27,46
1063,1068,12994,11454,7429,2757,-642,-1823,-1210,-53,566,394,-113,-380,-221,113,269,146,-64,-142,-63,35,49
1068,1073,13088,11517,7423,2694,-711,-1850,-1190,-18,581,380,-134,-383,-203,133,272,131,-81,-147,-56,43,51
1073,1078,13181,11578,7416,2631,-778,-1876,-1169,18,594,365,-155,-385,-184,153,274,116,-96,-149,-48,51,52
1078,1083,13276,11638,7406,2567,-844,-1900,-1147,53,607,350,-175,-386,-165,171,274,99,-111,-150,-40,58,54
1083,1088,13365,11697,7396,2503,-910,-1923,-1123,88,619,333,-195,-386,-144,190,272,83,-125,-149,-30,64,54
1088,1093,13456,11753,7384,2439,-974,-1943,-1099,124,631,317,-215,-384,-123,207,269,65,-137,-148,-21,70,54
1093,1098,13549,11811,7372,2374,-1039,-1964,-1074,159,641,299,-235,-381,-101,225,264,47,-148,-144,-12,75,54
1098,1103,13637,11867,7358,2309,-1102,-1983,-1048,194,652,281,-254,-377,-78,240,257,28,-158,-139,-2,78,53
1103,1108,13726,11922,7343,2243,-1164,-1999,-1020,229,659,263,-271,-371,-56,254,251,11,-168,-135,7,83,52
1108,1113,13817,11977,7329,2176,-1227,-2014,-990,262,665,245,-287,-365,-34,267,243,-5,-177,-130,16,87,51
1113,1118,13905,12031,7314,2110,-1289,-2026,-959,297,671,225,-301,-357,-14,279,235,-24,-186,-125,25,90,48
1118,1123,13995,12087,7298,2043,-1351,-2041,-930,331,676,205,-317,-348,9,290,223,-41,-191,-116,34,91,47
1123,1128,14083,12141,7282,1977,-1410,-2053,-899,365,681,185,-333,-337,34,299,210,-59,-195,-108,42,91,44
1128,1133,14176,12196,7265,1908,-1473,-2065,-867,397,683,164,-345,-326,54,308,199,-75,-200,-100,51,93,42
1133,1138,14264,12250,7247,1840,-1532,-2073,-834,431,685,143,-358,-314,77,315,185,-92,-203,-91,58,92,39
1138,1143,14354,12305,7231,1773,-1593,-2083,-799,465,686,120,-371,-300,100,320,168,-110,-203,-80,64,89,35
1143,1148,14446,12360,7212,1703,-1653,-2090,-764,496,685,100,-380,-286,121,325,155,-125,-205,-71,71,89,32
1148,1153,14534,12416,7194,1633,-1713,-2098,-730,528,684,76,-391,-269,145,327,137,-140,-202,-60,76,86,29
1153,1158,14627,12471,7175,1562,-1773,-2103,-693,560,681,54,-400,-253,165,329,120,-154,-201,-49,82,83,26
1158,1161,14707,12519,7154,1497,-1823,-2100,-654,587,674,31,-407,-237,184,329,102,-168,-198,-38,87,80,23
1161,1164,14761,12553,7143,1455,-1859,-2104,-632,608,672,15,-412,-224,198,326,89,-175,-194,-31,88,76,21
1164,1167,14821,12594,7134,1409,-1898,-2106,-607,626,668,1,-415,-212,211,326,77,-184,-190,-22,91,70,14
1167,1170,14879,12636,7124,1362,-1938,-2107,-582,644,663,-13,-418,-200,223,325,66,-192,-186,-12,93,63,6
1170,1173,14941,12678,7114,1315,-1977,-2109,-557,663,658,-28,-421,-187,236,323,53,-199,-180,-3,94,56,-2
1173,1176,14998,12720,7103,1268,-2015,-2111,-532,681,652,-44,-423,-173,249,320,39,-206,-173,7,94,48,-8
1176,1179,15063,12761,7092,1221,-2054,-2111,-506,700,646,-59,-425,-159,261,317,26,-212,-167,15,94,40,-15
1179,1182,15125,12802,7081,1174,-2092,-2111,-480,717,640,-75,-427,-145,273,312,12,-218,-159,24,92,33,-21
1182,1185,15181,12838,7066,1129,-2126,-2107,-452,735,633,-90,-428,-131,283,306,-2,-223,-151,33,92,26,-26
1185,1188,15231,12865,7049,1085,-2154,-2098,-423,752,625,-106,-430,-118,291,298,-16,-227,-143,43,94,22,-29
1188,1191,15280,12894,7031,1041,-2181,-2088,-394,769,617,-121,-431,-105,299,289,-30,-231,-135,52,96,18,-32
1191,1194,15335,12924,7013,995,-2212,-2080,-365,785,610,-135,-431,-92,306,281,-45,-236,-127,61,97,15,-33
1194,1197,15385,12951,6994,951,-2238,-2070,-336,800,601,-151,-431,-79,313,271,-58,-238,-118,70,99,11,-36
1197,1202,15443,12984,6974,901,-2272,-2062,-305,819,594,-165,-431,-67,319,262,-73,-242,-109,78,99,7,-38
1202,1207,15527,13030,6942,826,-2316,-2043,-256,843,577,-189,-430,-45,328,245,-95,-244,-93,92,99,0,-41
1207,1212,15611,13075,6908,752,-2360,-2023,-207,865,559,-213,-427,-24,336,228,-116,-244,-76,105,97,-8,-44
1212,1217,15700,13120,6874,677,-2403,-2002,-158,886,540,-236,-423,-2,343,210,-136,-244,-59,117,94,-16,-47
1217,1222,15785,13164,6840,602,-2445,-1980,-109,906,520,-258,-417,18,349,192,-156,-241,-41,127,90,-23,-48
1222,1227,15869,13209,6805,526,-2486,-1956,-60,925,499,-280,-409,39,353,173,-175,-238,-24,136,85,-31,-50
1227,1232,15957,13253,6769,451,-2526,-1932,-12,941,478,-301,-402,61,356,152,-192,-233,-7,145,79,-38,-51
1232,1237,16044,13297,6731,375,-2565,-1907,35,956,457,-320,-394,82,358,132,-208,-226,10,152,73,-46,-52
1237,1242,16127,13340,6693,299,-2603,-1880,82,970,435,-339,-384,102,358,111,-222,-219,27,157,66,-52,-53
1242,1247,16217,13382,6654,225,-2638,-1852,128,983,412,-357,-374,122,357,91,-236,-211,43,162,60,-58,-54
1247,1252,16305,13426,6616,147,-2676,-1825,175,995,389,-373,-361,141,356,70,-250,-202,60,165,51,-64,-52
1252,1257,16392,13468,6577,73,-2711,-1796,221,1005,365,-390,-350,160,352,47,-261,-191,75,167,43,-69,-51
1257,1262,16477,13511,6538,-2,-2745,-1769,267,1016,341,-408,-336,181,346,23,-271,-177,89,166,34,-72,-50
1262,1267,16569,13555,6499,-78,-2781,-1740,313,1025,317,-422,-320,200,341,1,-281,-165,104,164,25,-75,-47
1267,1272,16655,13596,6458,-152,-2811,-1707,357,1032,293,-435,-306,217,334,-20,-288,-152,117,164,17,-79,-46
1272,1277,16744,13638,6418,-228,-2843,-1674,402,1037,268,-447,-291,233,326,-42,-295,-139,131,163,8,-81,-44
1277,1282,16831,13681,6377,-302,-2875,-1644,446,1044,242,-461,-273,252,315,-66,-299,-122,141,157,0,-81,-41
1282,1287,16920,13724,6336,-378,-2906,-1610,491,1048,217,-471,-255,268,305,-87,-303,-107,153,152,-9,-82,-38
1287,1292,17007,13767,6294,-454,-2935,-1576,533,1050,192,-479,-238,282,295,-108,-306,-92,163,148,-17,-82,-35
1292,1297,17097,13810,6253,-529,-2965,-1542,578,1052,165,-489,-218,297,281,-130,-306,-75,172,140,-24,-80,-32
1297,1302,17184,13852,6210,-603,-2991,-1506,620,1053,139,-497,-199,310,266,-151,-305,-58,179,133,-31,-79,-29
1302,1307,17270,13894,6166,-679,-3016,-1468,661,1052,114,-503,-180,321,252,-170,-304,-42,187,127,-38,-78,-27
1307,1312,17362,13949,6125,-760,-3048,-1429,707,1050,86,-507,-156,334,235,-192,-300,-22,193,113,-47,-70,-15
1312,1317,17452,13996,6084,-835,-3071,-1386,751,1044,55,-512,-133,346,217,-211,-293,-1,197,98,-55,-62,-3
1317,1322,17521,14031,6041,-901,-3082,-1338,792,1033,21,-518,-111,355,199,-227,-280,22,199,81,-65,-56,6
1322,1327,17596,14066,5997,-967,-3091,-1289,832,1020,-13,-522,-89,363,180,-241,-267,44,199,64,-73,-49,13
1327,1332,17671,14101,5949,-1033,-3099,-1239,871,1007,-46,-527,-67,370,159,-253,-252,64,198,49,-81,-44,21
1332,1337,17753,14137,5901,-1102,-3108,-1189,909,993,-77,-528,-46,374,139,-266,-237,85,198,33,-89,-38,28
1337,1342,17834,14171,5852,-1172,-3116,-1139,946,978,-108,-528,-25,376,118,-277,-221,105,196,17,-95,-33,32
1342,1347,17922,14208,5800,-1245,-3128,-1090,984,965,-136,-526,-3,378,95,-289,-205,124,193,3,-100,-28,34
1347,1352,18012,14244,5748,-1318,-3138,-1041,1021,952,-165,-524,19,378,71,-300,-187,142,190,-10,-103,-23,36
1352,1357,18099,14280,5695,-1391,-3147,-991,1057,937,-192,-520,40,376,47,-309,-169,160,186,-23,-106,-19,38
1357,1362,18181,14311,5642,-1458,-3149,-939,1089,917,-221,-516,61,374,25,-314,-150,175,178,-39,-109,-12,41
1362,1367,18259,14341,5589,-1524,-3150,-886,1120,896,-250,-510,82,371,4,-318,-129,190,168,-54,-110,-5,44
1367,1372,18338,14371,5536,-1591,-3150,-833,1150,873,-279,-502,103,367,-17,-322,-108,203,158,-68,-110,3,45
1372,1377,18418,14400,5482,-1658,-3149,-779,1179,850,-306,-494,123,361,-39,-324,-88,215,146,-82,-109,11,47
1377,1382,18501,14429,5427,-1723,-3147,-726,1207,827,-333,-485,144,355,-61,-324,-66,225,133,-95,-107,17,49
1382,1387,18584,14459,5372,-1790,-3147,-674,1235,803,-360,-475,166,347,-86,-323,-42,233,119,-106,-102,24,49
1387,1392,18667,14488,5316,-1855,-3143,-620,1261,778,-386,-464,186,338,-108,-320,-20,241,105,-117,-98,31,49
1392,1397,18747,14517,5260,-1921,-3138,-565,1286,751,-410,-451,203,328,-127,-317,2,248,90,-128,-93,37,49
1397,1402,18831,14546,5203,-1987,-3132,-511,1309,725,-432,-438,222,317,-148,-313,22,253,76,-137,-88,44,50
1402,1407,18915,14575,5146,-2052,-3127,-458,1334,699,-457,-423,242,304,-171,-305,46,254,60,-143,-81,49,48
1407,1412,18996,14604,5088,-2117,-3120,-402,1355,670,-478,-408,258,291,-190,-298,67,257,44,-150,-74,53,47
1412,1417,19080,14633,5030,-2183,-3111,-347,1375,641,-499,-392,274,277,-208,-290,88,258,29,-156,-67,58,45
1417,1422,19166,14662,4972,-2248,-3103,-293,1396,612,-521,-375,291,261,-229,-278,110,256,13,-159,-59,61,43
1422,1427,19249,14691,4912,-2313,-3093,-237,1414,582,-539,-357,306,245,-246,-267,130,255,-2,-163,-51,64,41
1427,1432,19334,14720,4852,-2378,-3082,-182,1431,551,-557,-339,319,229,-262,-256,149,252,-17,-165,-43,67,39
1432,1437,19417,14750,4793,-2443,-3072,-126,1449,520,-576,-319,333,209,-279,-241,169,245,-33,-164,-34,67,36
1437,1442,19505,14780,4732,-2507,-3058,-70,1463,489,-591,-300,344,192,-294,-227,187,241,-47,-165,-26,69,33
1442,1447,19592,14809,4671,-2571,-3045,-14,1478,457,-607,-279,356,172,-308,-211,204,233,-62,-164,-18,69,31
1447,1452,19681,14846,4609,-2640,-3032,44,1493,423,-621,-257,367,150,-323,-194,221,223,-76,-159,-8,67,22
1452,1457,19760,14878,4550,-2701,-3010,103,1499,384,-634,-233,377,131,-333,-177,237,211,-93,-153,7,65,10
1457,1462,19831,14904,4492,-2754,-2984,161,1502,342,-647,-207,388,111,-342,-157,249,194,-109,-144,21,62,1
1462,1467,19904,14930,4431,-2806,-2956,217,1504,300,-660,-181,398,90,-349,-136,260,175,-123,-135,33,60,-8
1467,1472,19982,14954,4371,-2858,-2928,273,1505,259,-671,-156,406,69,-355,-114,269,157,-137,-124,45,57,-15
1472,1477,20060,14978,4307,-2911,-2898,331,1504,218,-680,-131,412,49,-358,-94,278,139,-150,-114,56,54,-22
1477,1482,20141,15002,4242,-2965,-2867,388,1501,178,-687,-107,416,30,-361,-72,285,121,-163,-104,67,51,-28
1482,1487,20225,15027,4175,-3021,-2838,444,1501,141,-694,-83,418,9,-363,-50,292,103,-174,-94,76,48,-31
1487,1492,20314,15051,4107,-3078,-2809,501,1501,104,-700,-60,418,-14,-363,-26,298,85,-183,-85,82,45,-33
1492,1497,20403,15074,4038,-3135,-2779,556,1500,67,-705,-36,418,-36,-362,-3,302,66,-191,-75,89,41,-34
1497,1502,20490,15097,3969,-3190,-2749,612,1497,29,-708,-13,417,-58,-360,21,304,47,-198,-64,94,37,-36
1502,1507,20575,15118,3902,-3243,-2716,667,1491,-9,-710,11,415,-78,-356,43,305,26,-203,-51,99,32,-37
1507,1512,20654,15136,3835,-3290,-2679,719,1482,-48,-711,35,413,-98,-350,64,302,6,-206,-38,104,26,-40
1512,1517,20734,15154,3769,-3337,-2641,770,1471,-86,-710,60,409,-116,-344,85,299,-14,-207,-24,109,20,-42
1517,1522,20813,15172,3701,-3383,-2603,820,1459,-123,-707,83,405,-135,-336,105,294,-33,-208,-11,113,14,-45
1522,1527,20892,15189,3634,-3429,-2565,870,1446,-160,-704,106,399,-154,-327,124,287,-53,-207,4,115,7,-46
1527,1532,20969,15206,3566,-3474,-2525,920,1431,-197,-699,128,393,-171,-318,143,280,-72,-205,18,116,1,-47
1532,1537,21056,15223,3497,-3521,-2488,970,1419,-233,-695,152,385,-190,-306,163,270,-90,-200,31,115,-6,-48
1537,1542,21135,15240,3430,-3566,-2448,1019,1404,-270,-689,176,376,-208,-293,182,259,-108,-194,44,113,-13,-47
1542,1547,21215,15256,3361,-3610,-2406,1066,1386,-304,-681,197,366,-224,-280,199,248,-125,-189,57,112,-19,-48
1547,1552,21296,15273,3291,-3654,-2365,1114,1368,-338,-672,217,355,-239,-267,215,237,-141,-182,69,110,-25,-48
1552,1557,21381,15290,3221,-3699,-2325,1162,1353,-373,-664,240,342,-257,-250,233,221,-156,-171,80,104,-31,-46
1557,1562,21463,15307,3151,-3742,-2281,1208,1333,-406,-653,259,330,-271,-234,247,208,-171,-163,91,101,-36,-45
1562,1567,21544,15323,3080,-3785,-2238,1254,1313,-440,-641,279,316,-285,-217,261,192,-184,-152,101,95,-41,-44
1567,1572,21628,15340,3009,-3828,-2194,1300,1293,-472,-629,298,301,-298,-198,275,175,-197,-141,110,89,-45,-42
1572,1577,21710,15357,2938,-3870,-2149,1345,1270,-504,-616,316,286,-310,-180,287,158,-208,-129,119,83,-49,-40
1577,1582,21794,15374,2866,-3912,-2104,1389,1249,-536,-602,335,268,-322,-159,297,139,-218,-116,125,76,-52,-38
1582,1587,21879,15391,2793,-3954,-2057,1433,1224,-567,-586,351,251,-332,-139,307,121,-228,-104,132,68,-55,-36
1587,1592,21963,15408,2719,-3996,-2011,1478,1200,-598,-570,368,232,-342,-116,316,101,-235,-90,137,60,-57,-33
1592,1597,22056,15437,2642,-4045,-1962,1526,1174,-630,-551,384,210,-352,-92,325,78,-242,-72,139,46,-57,-20
1597,1602,22149,15467,2562,-4095,-1911,1574,1146,-659,-531,396,187,-360,-69,332,57,-248,-54,141,32,-56,-6
1602,1607,22223,15482,2492,-4126,-1855,1609,1108,-688,-506,412,167,-366,-48,334,35,-250,-33,144,17,-58,3
1607,1612,22301,15498,2420,-4155,-1800,1644,1071,-717,-481,429,145,-371,-25,333,10,-249,-13,145,3,-59,12
1612,1617,22377,15512,2347,-4183,-1743,1679,1032,-745,-455,443,124,-374,-2,331,-14,-247,8,144,-10,-60,19
1617,1622,22461,15525,2273,-4213,-1685,1713,994,-772,-430,456,102,-376,21,328,-38,-244,28,143,-23,-59,24
1622,1627,22552,15538,2193,-4247,-1628,1750,958,-797,-406,465,81,-375,45,325,-61,-243,46,143,-33,-59,27
1627,1632,22640,15551,2112,-4279,-1569,1785,922,-821,-382,474,59,-373,69,320,-85,-240,63,142,-42,-58,29
1632,1637,22730,15563,2031,-4311,-1510,1819,885,-844,-358,481,37,-370,92,314,-107,-235,80,139,-51,-57,32
1637,1642,22817,15573,1953,-4338,-1451,1851,846,-866,-331,489,14,-367,116,305,-129,-227,97,134,-60,-55,34
1642,1647,22899,15582,1877,-4362,-1391,1879,804,-887,-303,497,-9,-362,138,294,-150,-216,113,127,-70,-51,36
1647,1652,22985,15590,1801,-4387,-1331,1907,762,-906,-274,502,-31,-356,159,283,-170,-205,129,118,-78,-46,38
1652,1657,23069,15597,1724,-4408,-1270,1932,719,-923,-246,507,-53,-349,178,270,-189,-193,143,110,-87,-43,41
1657,1662,23152,15604,1647,-4429,-1208,1955,676,-939,-217,510,-74,-341,197,257,-205,-180,156,101,-95,-39,44
1662,1667,23234,15611,1569,-4449,-1146,1977,633,-953,-189,512,-95,-332,215,243,-221,-167,168,92,-102,-33,46
1667,1672,23320,15618,1493,-4470,-1085,2000,589,-968,-158,513,-117,-322,233,227,-236,-150,179,80,-107,-27,46
1672,1677,23402,15624,1415,-4489,-1023,2021,546,-981,-128,513,-139,-310,251,209,-250,-134,187,69,-111,-22,47
1677,1682,23486,15630,1337,-4508,-960,2041,501,-991,-100,511,-158,-298,266,193,-262,-119,196,57,-115,-16,48
1682,1687,23569,15635,1260,-4524,-898,2058,457,-1001,-70,509,-179,-285,281,174,-273,-101,203,45,-118,-10,48
1687,1692,23657,15641,1182,-4542,-835,2077,412,-1011,-40,505,-199,-271,296,155,-283,-83,208,33,-119,-4,48
1692,1697,23739,15646,1104,-4557,-771,2092,367,-1017,-12,500,-217,-257,308,137,-291,-66,212,20,-121,2,48
1697,1702,23825,15651,1026,-4573,-709,2108,322,-1024,18,494,-237,-240,321,116,-298,-47,214,8,-119,8,47
1702,1707,23907,15656,948,-4587,-645,2121,276,-1029,47,488,-254,-224,331,95,-303,-29,216,-5,-119,13,45
1707,1712,23990,15660,870,-4600,-581,2134,231,-1033,76,480,-271,-207,340,75,-307,-11,217,-17,-117,18,44
1712,1717,24075,15665,791,-4613,-517,2146,186,-1036,105,471,-288,-188,349,53,-310,8,215,-28,-114,23,43
1717,1722,24160,15669,711,-4626,-452,2156,140,-1037,132,461,-303,-170,356,33,-312,25,213,-40,-111,28,41
1722,1727,24245,15675,632,-4638,-387,2167,94,-1038,161,449,-318,-150,362,10,-311,44,208,-51,-105,32,39
1727,1732,24328,15678,552,-4647,-322,2174,49,-1036,188,438,-331,-131,366,-11,-310,61,205,-62,-101,36,37
1732,1737,24415,15691,467,-4663,-254,2184,1,-1034,216,423,-345,-109,370,-34,-307,80,197,-72,-91,40,27
1737,1742,24497,15700,391,-4669,-188,2185,-49,-1027,248,408,-359,-88,371,-58,-300,99,184,-85,-78,45,16
1742,1747,24568,15705,318,-4670,-123,2182,-100,-1017,279,391,-373,-67,370,-79,-289,118,170,-96,-66,49,7
1747,1752,24644,15710,244,-4668,-57,2174,-149,-1004,309,375,-384,-48,368,-99,-278,135,157,-109,-54,55,-3
1752,1757,24721,15713,167,-4665,8,2167,-199,-992,338,357,-393,-28,363,-119,-266,152,142,-118,-42,60,-11
1757,1762,24802,15715,90,-4663,75,2161,-248,-979,366,339,-402,-6,357,-139,-252,168,126,-127,-30,62,-17
1762,1767,24888,15715,10,-4662,142,2155,-296,-967,392,321,-409,15,350,-159,-238,183,111,-134,-20,64,-21
1767,1772,24978,15715,-74,-4662,210,2151,-342,-956,415,303,-413,37,341,-179,-224,198,98,-141,-11,65,-23
1772,1777,25067,15714,-158,-4660,278,2144,-388,-943,438,285,-416,58,332,-199,-208,211,84,-147,-3,65,-26
1777,1782,25158,15713,-242,-4657,346,2137,-433,-930,460,266,-418,78,321,-218,-192,222,70,-152,6,66,-28
1782,1787,25239,15709,-318,-4649,410,2124,-478,-912,484,245,-421,98,309,-233,-172,231,52,-155,17,65,-31
1787,1792,25318,15705,-395,-4640,474,2110,-523,-894,506,224,-423,119,295,-248,-152,238,34,-155,28,63,-34
1792,1797,25404,15701,-471,-4631,537,2096,-567,-875,529,202,-424,139,280,-262,-130,243,15,-154,38,61,-36
1797,1802,25487,15696,-549,-4621,602,2080,-611,-854,548,180,-423,157,266,-274,-110,248,-3,-153,49,57,-39
1802,1807,25569,15691,-625,-4609,664,2061,-652,-832,566,159,-421,175,250,-285,-90,252,-20,-151,59,55,-42
1807,1812,25652,15685,-702,-4597,727,2042,-693,-810,584,136,-418,193,233,-294,-69,253,-37,-148,69,51,-44
1812,1817,25738,15680,-781,-4586,791,2026,-736,-787,602,113,-414,212,214,-304,-46,252,-55,-141,76,46,-45
1817,1822,25819,15673,-858,-4571,852,2004,-775,-763,617,91,-409,227,196,-311,-25,251,-71,-137,85,42,-47
1822,1827,25901,15667,-935,-4559,915,1984,-816,-738,632,67,-402,245,176,-317,-2,247,-87,-129,91,36,-47
1827,1832,25985,15660,-1013,-4544,977,1961,-854,-712,645,44,-394,259,157,-322,19,244,-103,-121,98,31,-48
1832,1837,26070,15654,-1091,-4530,1040,1940,-893,-686,659,20,-385,275,134,-325,42,237,-117,-111,102,24,-48
1837,1842,26155,15647,-1171,-4513,1102,1915,-930,-659,669,-3,-375,288,115,-328,63,232,-130,-103,108,19,-49
1842,1847,26240,15640,-1249,-4497,1164,1891,-967,-632,680,-27,-364,303,91,-328,85,222,-143,-92,111,13,-48
1847,1852,26324,15632,-1327,-4479,1226,1865,-1003,-603,689,-51,-352,315,69,-328,106,213,-154,-82,114,8,-47
1852,1857,26410,15625,-1406,-4461,1287,1837,-1038,-574,697,-73,-339,325,47,-326,126,203,-166,-71,116,2,-46
1857,1862,26494,15618,-1486,-4442,1349,1810,-1074,-543,704,-97,-325,336,22,-322,146,190,-175,-59,116,-4,-45
1862,1867,26580,15611,-1565,-4422,1410,1781,-1108,-513,711,-121,-310,346,-2,-317,166,177,-183,-47,115,-8,-43
1867,1870,26658,15602,-1636,-4399,1464,1747,-1136,-480,712,-143,-294,353,-23,-311,183,164,-191,-35,115,-14,-42
1870,1873,26711,15598,-1684,-4387,1501,1730,-1156,-460,715,-158,-283,358,-39,-306,194,155,-194,-28,113,-16,-40
1873,1876,26764,15597,-1737,-4376,1541,1711,-1177,-440,716,-172,-271,362,-55,-301,206,145,-197,-19,109,-21,-35
1876,1879,26821,15599,-1792,-4365,1582,1691,-1197,-420,716,-186,-259,366,-70,-297,217,135,-200,-9,104,-27,-27
1879,1882,26869,15598,-1840,-4349,1618,1666,-1215,-396,715,-200,-248,370,-83,-290,227,123,-202,2,100,-33,-19
1882,1885,26913,15595,-1882,-4332,1650,1641,-1230,-370,714,-217,-237,372,-97,-282,235,110,-203,13,95,-38,-14
1885,1890,26965,15591,-1931,-4314,1687,1614,-1250,-345,715,-232,-226,375,-110,-274,244,96,-203,24,91,-42,-9
1890,1895,27041,15584,-2003,-4282,1740,1570,-1275,-302,712,-258,-206,378,-132,-258,257,72,-202,41,82,-49,0
1895,1900,27117,15575,-2077,-4247,1791,1522,-1297,-260,707,-280,-187,379,-150,-243,267,51,-201,58,74,-57,8
1900,1905,27198,15565,-2152,-4212,1844,1475,-1319,-219,702,-302,-167,378,-170,-225,276,29,-199,74,66,-63,15
1905,1910,27287,15553,-2230,-4177,1899,1431,-1342,-180,696,-323,-146,376,-191,-207,285,7,-196,88,59,-67,19
1910,1915,27380,15539,-2311,-4142,1954,1386,-1364,-143,690,-341,-125,372,-211,-188,294,-13,-193,100,52,-70,21
1915,1920,27469,15524,-2390,-4106,2007,1341,-1384,-105,682,-358,-103,367,-230,-168,301,-34,-189,111,45,-72,24
1920,1925,27559,15509,-2469,-4069,2060,1295,-1404,-67,673,-376,-82,360,-248,-147,306,-54,-183,122,37,-73,26
1925,1930,27648,15493,-2546,-4032,2112,1248,-1422,-28,664,-392,-60,353,-266,-126,309,-75,-175,131,29,-72,28
1930,1935,27738,15477,-2624,-3993,2162,1201,-1440,10,654,-408,-37,344,-282,-103,310,-95,-165,139,20,-72,30
1935,1940,27818,15460,-2695,-3951,2207,1151,-1452,49,641,-423,-16,335,-295,-82,309,-114,-155,148,10,-73,33
1940,1945,27901,15443,-2767,-3908,2251,1101,-1462,87,627,-437,4,325,-307,-60,306,-132,-143,155,0,-73,36
1945,1950,27981,15425,-2837,-3866,2293,1050,-1472,125,612,-451,26,315,-318,-38,301,-149,-130,160,-10,-72,39
1950,1955,28067,15407,-2907,-3825,2337,1000,-1482,164,597,-464,48,302,-329,-15,294,-165,-115,163,-20,-68,40
1955,1960,28147,15388,-2978,-3780,2378,949,-1489,200,580,-474,68,290,-337,6,287,-179,-101,167,-30,-66,43
1960,1965,28230,15370,-3049,-3737,2420,899,-1496,238,563,-485,90,276,-345,29,278,-193,-85,167,-39,-62,44
1965,1970,28313,15350,-3118,-3692,2460,847,-1500,273,545,-494,110,262,-351,50,269,-206,-71,169,-48,-59,46
1970,1975,28396,15331,-3187,-3648,2499,796,-1506,310,526,-503,131,246,-357,72,256,-217,-55,167,-56,-54,46
1975,1980,28477,15312,-3257,-3603,2537,744,-1508,345,507,-509,151,230,-361,93,244,-227,-39,165,-64,-49,47
1980,1985,28561,15293,-3326,-3557,2576,691,-1510,380,487,-514,170,213,-364,113,231,-237,-23,162,-71,-44,47
1985,1990,28643,15273,-3396,-3511,2613,639,-1511,415,466,-520,190,195,-365,134,216,-244,-7,157,-78,-39,47
1990,1995,28727,15254,-3465,-3465,2650,586,-1512,449,444,-523,209,176,-365,155,200,-250,9,152,-83,-34,46
1995,2000,28810,15234,-3534,-3417,2686,533,-1510,483,422,-526,228,157,-364,174,183,-255,24,145,-88,-28,46
2000,2005,28893,15214,-3604,-3370,2722,480,-1508,516,399,-527,246,137,-361,193,165,-258,39,138,-92,-23,45
2005,2010,28976,15195,-3674,-3321,2757,426,-1505,548,376,-527,263,116,-357,211,147,-260,54,130,-95,-17,43
2010,2015,29060,15175,-3744,-3272,2791,372,-1500,580,351,-526,279,95,-352,228,128,-261,69,121,-98,-12,42
2015,2020,29142,15157,-3817,-3221,2826,316,-1494,610,326,-522,295,73,-346,245,109,-261,83,111,-99,-5,37
2020,2025,29231,15145,-3896,-3170,2864,257,-1486,643,298,-517,312,49,-337,262,86,-257,99,94,-97,8,26
2025,2030,29305,15130,-3958,-3117,2889,198,-1469,675,264,-512,328,27,-327,275,62,-248,115,75,-96,18,17
2030,2035,29380,15113,-4022,-3061,2911,138,-1448,704,232,-505,342,7,-317,286,38,-241,130,57,-95,30,7
2035,2040,29457,15094,-4085,-3005,2931,79,-1429,734,200,-498,356,-15,-303,295,14,-229,143,39,-92,40,-1
2040,2045,29538,15073,-4150,-2947,2953,19,-1409,762,167,-490,369,-37,-288,303,-11,-217,155,22,-89,48,-7
2045,2050,29620,15050,-4216,-2888,2974,-40,-1389,788,136,-480,379,-59,-272,311,-35,-204,167,5,-85,55,-12
2050,2055,29713,15024,-4286,-2827,2998,-98,-1371,813,109,-469,387,-81,-254,318,-58,-194,177,-8,-84,59,-15
2055,2060,29800,14997,-4356,-2765,3020,-157,-1352,837,81,-457,393,-102,-236,324,-81,-182,186,-21,-81,63,-17
2060,2065,29896,14970,-4426,-2702,3042,-215,-1332,860,53,-445,398,-123,-216,329,-104,-170,195,-34,-77,67,-20
2065,2070,29982,14942,-4492,-2640,3060,-274,-1309,881,24,-431,403,-143,-197,331,-125,-155,201,-49,-72,70,-22
2070,2075,30065,14915,-4552,-2578,3072,-330,-1282,901,-6,-417,407,-161,-178,331,-146,-138,205,-64,-66,74,-26
2075,2080,30148,14886,-4613,-2515,3083,-386,-1254,919,-36,-402,411,-179,-158,329,-165,-120,208,-78,-58,77,-30
2080,2088,30245,14855,-4684,-2447,3103,-447,-1231,942,-66,-388,414,-199,-135,326,-185,-101,209,-90,-51,78,-32
2088,2096,30377,14808,-4779,-2346,3118,-535,-1184,966,-113,-361,416,-225,-102,318,-212,-72,207,-110,-38,80,-37
2096,2104,30512,14761,-4873,-2244,3131,-620,-1137,988,-158,-332,415,-252,-66,307,-236,-41,201,-126,-23,79,-40
2104,2112,30642,14712,-4966,-2141,3140,-704,-1086,1006,-202,-302,411,-275,-32,293,-256,-10,193,-140,-9,77,-44
2112,2120,30778,14663,-5058,-2039,3149,-787,-1035,1021,-245,-270,405,-296,3,276,-274,20,182,-151,5,73,-46
2120,2128,30912,14614,-5149,-1936,3155,-869,-982,1034,-287,-237,396,-315,40,255,-289,50,168,-159,19,67,-47
2128,2133,31030,14567,-5226,-1840,3150,-939,-926,1037,-325,-202,383,-331,73,233,-298,77,152,-165,33,61,-49
2133,2138,31113,14536,-5282,-1775,3151,-989,-891,1042,-350,-180,375,-340,95,217,-303,95,141,-167,40,57,-48
2138,2143,31194,14506,-5338,-1710,3152,-1038,-856,1045,-374,-158,365,-348,116,201,-307,112,128,-167,47,52,-47
2143,2148,31277,14475,-5394,-1645,3152,-1087,-820,1048,-397,-135,354,-355,138,183,-308,128,116,-166,53,47,-46
2148,2153,31360,14444,-5449,-1579,3150,-1135,-783,1049,-419,-113,342,-361,158,165,-310,143,103,-165,59,42,-46
2153,2158,31442,14413,-5503,-1513,3146,-1182,-745,1049,-440,-91,329,-365,178,147,-309,158,90,-164,64,38,-44
2158,2163,31523,14384,-5561,-1445,3143,-1231,-706,1047,-461,-67,314,-369,199,127,-307,172,75,-159,69,30,-40
2163,2168,31588,14361,-5608,-1380,3130,-1275,-659,1037,-486,-38,300,-372,217,105,-299,185,52,-148,76,16,-31
2168,2173,31663,14337,-5655,-1315,3115,-1318,-610,1027,-509,-9,285,-375,234,83,-289,198,30,-137,81,3,-23
2173,2178,31733,14310,-5703,-1247,3097,-1360,-560,1014,-530,17,269,-375,249,62,-279,209,9,-126,87,-11,-14
2178,2183,31809,14282,-5749,-1179,3079,-1400,-511,1002,-551,46,252,-373,264,39,-265,218,-13,-113,91,-22,-6
2183,2188,31886,14251,-5796,-1110,3060,-1441,-462,988,-570,73,234,-370,277,15,-251,226,-33,-99,93,-33,1
2188,2193,31963,14218,-5842,-1039,3039,-1480,-413,973,-588,98,215,-366,289,-8,-236,232,-54,-86,96,-42,7
2193,2198,32051,14181,-5892,-966,3020,-1522,-366,960,-603,122,196,-359,302,-32,-221,239,-71,-75,97,-49,10
2198,2203,32141,14143,-5943,-891,3001,-1562,-320,947,-618,145,176,-351,313,-56,-206,245,-88,-66,99,-53,12
2203,2208,32228,14103,-5994,-815,2981,-1602,-274,933,-631,166,156,-341,323,-79,-190,250,-104,-56,100,-58,14
2208,2213,32319,14063,-6044,-739,2960,-1641,-228,918,-642,187,136,-331,332,-102,-174,253,-119,-45,100,-63,17
2213,2218,32405,14024,-6089,-666,2936,-1677,-181,900,-654,210,115,-320,339,-125,-154,253,-134,-32,98,-67,20
2218,2223,32487,13985,-6130,-595,2909,-1710,-133,879,-665,233,94,-308,344,-146,-133,250,-149,-16,93,-72,23
2223,2228,32565,13946,-6170,-524,2879,-1740,-85,857,-673,254,74,-296,347,-165,-113,246,-162,-1,90,-76,27
2228,2233,32645,13905,-6211,-452,2849,-1770,-37,835,-681,275,52,-283,350,-183,-93,240,-173,13,85,-81,31
2233,2238,32725,13865,-6250,-380,2820,-1800,10,812,-688,296,30,-269,352,-202,-70,232,-183,27,79,-83,34
2238,2243,32807,13824,-6289,-309,2788,-1827,57,787,-693,315,10,-254,352,-218,-50,225,-192,42,72,-85,37
2243,2248,32891,13783,-6329,-237,2758,-1854,102,763,-698,335,-12,-238,351,-235,-28,215,-199,55,65,-86,40
2248,2253,32974,13741,-6368,-165,2726,-1881,149,738,-701,353,-33,-222,348,-250,-6,205,-205,67,57,-86,43
2253,2258,33057,13700,-6406,-94,2694,-1907,194,712,-703,370,-55,-204,345,-265,15,193,-209,79,49,-85,45
2258,2263,33141,13658,-6445,-22,2661,-1932,240,686,-704,387,-76,-186,340,-278,36,181,-213,91,41,-84,46
2263,2268,33220,13615,-6483,50,2627,-1955,284,659,-703,402,-96,-168,334,-289,57,168,-215,101,33,-83,48
2268,2273,33305,13573,-6521,122,2592,-1978,329,632,-702,416,-117,-149,327,-300,77,155,-216,111,24,-81,50
2273,2278,33389,13531,-6560,194,2559,-2001,373,604,-700,430,-138,-129,319,-310,97,139,-215,119,16,-77,50
2278,2283,33473,13488,-6597,267,2523,-2022,417,576,-696,442,-157,-109,310,-319,116,125,-213,127,7,-75,51
2283,2288,33557,13445,-6636,339,2487,-2043,461,547,-691,453,-177,-88,299,-326,135,109,-210,134,-1,-71,51
2288,2291,33634,13406,-6668,405,2450,-2058,502,516,-683,464,-198,-66,287,-331,153,92,-205,139,-9,-66,51
2291,2294,33682,13380,-6690,449,2427,-2069,527,498,-679,469,-209,-54,280,-334,164,83,-202,142,-14,-64,51
2294,2297,33734,13354,-6713,493,2405,-2081,553,479,-675,475,-220,-41,272,-337,174,73,-199,145,-18,-61,50
2297,2300,33786,13329,-6737,537,2382,-2092,580,461,-670,480,-232,-27,263,-339,185,62,-194,147,-22,-58,50
2300,2303,33838,13304,-6762,583,2358,-2104,606,442,-664,484,-243,-13,255,-341,195,51,-189,149,-27,-53,47
2303,2306,33892,13283,-6792,632,2334,-2117,635,421,-657,488,-255,2,245,-342,206,38,-182,149,-33,-43,40
2306,2309,33949,13259,-6823,682,2310,-2130,663,400,-650,491,-267,18,234,-344,217,26,-174,148,-39,-34,33
2309,2312,34008,13235,-6855,733,2285,-2143,691,379,-642,493,-278,34,224,-345,228,14,-166,146,-45,-24,27
2312,2315,34054,13214,-6874,776,2256,-2146,717,354,-631,497,-289,46,214,-343,236,0,-156,146,-52,-15,21
2315,2318,34097,13191,-6892,817,2226,-2148,743,328,-621,501,-300,59,204,-340,243,-14,-145,145,-58,-8,17
2318,2321,34142,13168,-6909,858,2195,-2150,768,302,-610,505,-311,72,192,-336,250,-28,-134,143,-64,0,12
2321,2324,34188,13144,-6927,900,2164,-2151,794,276,-599,508,-321,85,181,-331,256,-41,-123,141,-70,8,8
2324,2327,34236,13119,-6944,943,2132,-2151,818,251,-588,510,-330,97,170,-327,262,-54,-112,140,-76,16,4
2327,2330,34284,13093,-6961,986,2100,-2151,842,226,-576,511,-339,109,158,-321,268,-67,-101,138,-82,22,0
2330,2333,34333,13066,-6977,1029,2068,-2151,866,201,-564,513,-348,121,145,-315,272,-80,-90,135,-87,29,-3
2333,2336,34383,13039,-6994,1072,2035,-2151,890,176,-553,514,-356,133,133,-308,277,-92,-79,132,-91,34,-6
2336,2339,34438,13008,-7013,1118,2003,-2154,914,154,-542,513,-362,146,119,-302,283,-105,-70,131,-94,38,-7
2339,2342,34493,12977,-7031,1164,1971,-2155,937,131,-532,513,-369,158,106,-295,287,-116,-61,129,-98,41,-8
2342,2345,34551,12946,-7050,1211,1939,-2157,960,110,-521,511,-374,170,92,-289,292,-128,-52,128,-101,44,-9
2345,2350,34614,12911,-7072,1262,1905,-2161,987,87,-512,511,-380,181,78,-281,296,-139,-43,126,-104,48,-11
2350,2355,34707,12858,-7100,1338,1850,-2163,1025,50,-493,509,-389,201,53,-266,301,-157,-26,120,-107,52,-13
2355,2360,34794,12807,-7125,1410,1794,-2159,1060,11,-472,505,-397,219,30,-250,303,-174,-9,113,-110,58,-15
2360,2365,34877,12757,-7146,1478,1737,-2150,1092,-29,-449,501,-405,235,9,-233,301,-189,10,104,-113,65,-19
2365,2370,34960,12706,-7166,1546,1679,-2140,1123,-68,-425,495,-411,250,-11,-217,300,-203,29,94,-115,72,-23
2370,2375,35043,12655,-7186,1614,1622,-2131,1154,-107,-401,489,-417,266,-34,-197,295,-215,47,82,-114,76,-26
2375,2380,35124,12603,-7204,1680,1563,-2119,1182,-144,-376,481,-421,279,-54,-179,290,-226,64,71,-114,82,-30
2380,2385,35210,12551,-7223,1748,1506,-2109,1210,-181,-352,472,-425,294,-77,-159,283,-234,80,58,-111,86,-34
2385,2390,35294,12498,-7241,1815,1448,-2097,1238,-218,-326,463,-427,307,-98,-139,275,-242,97,45,-107,89,-37
2390,2395,35376,12446,-7259,1880,1390,-2083,1263,-254,-301,452,-429,318,-118,-118,266,-248,111,33,-104,92,-40
2395,2400,35463,12393,-7276,1946,1332,-2068,1288,-290,-276,441,-429,329,-138,-97,256,-254,126,21,-99,94,-43
2400,2405,35542,12340,-7293,2011,1273,-2053,1311,-324,-250,429,-427,339,-157,-77,245,-258,139,8,-94,95,-45
2405,2410,35626,12287,-7310,2076,1215,-2038,1335,-359,-224,415,-425,348,-177,-55,233,-260,151,-4,-87,95,-47
2410,2415,35712,12235,-7326,2141,1156,-2022,1357,-393,-198,402,-422,356,-195,-33,219,-261,162,-16,-81,95,-49
2415,2420,35796,12182,-7342,2206,1097,-2005,1378,-426,-171,387,-418,362,-213,-11,206,-261,172,-28,-74,95,-50
2420,2425,35881,12128,-7358,2270,1038,-1987,1398,-459,-145,371,-413,368,-230,10,192,-260,182,-39,-67,94,-52
2425,2430,35966,12075,-7375,2335,978,-1969,1417,-491,-118,355,-406,373,-247,33,176,-257,189,-50,-60,91,-53
2430,2435,36048,12022,-7391,2400,918,-1950,1436,-523,-91,337,-398,376,-263,54,159,-253,196,-60,-52,88,-53
2435,2440,36135,11969,-7408,2465,857,-1930,1455,-555,-64,319,-388,379,-279,76,141,-247,202,-70,-45,85,-53
2440,2445,36221,11916,-7424,2529,796,-1909,1472,-587,-37,299,-378,381,-293,97,123,-240,206,-80,-37,81,-53
2445,2448,36304,11870,-7449,2599,733,-1886,1486,-618,-6,274,-363,381,-310,122,102,-229,207,-90,-22,66,-45
2448,2453,36374,11834,-7471,2655,687,-1875,1502,-641,11,261,-354,381,-320,138,88,-224,207,-95,-13,56,-38
2453,2458,36462,11785,-7492,2725,619,-1845,1514,-673,44,236,-338,380,-333,160,65,-210,206,-105,3,40,-28
2458,2463,36537,11739,-7502,2782,553,-1807,1517,-705,81,209,-324,377,-342,181,40,-191,202,-115,19,26,-21
2463,2468,36614,11690,-7510,2838,486,-1768,1520,-736,117,182,-309,373,-349,199,15,-171,196,-123,34,12,-14
2468,2473,36692,11638,-7517,2894,417,-1727,1520,-764,152,155,-293,366,-354,217,-9,-151,190,-131,49,-1,-7
2473,2478,36776,11584,-7522,2951,348,-1684,1518,-792,186,129,-276,359,-358,233,-33,-131,183,-138,63,-13,-2
2478,2483,36861,11528,-7526,3007,279,-1641,1517,-818,219,102,-259,350,-360,248,-57,-109,174,-143,75,-24,3
2483,2488,36953,11464,-7532,3068,208,-1601,1518,-844,249,77,-239,338,-361,265,-82,-90,168,-148,84,-30,5
2488,2493,37049,11400,-7536,3129,137,-1561,1518,-868,277,53,-219,325,-361,281,-105,-71,161,-152,92,-36,7
2493,2501,37155,11329,-7542,3197,59,-1519,1520,-895,306,30,-201,312,-360,295,-129,-51,154,-157,101,-42,10
2501,2509,37308,11224,-7545,3292,-56,-1450,1516,-930,350,-8,-168,287,-354,314,-164,-18,138,-159,112,-52,13
2509,2517,37452,11122,-7541,3376,-166,-1377,1502,-960,393,-48,-135,263,-345,327,-195,16,117,-157,122,-63,18
2517,2525,37583,11023,-7532,3453,-273,-1300,1482,-985,436,-89,-102,237,-332,334,-222,50,93,-151,130,-74,25
2525,2533,37721,10923,-7522,3528,-379,-1222,1460,-1006,476,-128,-68,210,-317,339,-246,82,67,-141,134,-84,31
2533,2545,37875,10812,-7515,3614,-494,-1143,1442,-1032,516,-165,-35,182,-300,341,-268,114,42,-131,137,-92,36
2545,2557,38076,10660,-7497,3723,-650,-1026,1402,-1055,566,-218,16,136,-270,337,-293,154,4,-109,135,-101,44
2557,2569,38277,10510,-7476,3827,-802,-909,1357,-1072,610,-269,65,89,-234,326,-310,190,-32,-86,129,-107,51
2569,2581,38478,10361,-7454,3928,-953,-791,1309,-1082,650,-317,113,41,-193,308,-321,220,-66,-61,118,-108,54
2581,2593,38680,10215,-7442,4037,-1109,-665,1253,-1086,685,-361,162,-11,-147,283,-324,247,-100,-32,98,-96,51
2593,2605,38866,10088,-7428,4135,-1266,-521,1168,-1068,713,-410,218,-67,-97,247,-313,263,-139,16,55,-65,35
2605,2617,39050,9954,-7398,4213,-1412,-373,1071,-1037,733,-455,270,-120,-45,201,-286,266,-170,60,12,-32,19
2617,2629,39250,9804,-7356,4285,-1555,-223,968,-1000,745,-491,315,-170,9,149,-250,259,-191,99,-30,-2,5
2629,2641,39469,9635,-7302,4354,-1699,-74,866,-960,751,-519,352,-216,65,92,-208,245,-207,133,-63,20,-3
2641,2661,39727,9434,-7243,4441,-1866,86,768,-928,759,-541,381,-257,122,31,-163,231,-221,160,-88,35,-8
2661,2681,40100,9130,-7127,4532,-2088,326,594,-845,744,-560,418,-317,209,-70,-74,179,-216,188,-126,65,-21
2681,2701,40446,8841,-6998,4591,-2280,555,411,-740,706,-563,444,-362,279,-161,19,108,-181,191,-153,95,-38
2701,2721,40782,8553,-6867,4647,-2466,778,226,-624,652,-546,449,-390,334,-241,108,32,-135,175,-161,114,-52
2721,2753,41156,8255,-6752,4734,-2695,1049,-3,-475,572,-509,437,-403,379,-318,205,-64,-56,122,-131,99,-48
2753,2785,41690,7815,-6514,4742,-2921,1406,-382,-157,352,-377,367,-373,385,-368,303,-201,96,-17,-23,28,-15
2785,2835,42367,7236,-6168,4683,-3109,1737,-738,141,140,-235,263,-287,320,-342,331,-281,206,-127,64,-24,5
2835,2885,43226,6457,-5648,4500,-3229,2046,-1108,475,-122,-34,91,-124,169,-226,275,-292,270,-215,149,-86,35
2885,2935,43873,5876,-5231,4304,-3256,2249,-1412,807,-435,242,-158,118,-78,25,33,-81,106,-104,84,-55,25
2935,3000,44848,4977,-4508,3818,-3016,2220,-1525,990,-629,421,-323,286,-269,247,-209,161,-109,65,-33,13,-3
""".strip()

CERT_P19_380 = """
p19_380,19,50,18,18,50000,3000|501,163,101,68,45,26,18,13,12,11,9,8,6,6,5,4,2,2
1140,1148,13085,11391,7084,2326,-772,-1466,-602,347,510,61,-328,-273,43,216,110,-74,-122,-43,15
1148,1156,13245,11502,7075,2229,-868,-1494,-570,380,501,24,-348,-255,72,220,90,-93,-121,-31,26
1156,1164,13407,11610,7065,2130,-964,-1519,-535,412,488,-13,-364,-236,99,223,68,-111,-118,-17,33
1164,1172,13568,11717,7051,2030,-1058,-1540,-497,442,475,-50,-377,-213,125,223,46,-126,-112,-3,40
1172,1180,13729,11823,7034,1928,-1150,-1558,-459,471,458,-85,-386,-190,151,220,23,-138,-105,10,46
1180,1188,13892,11927,7015,1824,-1239,-1572,-420,499,441,-119,-393,-163,174,215,2,-148,-96,23,51
1188,1196,14055,12030,6994,1721,-1329,-1582,-379,524,421,-152,-397,-136,196,208,-19,-157,-84,35,55
1196,1204,14219,12133,6971,1615,-1416,-1591,-337,547,400,-184,-398,-109,216,199,-40,-162,-72,47,57
1204,1212,14381,12230,6945,1511,-1499,-1597,-294,571,378,-216,-396,-77,235,186,-61,-164,-58,57,57
1212,1220,14532,12320,6915,1406,-1579,-1597,-248,593,354,-246,-390,-47,250,171,-82,-165,-45,65,55
1220,1228,14679,12406,6881,1300,-1654,-1591,-202,612,331,-272,-382,-17,263,155,-101,-166,-33,72,54
1228,1233,14813,12480,6847,1203,-1720,-1580,-153,630,302,-299,-370,15,272,134,-120,-160,-18,77,50
1233,1238,14899,12530,6823,1137,-1764,-1572,-123,639,286,-313,-362,34,278,123,-131,-158,-10,80,48
1238,1243,14989,12582,6801,1070,-1809,-1565,-93,649,269,-327,-353,53,282,111,-141,-154,0,83,46
1243,1248,15079,12631,6776,1004,-1853,-1557,-62,659,251,-343,-342,74,285,96,-149,-148,8,84,43
1248,1253,15167,12679,6751,938,-1893,-1546,-31,667,234,-354,-332,91,287,83,-159,-144,16,86,41
1253,1258,15252,12728,6725,871,-1935,-1535,0,674,215,-367,-319,110,288,69,-167,-138,25,86,38
1258,1263,15339,12777,6700,805,-1977,-1524,32,681,196,-379,-306,130,287,53,-173,-129,33,86,35
1263,1268,15425,12825,6672,737,-2016,-1510,62,686,177,-389,-293,147,287,39,-180,-123,41,86,33
1268,1273,15511,12873,6645,669,-2055,-1495,93,691,158,-398,-278,164,285,25,-186,-114,50,86,30
1273,1278,15596,12920,6617,603,-2094,-1480,126,696,137,-408,-262,183,280,8,-190,-104,56,83,27
1278,1283,15681,12968,6588,534,-2131,-1463,158,699,117,-416,-245,200,276,-7,-194,-94,64,80,22
1283,1288,15764,13022,6559,461,-2170,-1443,190,700,96,-422,-228,216,271,-24,-197,-81,74,75,13
1288,1291,15848,13071,6530,394,-2201,-1421,221,699,74,-428,-210,232,264,-40,-199,-68,84,69,3
1291,1294,15904,13103,6511,350,-2225,-1410,241,699,60,-432,-198,242,259,-50,-198,-59,88,66,-2
1294,1297,15958,13135,6492,307,-2248,-1398,260,698,47,-435,-186,251,254,-59,-198,-50,91,62,-7
1297,1300,16012,13166,6473,264,-2269,-1385,280,698,34,-438,-174,260,248,-69,-197,-42,95,57,-11
1300,1303,16065,13196,6454,221,-2289,-1371,299,697,21,-439,-162,268,243,-79,-196,-33,98,53,-15
1303,1306,16120,13228,6433,177,-2309,-1356,318,694,9,-440,-151,275,238,-88,-196,-25,102,48,-20
1306,1309,16178,13260,6412,133,-2328,-1342,335,693,-4,-442,-138,283,231,-96,-195,-18,106,44,-26
1309,1312,16230,13292,6391,88,-2348,-1327,353,690,-16,-442,-126,290,225,-104,-193,-10,109,39,-30
1312,1315,16291,13322,6369,45,-2368,-1313,372,688,-29,-443,-113,297,218,-113,-191,-1,111,35,-34
1315,1318,16347,13353,6347,2,-2386,-1298,391,685,-42,-443,-101,304,211,-122,-188,7,111,30,-38
1318,1321,16401,13382,6325,-40,-2404,-1282,409,682,-56,-443,-88,311,203,-130,-185,16,112,25,-41
1321,1324,16457,13412,6303,-83,-2422,-1266,427,679,-68,-442,-75,316,194,-138,-181,23,113,20,-44
1324,1327,16515,13441,6281,-126,-2439,-1250,445,676,-81,-441,-62,322,186,-146,-177,31,113,15,-47
1327,1330,16570,13468,6257,-168,-2453,-1233,462,672,-94,-441,-49,326,176,-153,-173,38,115,11,-50
1330,1333,16618,13492,6233,-208,-2465,-1215,480,669,-106,-440,-37,330,166,-160,-169,46,116,8,-52
1333,1336,16669,13517,6208,-248,-2478,-1196,497,664,-119,-438,-25,333,157,-167,-164,53,116,4,-53
1336,1339,16722,13540,6183,-288,-2491,-1177,514,659,-130,-437,-12,335,147,-174,-160,61,116,0,-55
1339,1342,16774,13563,6159,-327,-2501,-1157,531,654,-142,-435,0,337,137,-181,-155,69,117,-3,-56
1342,1345,16820,13586,6134,-367,-2512,-1137,548,649,-154,-432,11,339,127,-187,-149,76,116,-7,-57
1345,1348,16874,13609,6109,-406,-2523,-1118,565,643,-166,-429,23,341,117,-193,-144,83,116,-11,-58
1348,1351,16923,13631,6083,-446,-2533,-1098,581,637,-178,-426,35,342,106,-199,-138,90,115,-15,-59
1351,1354,16973,13653,6057,-485,-2542,-1077,597,631,-189,-423,46,343,96,-204,-132,96,115,-19,-60
1354,1357,17023,13675,6032,-524,-2552,-1058,613,624,-201,-419,58,343,85,-209,-126,103,113,-23,-60
1357,1360,17075,13698,6006,-563,-2563,-1038,630,618,-213,-415,71,344,74,-214,-118,108,110,-26,-60
1360,1363,17123,13718,5981,-601,-2571,-1017,646,612,-225,-410,84,343,61,-218,-110,114,107,-29,-60
1363,1366,17174,13740,5955,-640,-2581,-997,662,604,-236,-405,96,343,50,-222,-103,119,104,-33,-59
1366,1369,17223,13761,5929,-679,-2589,-975,677,596,-246,-400,107,342,40,-226,-96,125,101,-37,-59
1369,1372,17272,13781,5902,-717,-2595,-953,692,589,-257,-395,117,340,29,-230,-89,130,100,-40,-60
1372,1375,17321,13803,5875,-756,-2602,-932,706,581,-267,-389,128,339,19,-232,-82,135,97,-44,-60
1375,1378,17371,13823,5848,-793,-2610,-911,722,573,-279,-383,140,336,6,-235,-73,139,93,-47,-59
1378,1381,17418,13843,5822,-831,-2617,-889,737,564,-290,-377,153,333,-6,-236,-65,142,88,-49,-58
1381,1384,17468,13864,5795,-871,-2624,-867,751,555,-299,-370,164,331,-16,-238,-57,147,84,-53,-57
1384,1387,17518,13883,5768,-907,-2628,-843,764,547,-309,-364,173,327,-27,-240,-50,151,82,-55,-57
1387,1390,17568,13905,5740,-946,-2636,-822,778,537,-318,-356,185,324,-38,-241,-41,154,77,-58,-56
1390,1393,17616,13925,5714,-984,-2642,-799,793,528,-330,-348,197,319,-50,-241,-32,155,72,-60,-54
1393,1396,17664,13943,5686,-1021,-2644,-776,805,518,-339,-341,206,315,-61,-241,-24,159,69,-63,-53
1396,1399,17714,13964,5658,-1060,-2650,-753,818,508,-347,-333,216,311,-71,-242,-16,162,64,-66,-52
1399,1402,17761,13984,5630,-1098,-2655,-730,832,498,-357,-324,228,305,-83,-240,-7,162,59,-67,-50
1402,1405,17811,14004,5603,-1135,-2659,-706,844,487,-366,-316,237,299,-94,-239,1,164,54,-69,-49
1405,1408,17860,14024,5574,-1174,-2662,-682,856,476,-375,-307,246,294,-104,-239,9,166,49,-71,-47
1408,1411,17908,14044,5546,-1213,-2667,-659,868,465,-383,-297,257,287,-115,-236,17,166,44,-73,-46
1411,1413,17957,14063,5519,-1249,-2670,-635,880,453,-392,-287,267,280,-126,-233,27,165,38,-74,-44
1413,1415,17987,14075,5499,-1273,-2669,-619,887,445,-397,-282,272,276,-132,-232,32,167,36,-75,-43
1415,1417,18016,14088,5480,-1298,-2670,-602,894,437,-402,-275,277,271,-139,-231,37,167,32,-76,-42
1417,1419,18050,14100,5461,-1322,-2671,-585,901,430,-408,-269,283,266,-146,-229,43,168,29,-76,-41
1419,1421,18082,14114,5442,-1349,-2674,-568,909,421,-413,-262,289,261,-153,-226,49,166,25,-76,-40
1421,1423,18117,14128,5422,-1375,-2676,-553,917,413,-419,-254,296,255,-160,-223,54,165,22,-77,-39
1423,1425,18151,14142,5402,-1401,-2678,-536,924,405,-423,-247,301,251,-166,-221,60,165,18,-78,-38
1425,1427,18181,14155,5382,-1426,-2677,-519,930,397,-427,-240,306,245,-172,-219,65,165,15,-79,-37
1427,1429,18215,14167,5362,-1451,-2677,-502,936,389,-432,-234,311,240,-178,-217,70,165,11,-79,-36
1429,1431,18246,14180,5343,-1475,-2678,-485,944,380,-437,-226,316,233,-185,-213,75,163,8,-78,-34
1431,1433,18279,14194,5323,-1501,-2679,-468,951,371,-442,-218,322,227,-191,-209,81,161,4,-78,-33
1433,1435,18310,14206,5303,-1526,-2678,-451,957,362,-446,-211,327,221,-197,-206,86,161,1,-78,-32
1435,1436,18341,14218,5284,-1548,-2677,-434,962,353,-450,-204,331,215,-203,-203,91,159,-3,-78,-31
1436,1438,18362,14228,5272,-1566,-2680,-424,967,349,-452,-199,334,212,-206,-201,94,158,-6,-77,-29
1438,1439,18393,14242,5253,-1590,-2678,-406,972,338,-456,-191,339,205,-213,-196,100,155,-11,-76,-25
1439,1440,18409,14251,5243,-1604,-2679,-397,975,333,-458,-186,341,201,-216,-194,103,153,-13,-76,-23
1440,1441,18426,14259,5232,-1618,-2679,-388,978,328,-460,-182,344,198,-219,-192,105,152,-16,-75,-21
1441,1442,18443,14267,5222,-1632,-2678,-379,980,323,-462,-178,346,195,-222,-191,108,150,-19,-75,-18
1442,1443,18462,14276,5211,-1647,-2678,-370,983,319,-463,-174,348,192,-225,-189,111,149,-22,-74,-16
1443,1444,18479,14284,5200,-1661,-2678,-360,985,314,-464,-170,350,189,-228,-187,114,148,-25,-74,-14
1444,1445,18498,14293,5189,-1675,-2678,-351,988,309,-466,-166,352,186,-231,-185,116,147,-28,-73,-11
1445,1446,18514,14301,5178,-1689,-2678,-342,990,304,-467,-162,354,182,-234,-183,119,145,-30,-73,-9
1446,1447,18533,14310,5167,-1703,-2678,-334,993,299,-469,-157,357,179,-236,-181,121,143,-33,-72,-7
1447,1448,18551,14318,5156,-1717,-2678,-325,996,294,-471,-152,359,175,-239,-178,123,142,-35,-72,-5
1448,1449,18568,14326,5145,-1731,-2677,-315,999,289,-472,-148,361,171,-242,-176,125,140,-38,-71,-3
1449,1450,18587,14334,5134,-1745,-2677,-306,1002,284,-474,-143,363,167,-245,-173,128,138,-40,-70,-1
1450,1451,18605,14342,5123,-1758,-2677,-297,1005,279,-476,-139,365,164,-247,-170,130,136,-42,-69,0
1451,1452,18623,14350,5112,-1772,-2677,-288,1007,274,-477,-134,367,160,-250,-168,132,134,-45,-68,2
1452,1453,18640,14358,5101,-1786,-2677,-279,1010,269,-479,-130,369,156,-253,-165,135,132,-47,-67,4
1453,1454,18658,14366,5090,-1800,-2676,-269,1012,263,-480,-125,371,152,-255,-163,137,129,-49,-66,6
1454,1455,18677,14374,5079,-1814,-2676,-260,1015,258,-481,-120,373,148,-258,-160,139,127,-51,-65,7
1455,1456,18695,14382,5067,-1828,-2675,-251,1017,253,-483,-116,375,144,-260,-157,141,125,-54,-64,9
1456,1457,18713,14390,5056,-1841,-2675,-241,1020,248,-484,-111,377,140,-262,-154,143,123,-56,-63,11
1457,1458,18733,14398,5045,-1855,-2674,-232,1022,243,-485,-107,378,137,-265,-152,146,121,-58,-62,12
1458,1459,18751,14406,5033,-1870,-2672,-223,1023,238,-486,-103,380,133,-267,-150,148,119,-61,-61,14
1459,1461,18774,14416,5020,-1887,-2673,-212,1027,234,-487,-98,381,130,-270,-148,150,118,-63,-60,16
1461,1463,18811,14433,4996,-1915,-2671,-193,1030,224,-488,-90,384,123,-274,-144,155,113,-67,-58,20
1463,1465,18848,14449,4972,-1943,-2668,-175,1033,214,-490,-81,386,116,-278,-139,159,109,-72,-56,24
1465,1467,18886,14464,4949,-1970,-2666,-156,1037,203,-491,-72,389,108,-282,-133,162,105,-76,-54,27
1467,1469,18922,14480,4925,-1997,-2663,-138,1040,193,-493,-63,392,99,-286,-127,166,100,-79,-51,30
1469,1471,18963,14495,4901,-2024,-2660,-120,1044,183,-496,-53,394,90,-289,-121,168,96,-83,-49,34
1471,1473,19002,14511,4877,-2050,-2658,-102,1048,173,-497,-43,396,82,-292,-115,171,91,-86,-47,37
1473,1475,19037,14524,4853,-2075,-2654,-83,1051,162,-498,-35,398,74,-295,-108,174,86,-89,-45,39
1475,1477,19069,14535,4829,-2098,-2647,-64,1053,150,-500,-27,399,66,-298,-101,177,82,-92,-44,40
1477,1479,19104,14547,4806,-2122,-2641,-46,1055,139,-502,-18,400,58,-300,-94,180,78,-95,-42,42
1479,1481,19139,14558,4782,-2145,-2635,-27,1057,128,-503,-10,401,50,-302,-88,183,73,-98,-40,43
1481,1483,19172,14569,4758,-2169,-2629,-8,1059,118,-504,-1,402,42,-303,-81,186,68,-101,-38,44
1483,1485,19205,14579,4734,-2191,-2622,10,1060,106,-506,7,402,34,-305,-74,189,64,-104,-37,46
1485,1488,19241,14592,4708,-2216,-2615,30,1063,96,-507,15,402,26,-306,-67,192,60,-107,-35,47
1488,1491,19293,14608,4672,-2250,-2604,58,1064,80,-508,26,402,15,-308,-57,195,53,-111,-32,49
1491,1494,19343,14624,4635,-2284,-2593,86,1065,64,-508,38,402,3,-309,-47,199,46,-115,-30,51
1494,1497,19394,14639,4598,-2317,-2582,113,1065,48,-509,51,401,-8,-309,-37,202,38,-118,-27,53
1497,1500,19443,14655,4561,-2350,-2570,141,1065,32,-509,63,400,-20,-310,-27,204,31,-121,-23,55
1500,1503,19496,14670,4524,-2383,-2558,168,1066,16,-509,75,399,-32,-310,-17,205,23,-124,-20,56
1503,1506,19544,14685,4488,-2415,-2546,195,1065,0,-509,87,397,-43,-309,-7,207,16,-126,-17,57
1506,1509,19593,14698,4451,-2446,-2532,222,1065,-17,-508,99,395,-55,-308,4,207,9,-128,-13,58
1509,1512,19647,14714,4413,-2480,-2521,248,1064,-32,-507,111,393,-67,-307,14,207,1,-129,-9,60
1512,1515,19694,14726,4377,-2509,-2506,275,1063,-49,-506,123,390,-78,-305,25,207,-6,-130,-6,60
1515,1518,19745,14741,4339,-2541,-2494,301,1062,-64,-504,135,387,-90,-303,34,206,-14,-131,-2,61
1518,1521,19794,14754,4303,-2571,-2479,327,1060,-80,-503,145,383,-100,-301,44,207,-21,-131,1,61
1521,1524,19843,14769,4265,-2604,-2466,354,1058,-94,-499,157,380,-111,-299,53,206,-28,-131,5,62
1524,1527,19891,14781,4228,-2632,-2450,380,1054,-110,-497,167,375,-121,-296,63,205,-35,-132,8,62
1527,1530,19941,14794,4191,-2663,-2435,405,1052,-125,-494,178,371,-132,-292,72,203,-42,-132,12,62
1530,1533,19993,14807,4153,-2693,-2420,430,1049,-139,-491,189,367,-142,-289,81,201,-49,-132,16,63
1533,1536,20041,14819,4117,-2721,-2405,456,1046,-155,-489,200,361,-154,-283,91,198,-56,-130,19,62
1536,1539,20089,14833,4080,-2751,-2391,481,1044,-171,-485,212,355,-165,-278,100,193,-62,-128,22,61
1539,1542,20139,14846,4042,-2782,-2375,507,1040,-185,-480,222,350,-175,-275,109,191,-69,-126,26,61
1542,1545,20187,14858,4005,-2808,-2358,532,1035,-199,-477,231,344,-183,-269,117,188,-76,-126,29,61
1545,1548,20235,14869,3968,-2836,-2341,556,1030,-215,-473,242,338,-193,-263,126,184,-82,-124,32,60
1548,1551,20283,14883,3930,-2866,-2327,582,1027,-230,-468,253,331,-204,-256,135,178,-88,-120,35,58
1551,1554,20333,14896,3892,-2896,-2310,607,1023,-243,-462,263,324,-213,-251,142,174,-93,-118,39,58
1554,1557,20382,14907,3855,-2923,-2292,631,1016,-257,-457,271,317,-221,-245,150,170,-99,-116,42,57
1557,1560,20431,14920,3818,-2951,-2276,656,1012,-273,-452,282,309,-231,-237,158,164,-104,-111,44,55
1560,1563,20478,14931,3780,-2977,-2258,680,1005,-287,-446,291,301,-239,-229,165,159,-110,-109,46,55
1563,1566,20528,14943,3742,-3006,-2240,704,999,-300,-440,299,293,-248,-223,173,154,-115,-106,49,53
1566,1569,20577,14956,3704,-3035,-2224,729,994,-315,-433,310,283,-257,-213,179,146,-119,-100,51,52
1569,1572,20625,14969,3665,-3063,-2205,753,987,-328,-426,318,275,-264,-207,185,140,-124,-97,54,51
1572,1575,20675,14981,3627,-3091,-2187,777,980,-342,-419,327,266,-272,-198,192,133,-128,-92,56,49
1575,1578,20722,14993,3589,-3119,-2169,802,973,-356,-412,335,256,-280,-188,198,126,-131,-88,58,47
1578,1581,20770,15005,3551,-3145,-2148,825,964,-369,-404,342,247,-286,-180,204,120,-136,-84,60,46
1581,1584,20819,15017,3513,-3172,-2130,849,957,-384,-396,352,236,-293,-169,209,112,-138,-79,61,44
1584,1587,20864,15028,3474,-3198,-2109,872,948,-396,-389,358,226,-299,-160,214,105,-142,-75,62,42
1587,1590,20915,15041,3436,-3225,-2090,896,940,-410,-380,366,215,-305,-149,219,97,-144,-69,63,40
1590,1592,20961,15052,3399,-3250,-2069,918,929,-422,-371,373,204,-311,-140,223,89,-147,-64,64,39
1592,1594,20995,15060,3372,-3268,-2055,933,923,-430,-365,377,198,-314,-134,226,84,-149,-61,66,38
1594,1596,21028,15068,3345,-3287,-2042,949,918,-439,-358,383,189,-318,-126,228,78,-150,-57,66,36
1596,1598,21061,15079,3318,-3306,-2028,966,911,-448,-351,387,181,-322,-118,231,72,-151,-52,66,33
1598,1600,21095,15090,3291,-3326,-2013,982,903,-457,-344,391,173,-325,-111,234,66,-152,-46,67,28
1600,1602,21130,15102,3262,-3347,-1998,998,896,-464,-337,395,165,-329,-104,236,59,-153,-40,67,23
1602,1604,21164,15114,3233,-3367,-1984,1014,888,-472,-330,399,157,-332,-96,238,53,-153,-34,68,19
1604,1606,21203,15125,3205,-3388,-1969,1031,881,-481,-322,403,148,-336,-88,240,46,-153,-28,68,15
1606,1608,21238,15136,3176,-3409,-1955,1047,874,-489,-314,407,139,-339,-80,241,39,-153,-22,68,11
1608,1610,21275,15147,3147,-3429,-1940,1063,866,-496,-306,411,130,-342,-72,243,33,-152,-16,67,7
1610,1612,21308,15158,3117,-3449,-1924,1079,859,-504,-298,414,121,-344,-64,243,26,-152,-10,67,3
1612,1614,21349,15170,3088,-3469,-1909,1095,851,-512,-290,418,111,-347,-56,244,20,-152,-4,67,-1
1614,1616,21387,15180,3058,-3489,-1893,1111,843,-520,-282,421,102,-349,-48,244,13,-151,1,66,-5
1616,1618,21423,15191,3028,-3509,-1878,1126,835,-527,-273,424,92,-351,-40,245,6,-149,7,65,-9
1618,1620,21459,15201,2999,-3527,-1861,1141,826,-535,-265,427,83,-352,-31,245,0,-148,13,64,-12
1620,1623,21504,15214,2966,-3550,-1845,1158,818,-542,-258,429,74,-354,-23,246,-6,-147,19,63,-17
1623,1626,21557,15230,2920,-3578,-1819,1180,804,-551,-245,432,61,-356,-12,247,-15,-145,27,61,-23
1626,1629,21618,15246,2873,-3607,-1794,1202,791,-561,-232,434,48,-358,0,247,-25,-143,35,60,-28
1629,1632,21672,15258,2828,-3632,-1768,1223,776,-570,-220,437,35,-358,11,246,-35,-141,43,59,-32
1632,1635,21724,15268,2784,-3654,-1740,1243,760,-580,-208,440,22,-357,24,244,-46,-139,50,59,-34
1635,1638,21776,15277,2741,-3674,-1712,1262,743,-590,-196,442,10,-355,36,242,-56,-137,56,58,-37
1638,1641,21826,15286,2698,-3694,-1684,1280,726,-599,-183,444,-3,-353,48,239,-66,-135,63,57,-39
1641,1644,21875,15294,2654,-3715,-1655,1298,710,-608,-171,445,-16,-351,60,236,-76,-132,69,56,-41
1644,1647,21928,15304,2609,-3735,-1627,1316,693,-617,-158,446,-28,-349,72,232,-86,-129,75,54,-44
1647,1650,21981,15312,2565,-3755,-1598,1334,676,-625,-145,447,-41,-346,83,228,-95,-125,82,52,-46
1650,1653,22032,15321,2520,-3775,-1569,1351,659,-633,-132,447,-54,-343,95,224,-104,-122,88,50,-48
1653,1658,22091,15331,2471,-3799,-1539,1372,643,-642,-120,447,-66,-339,107,219,-113,-118,93,48,-50
1658,1663,22178,15344,2396,-3830,-1490,1400,614,-654,-98,446,-87,-332,125,211,-127,-110,102,44,-53
1663,1668,22264,15356,2322,-3860,-1441,1426,585,-665,-76,445,-108,-324,143,201,-140,-102,109,39,-55
1668,1673,22346,15367,2249,-3887,-1391,1450,555,-676,-54,442,-128,-314,160,190,-152,-93,116,34,-57
1673,1678,22432,15377,2175,-3915,-1341,1475,524,-686,-32,438,-148,-303,177,178,-163,-84,122,29,-59
1678,1683,22518,15388,2100,-3942,-1291,1498,495,-694,-10,433,-167,-293,192,167,-173,-73,127,23,-61
1683,1688,22604,15398,2027,-3967,-1240,1520,463,-700,11,427,-185,-282,207,155,-183,-63,132,18,-62
1688,1693,22684,15407,1953,-3989,-1189,1539,432,-706,32,421,-201,-270,220,143,-192,-54,136,13,-63
1693,1698,22772,15417,1879,-4015,-1139,1561,402,-711,53,413,-220,-257,234,129,-198,-42,138,7,-63
1698,1703,22855,15426,1806,-4038,-1088,1580,371,-716,75,405,-237,-242,246,115,-204,-32,139,1,-63
1703,1708,22935,15433,1734,-4058,-1036,1596,339,-719,94,396,-251,-229,257,101,-210,-21,141,-4,-63
1708,1713,23023,15443,1659,-4082,-986,1615,309,-723,116,386,-269,-212,267,86,-213,-10,140,-10,-62
1713,1718,23103,15450,1587,-4100,-934,1630,277,-724,135,376,-282,-197,276,72,-217,0,140,-15,-61
1718,1723,23181,15457,1516,-4119,-883,1645,245,-726,156,364,-296,-180,284,56,-218,11,137,-19,-59
1723,1728,23266,15465,1443,-4138,-831,1659,215,-725,174,352,-309,-165,291,42,-220,21,136,-25,-58
1728,1733,23349,15473,1369,-4158,-779,1675,184,-725,194,338,-323,-147,297,26,-218,32,133,-29,-55
1733,1738,23430,15480,1298,-4174,-727,1686,151,-723,213,325,-334,-130,302,11,-218,43,129,-33,-53
1738,1743,23509,15487,1227,-4189,-674,1697,119,-721,231,311,-344,-112,306,-5,-216,52,125,-37,-50
1743,1748,23589,15494,1156,-4205,-622,1707,86,-718,250,296,-354,-92,308,-21,-212,62,120,-40,-48
1748,1753,23670,15501,1083,-4221,-569,1717,55,-714,267,280,-363,-74,310,-36,-209,71,114,-43,-45
1753,1758,23752,15509,1009,-4236,-516,1726,23,-709,284,264,-371,-55,311,-50,-203,80,107,-47,-42
1758,1763,23835,15523,932,-4254,-460,1735,-12,-702,302,246,-378,-34,311,-68,-196,89,95,-50,-31
1763,1768,23921,15537,853,-4273,-403,1744,-45,-693,320,226,-385,-12,311,-83,-186,97,83,-54,-21
1768,1773,24010,15551,772,-4289,-346,1751,-78,-684,335,206,-391,8,308,-98,-177,105,70,-57,-10
1773,1778,24102,15564,690,-4306,-288,1756,-110,-673,349,186,-396,28,306,-112,-167,112,56,-60,1
1778,1783,24193,15575,610,-4320,-230,1760,-144,-662,364,165,-399,50,301,-126,-156,118,42,-61,10
1783,1788,24282,15585,528,-4334,-172,1764,-177,-650,378,143,-401,71,294,-140,-143,122,27,-61,19
1788,1793,24363,15586,457,-4334,-117,1759,-212,-638,393,125,-400,90,284,-154,-130,130,18,-63,23
1793,1798,24436,15586,387,-4332,-62,1751,-246,-624,407,106,-398,108,272,-167,-116,136,7,-64,26
1798,1803,24517,15586,314,-4332,-6,1744,-279,-609,420,87,-396,126,260,-179,-101,142,-4,-65,30
1803,1808,24595,15585,243,-4329,49,1735,-313,-594,433,68,-392,143,247,-190,-86,146,-15,-65,34
1808,1813,24671,15584,172,-4325,104,1725,-345,-577,444,48,-387,160,233,-200,-70,149,-26,-64,38
1813,1818,24747,15582,101,-4320,158,1714,-378,-560,455,29,-381,176,218,-208,-54,151,-37,-63,41
1818,1823,24823,15579,29,-4315,213,1702,-409,-542,464,10,-375,191,204,-217,-38,151,-48,-61,45
1823,1828,24903,15577,-43,-4309,267,1690,-440,-524,472,-10,-368,206,188,-224,-22,151,-59,-58,49
1828,1833,24982,15574,-116,-4303,322,1678,-471,-505,480,-31,-359,222,171,-228,-5,148,-69,-54,52
1833,1838,25061,15569,-185,-4294,374,1664,-502,-486,489,-51,-349,236,152,-233,12,145,-77,-50,54
1838,1843,25141,15565,-259,-4286,428,1649,-530,-467,494,-71,-339,250,136,-236,27,142,-87,-46,57
1843,1848,25215,15560,-328,-4275,481,1631,-558,-446,499,-89,-328,261,119,-239,43,139,-96,-42,59
1848,1853,25297,15556,-401,-4266,534,1617,-587,-426,504,-110,-316,274,100,-239,58,132,-103,-37,60
1853,1858,25374,15550,-472,-4254,586,1599,-614,-404,507,-129,-303,284,82,-240,73,126,-110,-32,62
1858,1863,25453,15545,-542,-4242,638,1580,-641,-383,510,-147,-290,294,63,-239,87,120,-116,-28,62
1863,1868,25528,15539,-612,-4229,689,1561,-667,-361,512,-165,-275,303,43,-237,101,112,-121,-22,62
1868,1873,25609,15534,-685,-4217,742,1543,-693,-339,512,-184,-260,311,25,-234,114,104,-126,-16,62
1873,1878,25689,15528,-757,-4204,794,1523,-717,-317,511,-202,-245,319,7,-231,126,96,-130,-11,63
1878,1883,25770,15522,-830,-4191,846,1503,-741,-294,510,-220,-227,326,-13,-226,138,86,-133,-5,62
1883,1888,25850,15516,-901,-4177,897,1482,-765,-271,509,-238,-210,331,-32,-220,148,76,-135,0,60
1888,1891,25921,15509,-966,-4159,944,1458,-785,-246,505,-254,-193,335,-50,-213,158,66,-136,5,59
1891,1894,25970,15506,-1009,-4150,974,1444,-798,-232,503,-264,-182,337,-61,-209,164,60,-137,8,58
1894,1897,26019,15502,-1052,-4141,1005,1430,-812,-217,501,-274,-170,339,-73,-204,169,54,-136,11,57
1897,1900,26064,15498,-1095,-4130,1034,1415,-824,-203,498,-282,-160,340,-83,-199,175,48,-137,14,56
1900,1903,26113,15495,-1138,-4121,1065,1402,-838,-188,495,-293,-147,341,-95,-193,179,41,-135,17,55
1903,1906,26162,15491,-1182,-4110,1095,1386,-849,-174,491,-300,-137,342,-105,-189,184,35,-135,20,54
1906,1909,26210,15488,-1225,-4101,1126,1371,-862,-159,488,-310,-124,342,-116,-182,187,29,-133,22,52
1909,1912,26259,15484,-1269,-4090,1156,1356,-873,-145,483,-318,-112,342,-127,-177,192,23,-132,25,51
1912,1915,26306,15483,-1315,-4079,1187,1339,-886,-128,479,-326,-99,341,-138,-170,195,16,-129,29,46
1915,1918,26355,15483,-1361,-4068,1218,1321,-897,-112,474,-334,-87,340,-150,-163,199,8,-125,33,39
1918,1921,26408,15483,-1410,-4058,1252,1305,-909,-97,467,-343,-73,340,-160,-155,202,0,-120,37,33
1921,1924,26462,15483,-1460,-4048,1285,1289,-920,-81,460,-351,-59,339,-171,-148,203,-9,-116,41,28
1924,1927,26518,15482,-1510,-4038,1318,1273,-931,-66,453,-359,-45,337,-181,-140,204,-17,-110,46,22
1927,1930,26569,15481,-1558,-4026,1350,1254,-941,-49,447,-366,-32,335,-192,-132,206,-24,-104,49,16
1930,1933,26625,15479,-1606,-4014,1382,1236,-952,-33,439,-373,-18,332,-202,-123,206,-32,-98,51,10
1933,1936,26679,15477,-1657,-4002,1415,1219,-962,-18,431,-380,-3,329,-211,-114,206,-39,-92,55,5
1936,1939,26739,15475,-1708,-3990,1447,1201,-971,-2,422,-387,11,326,-220,-106,205,-47,-85,58,-1
1939,1942,26796,15473,-1759,-3978,1479,1183,-980,13,413,-393,25,322,-229,-97,204,-54,-78,60,-6
1942,1945,26853,15470,-1809,-3963,1510,1162,-988,29,405,-398,38,318,-238,-89,204,-61,-72,63,-12
1945,1948,26911,15467,-1861,-3950,1542,1144,-995,44,395,-403,52,314,-246,-80,202,-68,-64,65,-18
1948,1951,26963,15460,-1906,-3933,1570,1122,-1002,60,388,-408,65,308,-252,-70,201,-75,-60,67,-20
1951,1954,27012,15453,-1947,-3913,1596,1099,-1009,77,380,-413,77,301,-259,-60,201,-82,-56,68,-21
1954,1957,27061,15445,-1990,-3895,1622,1076,-1015,93,371,-417,89,294,-265,-49,198,-89,-51,70,-23
1957,1960,27112,15437,-2033,-3876,1648,1054,-1021,110,363,-421,101,286,-271,-38,196,-95,-46,71,-25
1960,1963,27160,15429,-2074,-3856,1673,1029,-1026,127,354,-424,112,279,-276,-27,194,-102,-41,72,-27
1963,1966,27207,15421,-2117,-3836,1699,1006,-1031,143,345,-427,124,271,-281,-16,190,-109,-36,72,-28
1966,1969,27255,15413,-2161,-3816,1724,983,-1035,159,335,-430,136,263,-285,-6,187,-114,-30,73,-31
1969,1972,27308,15404,-2201,-3795,1748,959,-1039,175,326,-433,146,255,-289,5,183,-120,-25,74,-33
1972,1975,27354,15395,-2243,-3774,1772,935,-1042,191,316,-435,158,246,-292,15,179,-126,-19,74,-35
1975,1978,27405,15386,-2286,-3753,1796,911,-1045,206,306,-437,169,238,-295,25,175,-131,-13,75,-37
1978,1981,27454,15377,-2326,-3730,1818,886,-1048,222,297,-439,179,229,-298,35,170,-136,-8,75,-39
1981,1984,27502,15368,-2368,-3709,1843,862,-1050,237,286,-439,189,220,-301,45,165,-141,-1,74,-41
1984,1987,27552,15358,-2410,-3687,1865,837,-1052,252,276,-440,199,211,-302,55,159,-145,5,74,-44
1987,1990,27601,15348,-2451,-3665,1888,813,-1054,268,265,-441,210,201,-304,65,153,-148,11,73,-46
1990,1993,27648,15338,-2491,-3643,1910,789,-1056,283,254,-442,221,190,-304,75,146,-151,17,71,-47
1993,1996,27696,15328,-2532,-3620,1932,764,-1057,297,243,-442,231,180,-305,85,139,-154,23,70,-49
1996,1999,27743,15318,-2571,-3596,1953,739,-1057,312,232,-441,239,170,-305,95,133,-157,29,68,-50
1999,2002,27795,15308,-2615,-3573,1976,715,-1058,325,221,-440,249,161,-306,103,126,-159,36,67,-53
2002,2007,27847,15297,-2659,-3548,1999,689,-1060,341,211,-439,258,150,-305,113,119,-161,41,66,-54
2007,2012,27930,15279,-2728,-3510,2036,648,-1061,364,191,-436,274,131,-304,127,106,-162,51,61,-56
2012,2015,28000,15261,-2785,-3468,2062,606,-1055,385,172,-433,286,115,-300,140,94,-165,60,59,-58
2015,2018,28044,15250,-2823,-3445,2081,580,-1054,399,160,-430,295,102,-297,149,85,-164,65,56,-58
2018,2021,28096,15239,-2864,-3420,2101,556,-1053,412,148,-427,303,92,-295,156,77,-164,71,53,-60
2021,2024,28145,15228,-2905,-3395,2122,531,-1051,423,137,-423,310,81,-293,163,70,-164,76,51,-61
2024,2027,28194,15217,-2944,-3371,2141,506,-1050,437,124,-420,319,68,-289,170,61,-162,80,47,-61
2027,2030,28238,15205,-2982,-3345,2158,480,-1047,449,113,-416,324,58,-285,177,53,-162,85,45,-62
2030,2033,28286,15194,-3020,-3320,2177,454,-1045,462,101,-412,331,46,-281,184,44,-160,89,42,-62
2033,2036,28333,15183,-3058,-3294,2194,429,-1041,473,89,-408,337,35,-277,190,36,-159,93,39,-62
2036,2039,28380,15172,-3096,-3269,2211,404,-1038,486,77,-403,344,23,-271,196,27,-156,96,36,-62
2039,2042,28427,15160,-3134,-3243,2228,378,-1034,497,65,-398,348,12,-267,202,19,-155,100,33,-62
2042,2045,28475,15149,-3174,-3217,2246,352,-1031,508,53,-392,355,0,-261,207,11,-152,103,30,-62
2045,2048,28522,15137,-3213,-3191,2263,327,-1026,518,41,-386,360,-11,-256,212,3,-149,107,26,-62
2048,2051,28572,15126,-3251,-3164,2281,301,-1023,529,29,-379,366,-22,-250,216,-6,-146,110,24,-61
2051,2054,28618,15115,-3290,-3138,2298,275,-1019,540,16,-372,371,-35,-243,220,-15,-142,112,21,-60
2054,2057,28666,15103,-3329,-3111,2314,249,-1014,549,4,-366,375,-45,-237,224,-23,-139,115,17,-60
2057,2060,28713,15092,-3368,-3085,2331,223,-1009,559,-8,-359,378,-57,-230,228,-31,-134,117,14,-59
2060,2063,28760,15080,-3406,-3058,2347,198,-1003,569,-21,-351,382,-69,-222,231,-40,-130,118,11,-58
2063,2066,28808,15069,-3445,-3031,2363,172,-997,579,-33,-344,385,-80,-215,234,-48,-125,120,8,-57
2066,2069,28857,15058,-3484,-3003,2378,145,-991,588,-45,-336,388,-92,-207,237,-56,-121,121,4,-56
2069,2071,28902,15051,-3522,-2975,2392,118,-982,597,-58,-327,390,-104,-198,239,-65,-115,122,-1,-50
2071,2073,28935,15045,-3551,-2956,2405,99,-978,602,-67,-321,392,-112,-193,240,-71,-110,122,-5,-46
2073,2075,28971,15039,-3581,-2937,2417,81,-973,607,-76,-314,394,-120,-187,242,-76,-105,122,-9,-43
2075,2077,29006,15033,-3611,-2918,2429,63,-968,612,-85,-307,395,-128,-182,243,-81,-100,122,-13,-40
2077,2079,29039,15026,-3641,-2898,2441,45,-963,617,-93,-300,396,-137,-176,244,-87,-95,121,-17,-37
2079,2081,29075,15020,-3670,-2879,2453,26,-959,622,-102,-293,398,-144,-170,244,-92,-90,121,-21,-33
2081,2083,29109,15014,-3698,-2859,2462,7,-952,628,-110,-286,398,-152,-163,245,-98,-85,119,-24,-29
2083,2085,29145,15008,-3725,-2839,2472,-12,-946,634,-119,-279,398,-160,-156,246,-103,-81,118,-27,-25
2085,2087,29181,15001,-3755,-2819,2484,-30,-940,638,-128,-272,398,-168,-149,246,-107,-75,117,-31,-22
2087,2089,29220,14994,-3786,-2799,2495,-48,-935,643,-136,-264,399,-176,-143,246,-112,-69,115,-34,-18
2089,2091,29253,14987,-3816,-2778,2506,-66,-929,647,-144,-256,399,-183,-136,245,-116,-63,114,-37,-15
2091,2093,29291,14979,-3846,-2758,2517,-85,-923,650,-153,-248,400,-191,-130,244,-121,-58,112,-40,-11
2093,2095,29332,14972,-3877,-2737,2528,-103,-917,654,-161,-240,400,-198,-123,244,-125,-52,110,-44,-8
2095,2097,29366,14964,-3905,-2717,2536,-122,-910,659,-170,-233,398,-206,-115,243,-129,-47,107,-47,-4
2097,2099,29406,14957,-3934,-2696,2546,-140,-903,663,-178,-225,397,-213,-108,242,-133,-42,105,-50,-1
2099,2101,29445,14949,-3965,-2675,2557,-158,-897,666,-186,-217,397,-220,-101,241,-137,-36,103,-52,2
2101,2103,29482,14940,-3995,-2653,2567,-176,-890,669,-194,-208,396,-227,-94,239,-141,-30,100,-55,6
2103,2105,29524,14932,-4026,-2632,2577,-194,-883,672,-202,-200,395,-234,-88,238,-144,-24,97,-58,9
2105,2107,29562,14923,-4057,-2610,2587,-212,-876,674,-210,-191,394,-241,-81,236,-148,-19,94,-61,12
2107,2109,29601,14915,-4086,-2589,2595,-231,-868,677,-218,-183,391,-248,-73,235,-151,-13,91,-63,16
2109,2111,29638,14905,-4113,-2567,2603,-250,-860,680,-226,-175,390,-253,-66,232,-155,-7,89,-65,17
2111,2113,29669,14895,-4137,-2545,2608,-268,-851,683,-234,-168,387,-259,-58,229,-160,-2,88,-66,18
2113,2115,29704,14884,-4162,-2522,2612,-286,-842,686,-241,-161,385,-264,-50,227,-164,3,87,-68,19
2115,2117,29740,14874,-4188,-2499,2619,-303,-834,688,-249,-153,382,-269,-42,224,-167,8,85,-70,20
2117,2120,29778,14863,-4216,-2475,2626,-323,-826,692,-256,-145,380,-274,-34,221,-171,13,84,-72,21
2120,2123,29829,14847,-4253,-2441,2632,-350,-811,695,-267,-134,375,-281,-23,216,-177,21,82,-74,23
2123,2126,29880,14831,-4291,-2407,2640,-376,-797,697,-278,-122,371,-287,-11,211,-181,30,78,-76,25
2126,2129,29932,14815,-4326,-2373,2646,-403,-783,701,-289,-111,365,-294,1,205,-186,37,75,-78,27
2129,2132,29983,14798,-4364,-2338,2653,-429,-769,703,-300,-98,360,-300,13,198,-189,45,71,-79,29
2132,2135,30035,14782,-4399,-2304,2659,-456,-753,706,-311,-86,354,-306,26,191,-192,53,67,-80,30
2135,2138,30089,14765,-4438,-2269,2665,-482,-739,707,-321,-73,348,-312,36,184,-195,61,62,-82,33
2138,2141,30138,14748,-4472,-2234,2668,-507,-723,708,-331,-62,342,-316,48,177,-198,68,59,-83,35
2141,2144,30190,14730,-4510,-2198,2674,-533,-708,708,-340,-50,336,-321,58,171,-200,76,54,-84,37
2144,2147,30241,14713,-4543,-2163,2677,-558,-692,710,-351,-38,328,-325,71,162,-202,83,49,-84,39
2147,2150,30295,14695,-4581,-2128,2683,-584,-677,710,-361,-24,321,-330,82,154,-202,90,44,-84,41
2150,2153,30343,14678,-4614,-2092,2684,-609,-660,710,-370,-13,314,-333,93,146,-204,97,39,-84,43
2153,2156,30395,14660,-4651,-2056,2688,-633,-644,709,-378,0,307,-336,102,138,-204,104,34,-85,45
2156,2159,30442,14642,-4682,-2021,2689,-658,-627,708,-388,12,298,-338,114,128,-204,110,29,-84,46
2159,2162,30496,14624,-4718,-1985,2692,-682,-611,707,-396,25,290,-341,125,120,-203,116,23,-84,48
2162,2165,30543,14605,-4752,-1948,2693,-706,-594,705,-404,36,282,-343,134,112,-203,122,18,-83,50
2165,2168,30593,14587,-4783,-1913,2693,-730,-577,705,-413,49,272,-344,145,101,-201,128,13,-82,51
2168,2171,30647,14569,-4820,-1876,2696,-754,-561,702,-420,62,264,-346,154,93,-199,133,6,-81,53
2171,2174,30695,14550,-4852,-1840,2696,-778,-543,699,-427,73,255,-347,164,84,-198,138,1,-80,54
2174,2177,30742,14532,-4883,-1804,2695,-801,-525,697,-435,85,245,-347,173,73,-196,142,-4,-78,55
2177,2180,30793,14513,-4917,-1767,2695,-824,-508,694,-442,97,235,-347,182,65,-193,147,-10,-77,57
2180,2183,30842,14494,-4950,-1730,2696,-847,-491,691,-448,110,225,-347,191,55,-189,150,-16,-75,58
2183,2186,30891,14476,-4980,-1694,2693,-870,-473,688,-455,121,215,-346,200,45,-186,154,-21,-73,59
2186,2189,30936,14457,-5010,-1658,2690,-892,-454,684,-461,132,205,-344,208,35,-183,158,-25,-72,59
2189,2192,30989,14438,-5043,-1621,2690,-915,-437,680,-468,144,194,-343,216,25,-179,160,-31,-69,60
2192,2195,31037,14419,-5076,-1583,2689,-937,-420,675,-472,156,184,-342,224,16,-175,163,-37,-67,61
2195,2198,31085,14400,-5108,-1546,2686,-959,-402,671,-477,167,173,-340,231,7,-170,165,-41,-64,62
2198,2201,31134,14381,-5138,-1510,2683,-981,-383,666,-483,179,161,-337,238,-4,-165,167,-46,-61,62
2201,2204,31182,14362,-5168,-1474,2679,-1002,-364,661,-488,190,150,-334,245,-14,-160,169,-50,-59,62
2204,2207,31230,14344,-5198,-1437,2675,-1023,-346,656,-493,200,139,-330,252,-24,-155,170,-54,-56,62
2207,2210,31275,14325,-5227,-1400,2671,-1044,-327,650,-497,211,128,-326,258,-33,-150,172,-59,-53,62
2210,2213,31326,14306,-5258,-1363,2667,-1065,-308,644,-501,221,116,-322,263,-43,-144,172,-63,-51,62
2213,2216,31373,14287,-5289,-1326,2663,-1086,-290,638,-504,232,104,-318,269,-52,-138,172,-67,-48,62
2216,2219,31421,14267,-5320,-1288,2659,-1107,-271,631,-507,243,92,-314,274,-61,-131,172,-71,-45,61
2219,2222,31471,14250,-5351,-1248,2654,-1128,-253,624,-510,253,80,-309,279,-69,-124,172,-76,-42,59
2222,2225,31521,14234,-5384,-1209,2648,-1150,-232,616,-512,263,67,-303,285,-80,-117,171,-80,-35,55
2225,2228,31571,14218,-5418,-1170,2642,-1171,-211,607,-514,273,54,-297,290,-91,-109,170,-84,-28,51
2228,2230,31617,14202,-5449,-1131,2635,-1190,-191,598,-516,283,41,-290,294,-100,-101,167,-88,-21,46
2230,2232,31650,14191,-5472,-1104,2631,-1205,-177,592,-516,290,32,-287,296,-107,-95,166,-90,-17,43
2232,2234,31684,14179,-5494,-1076,2627,-1219,-164,585,-516,296,23,-282,299,-113,-89,164,-93,-13,40
2234,2236,31721,14167,-5518,-1049,2624,-1233,-151,579,-517,303,14,-277,302,-119,-84,161,-95,-9,37
2236,2238,31757,14155,-5542,-1021,2620,-1246,-137,573,-517,309,5,-272,304,-125,-78,159,-97,-4,34
2238,2240,31792,14142,-5565,-994,2615,-1260,-124,567,-517,315,-4,-267,306,-131,-73,156,-99,0,31
2240,2242,31826,14130,-5587,-966,2611,-1274,-110,560,-516,322,-13,-263,307,-137,-67,154,-101,4,27
2242,2244,31864,14118,-5610,-938,2606,-1287,-97,554,-516,328,-23,-258,309,-143,-61,151,-102,8,24
2244,2246,31899,14105,-5632,-910,2600,-1300,-82,547,-516,333,-31,-251,311,-148,-55,148,-103,12,21
2246,2248,31935,14093,-5653,-884,2594,-1312,-68,540,-516,339,-40,-245,312,-154,-50,145,-103,16,17
2248,2250,31973,14080,-5676,-856,2589,-1325,-54,533,-515,344,-49,-239,313,-160,-44,141,-104,20,14
2250,2252,32009,14066,-5699,-828,2584,-1338,-41,526,-514,350,-59,-233,313,-165,-38,137,-104,24,11
2252,2255,32051,14052,-5725,-797,2579,-1353,-27,519,-513,356,-68,-227,314,-170,-32,134,-105,28,8
2255,2258,32106,14031,-5759,-755,2571,-1372,-7,508,-511,364,-82,-217,314,-177,-24,127,-105,33,3
2258,2261,32163,14009,-5793,-713,2562,-1391,13,497,-509,371,-97,-207,314,-184,-15,121,-104,39,-1
2261,2264,32224,13988,-5827,-670,2553,-1409,34,486,-507,379,-111,-197,314,-191,-6,114,-104,44,-6
2264,2267,32282,13966,-5859,-628,2542,-1426,54,474,-504,386,-124,-186,313,-197,3,107,-103,49,-10
2267,2270,32325,13943,-5882,-588,2526,-1440,76,461,-502,391,-134,-175,309,-204,12,103,-105,52,-11
2270,2273,32381,13920,-5908,-548,2511,-1454,97,449,-500,397,-146,-165,306,-210,22,98,-107,56,-13
2273,2276,32429,13897,-5931,-509,2495,-1467,119,436,-498,403,-157,-152,302,-216,32,92,-107,59,-14
2276,2279,32479,13874,-5957,-468,2481,-1482,140,423,-495,408,-169,-141,297,-221,41,85,-107,62,-16
2279,2282,32527,13850,-5979,-429,2463,-1493,161,410,-492,413,-179,-129,292,-226,51,80,-108,65,-17
2282,2285,32575,13827,-6003,-389,2447,-1506,182,397,-488,418,-190,-118,287,-230,60,73,-107,68,-19
2285,2288,32627,13803,-6026,-350,2430,-1519,203,383,-485,422,-202,-105,281,-234,69,66,-106,70,-21
2288,2291,32674,13779,-6049,-310,2412,-1529,224,369,-481,426,-211,-94,276,-237,78,60,-106,73,-23
2291,2294,32724,13755,-6072,-270,2396,-1542,245,355,-476,429,-222,-82,269,-240,87,51,-104,75,-25
2294,2297,32770,13731,-6094,-231,2377,-1552,266,341,-472,433,-231,-70,262,-243,96,45,-102,77,-26
2297,2300,32826,13706,-6119,-190,2361,-1564,285,327,-466,436,-242,-58,256,-245,104,37,-100,80,-29
2300,2303,32872,13682,-6139,-151,2342,-1574,306,312,-461,439,-251,-45,248,-246,112,29,-98,82,-30
2303,2308,32929,13655,-6167,-106,2325,-1588,328,299,-456,441,-261,-33,241,-248,120,22,-96,84,-33
2308,2313,33009,13614,-6203,-40,2293,-1603,361,275,-446,444,-275,-13,228,-250,132,9,-91,86,-36
2313,2318,33093,13572,-6239,26,2261,-1619,393,250,-435,446,-290,7,214,-250,144,-4,-86,88,-39
2318,2323,33174,13530,-6274,91,2228,-1632,426,225,-423,447,-304,28,199,-248,154,-17,-79,89,-43
2323,2328,33253,13488,-6307,156,2193,-1645,459,199,-411,447,-317,48,183,-245,164,-30,-73,90,-45
2328,2333,33336,13445,-6343,223,2160,-1658,489,174,-397,446,-329,67,168,-243,172,-42,-65,90,-49
2333,2338,33413,13403,-6374,287,2124,-1667,520,148,-384,444,-339,86,151,-238,180,-54,-58,90,-51
2338,2343,33491,13361,-6406,351,2087,-1676,550,123,-370,441,-349,105,134,-233,187,-65,-51,89,-53
2343,2348,33575,13317,-6440,418,2052,-1687,579,98,-354,437,-360,124,118,-226,192,-76,-43,88,-56
2348,2353,33653,13275,-6471,483,2015,-1695,608,72,-338,432,-368,142,100,-219,197,-87,-35,86,-57
2353,2358,33731,13232,-6502,547,1977,-1701,636,46,-322,427,-374,160,82,-211,201,-97,-27,84,-59
2358,2363,33809,13189,-6532,611,1939,-1706,664,20,-306,420,-380,176,64,-203,204,-105,-19,82,-61
2363,2368,33890,13147,-6562,675,1901,-1711,691,-6,-289,413,-386,193,45,-193,206,-113,-11,78,-61
2368,2373,33967,13104,-6591,739,1861,-1714,717,-31,-272,404,-390,208,27,-183,208,-121,-3,76,-62
2373,2378,34045,13064,-6622,804,1819,-1718,744,-56,-254,394,-394,224,9,-171,207,-129,5,71,-60
2378,2381,34121,13027,-6654,870,1777,-1720,767,-84,-231,383,-396,241,-11,-158,204,-137,18,60,-55
2381,2384,34174,13002,-6677,913,1752,-1722,783,-99,-219,375,-398,251,-23,-150,202,-141,25,54,-52
2384,2387,34224,12977,-6700,957,1725,-1723,797,-114,-206,367,-399,260,-35,-143,201,-145,33,47,-49
2387,2390,34274,12953,-6720,1000,1698,-1724,812,-129,-193,359,-399,269,-46,-134,198,-149,39,41,-44
2390,2393,34325,12927,-6741,1043,1672,-1725,827,-145,-180,350,-399,278,-58,-126,195,-151,46,35,-40
2393,2396,34378,12902,-6760,1084,1644,-1723,841,-161,-168,342,-398,286,-71,-117,193,-153,51,29,-36
2396,2399,34426,12876,-6780,1125,1616,-1721,854,-176,-155,333,-396,293,-82,-108,190,-155,57,22,-32
2399,2402,34485,12850,-6801,1169,1588,-1720,868,-190,-142,324,-395,301,-93,-99,187,-157,62,15,-28
2402,2407,34549,12819,-6826,1218,1560,-1723,883,-205,-129,315,-393,310,-104,-91,183,-158,68,9,-24
2407,2412,34641,12771,-6861,1290,1514,-1721,904,-229,-107,297,-390,321,-123,-76,175,-158,76,-2,-17
2412,2417,34736,12724,-6892,1361,1466,-1717,923,-252,-85,280,-385,331,-140,-60,166,-158,83,-12,-10
2417,2422,34832,12675,-6924,1431,1418,-1710,941,-275,-64,262,-379,340,-157,-46,158,-156,89,-23,-3
2422,2427,34929,12624,-6956,1502,1370,-1704,958,-296,-42,244,-372,348,-173,-31,148,-154,95,-33,4
2427,2432,35018,12574,-6981,1567,1320,-1694,974,-319,-20,226,-363,353,-188,-14,137,-152,100,-41,8
2432,2437,35104,12523,-6999,1628,1269,-1681,989,-342,1,209,-354,356,-203,4,125,-150,106,-47,10
2437,2442,35185,12473,-7014,1686,1218,-1665,1003,-365,22,192,-344,358,-216,22,113,-148,111,-52,12
2442,2447,35268,12422,-7031,1745,1166,-1649,1015,-387,42,175,-333,358,-228,38,101,-146,116,-58,14
2447,2452,35352,12371,-7047,1804,1115,-1633,1027,-408,63,157,-322,358,-240,55,88,-141,119,-63,17
2452,2457,35432,12320,-7060,1860,1064,-1615,1037,-428,83,139,-310,357,-250,71,74,-137,122,-68,20
2457,2462,35513,12269,-7074,1916,1013,-1597,1047,-449,104,121,-297,354,-259,88,60,-130,124,-73,23
2462,2467,35597,12217,-7088,1973,962,-1579,1056,-467,124,102,-284,352,-268,102,46,-123,125,-78,26
2467,2472,35675,12167,-7099,2026,911,-1558,1063,-486,144,85,-270,347,-275,117,32,-116,125,-82,29
2472,2477,35757,12115,-7111,2082,860,-1539,1071,-504,163,65,-256,343,-282,131,17,-107,125,-86,32
2477,2482,35833,12064,-7120,2133,809,-1516,1076,-521,182,48,-241,336,-287,145,3,-99,124,-89,35
2482,2487,35917,12011,-7133,2188,758,-1496,1082,-537,202,27,-225,330,-292,157,-12,-88,121,-92,38
2487,2492,35990,11960,-7141,2239,707,-1472,1085,-554,220,9,-209,321,-295,170,-26,-79,119,-94,41
2492,2497,36071,11909,-7151,2291,655,-1450,1089,-569,239,-10,-193,313,-297,180,-40,-68,115,-96,44
2497,2502,36149,11857,-7159,2343,604,-1426,1092,-583,256,-29,-176,303,-299,191,-54,-58,112,-98,47
2502,2507,36221,11806,-7166,2392,552,-1400,1093,-598,274,-48,-158,293,-299,201,-68,-47,107,-98,50
2507,2512,36297,11756,-7174,2442,500,-1374,1094,-612,291,-67,-140,281,-298,209,-81,-36,102,-99,52
2512,2517,36378,11703,-7183,2495,448,-1350,1095,-624,308,-87,-121,270,-297,217,-93,-24,96,-99,55
2517,2522,36452,11651,-7190,2546,395,-1323,1094,-636,324,-106,-101,256,-294,224,-105,-13,90,-98,57
2522,2527,36528,11601,-7196,2594,343,-1295,1092,-647,340,-125,-83,242,-290,230,-117,-2,85,-98,59
2527,2532,36604,11551,-7204,2645,287,-1265,1089,-658,356,-144,-62,227,-285,236,-129,10,76,-94,59
2532,2537,36683,11503,-7219,2706,225,-1232,1083,-668,373,-165,-39,209,-279,242,-143,28,60,-85,55
2537,2540,36756,11457,-7229,2761,166,-1197,1074,-675,388,-187,-15,191,-271,246,-155,44,44,-75,51
2540,2543,36807,11426,-7236,2796,128,-1175,1070,-680,397,-201,0,180,-266,248,-163,55,35,-69,47
2543,2546,36859,11395,-7243,2832,90,-1154,1065,-684,406,-213,14,167,-261,250,-169,64,26,-62,44
2546,2551,36918,11359,-7252,2874,48,-1132,1062,-689,414,-224,28,155,-256,252,-176,73,17,-56,41
2551,2556,37003,11305,-7260,2930,-14,-1092,1051,-695,428,-243,52,134,-244,254,-187,86,2,-44,34
2556,2561,37096,11248,-7268,2988,-79,-1053,1040,-700,440,-263,76,112,-232,253,-195,99,-11,-33,28
2561,2566,37190,11187,-7276,3046,-143,-1014,1028,-703,452,-282,101,90,-220,251,-201,112,-26,-21,22
2566,2571,37287,11124,-7282,3104,-208,-974,1015,-704,461,-301,125,68,-207,247,-206,123,-39,-10,16
2571,2576,37386,11060,-7287,3161,-272,-933,1000,-705,470,-318,148,46,-193,244,-210,133,-53,2,9
2576,2584,37501,10989,-7294,3225,-343,-891,988,-708,479,-333,171,22,-177,240,-214,141,-64,14,2
2584,2592,37660,10881,-7292,3308,-444,-822,959,-706,492,-358,207,-15,-150,228,-216,153,-82,30,-6
2592,2600,37805,10775,-7278,3375,-540,-748,926,-702,504,-380,237,-50,-119,211,-217,167,-99,40,-9
2600,2612,37966,10659,-7265,3452,-644,-673,895,-700,514,-399,266,-86,-88,193,-216,179,-114,51,-13
2612,2624,38184,10498,-7236,3543,-781,-561,837,-687,525,-424,306,-135,-41,162,-207,189,-133,67,-20
2624,2636,38398,10336,-7202,3627,-914,-451,778,-670,531,-445,341,-182,7,126,-191,192,-147,81,-27
2636,2648,38609,10174,-7167,3708,-1043,-342,717,-649,532,-461,373,-226,54,88,-169,188,-155,93,-35
2648,2668,38846,9996,-7133,3806,-1189,-226,658,-631,532,-473,400,-268,100,49,-146,180,-160,103,-42
2668,2688,39177,9736,-7067,3926,-1396,-39,544,-578,515,-479,431,-324,170,-17,-96,154,-157,111,-53
2688,2708,39512,9486,-7018,4071,-1633,178,398,-499,475,-464,446,-372,242,-99,-21,93,-116,91,-48
2708,2728,39892,9206,-6947,4207,-1873,406,239,-401,413,-426,438,-399,300,-173,60,19,-56,54,-29
2728,2760,40365,8853,-6847,4346,-2127,645,77,-304,342,-368,404,-404,340,-233,125,-46,5,8,-6
2760,2810,41049,8296,-6595,4426,-2421,986,-195,-127,223,-267,314,-347,338,-288,216,-143,82,-36,10
2810,2860,41899,7563,-6191,4397,-2666,1337,-516,115,40,-105,158,-214,258,-275,262,-223,163,-95,40
2860,2910,42644,6939,-5863,4404,-2913,1674,-831,372,-183,121,-82,21,55,-119,150,-144,112,-68,29
2910,3000,43592,6099,-5274,4126,-2909,1846,-1069,600,-376,294,-261,224,-168,105,-51,17,-2,-1,1
""".strip()

CERT_T58_QUARTER = """
T58_quarter,14999,60000,58,24,50000,60000|448,145,94,70,49,35,28,22,17,12,11,10,8,8,7,6,6,5,5,4,3,3,2,2
14999,15000,8419,7957,6610,4681,2600,796,-417,-930,-848,-425,47,346,388,224,-14,-191,-236,-156,-19,94,135,107,49,1,-13
15000,15400,8596,8120,6731,4743,2600,745,-497,-1014,-916,-467,29,344,389,220,-26,-210,-255,-171,-28,90,134,106,47,-1,-14
15400,15800,9076,8543,6979,4764,2421,462,-760,-1165,-929,-384,132,395,359,128,-131,-276,-255,-115,46,141,137,64,-13,-48,-36
15800,16200,9460,8859,7121,4700,2197,184,-984,-1261,-893,-270,241,437,318,38,-209,-295,-206,-26,127,179,125,26,-51,-69,-41
16200,16440,9794,9121,7222,4614,1976,-67,-1160,-1304,-816,-142,337,450,254,-54,-269,-286,-137,61,185,184,89,-22,-81,-74,-33
16440,16680,10030,9307,7297,4560,1830,-235,-1279,-1339,-774,-68,391,452,209,-110,-297,-269,-87,112,209,176,63,-45,-90,-71,-28
16680,16920,10266,9495,7370,4500,1677,-405,-1393,-1362,-723,5,435,443,162,-159,-315,-245,-38,157,229,165,36,-68,-98,-67,-22
16920,17160,10507,9688,7444,4438,1520,-578,-1506,-1382,-667,84,479,429,107,-211,-326,-209,20,200,236,141,5,-84,-95,-55,-15
17160,17400,10730,9866,7505,4365,1358,-746,-1604,-1380,-594,165,515,406,52,-254,-326,-168,75,234,233,111,-27,-98,-89,-43,-9
17400,17640,10917,10023,7549,4277,1193,-899,-1671,-1341,-489,264,553,375,-9,-293,-314,-115,129,252,203,57,-72,-110,-69,-10,14
17640,17800,11106,10173,7582,4184,1029,-1044,-1724,-1288,-381,355,575,332,-73,-324,-288,-54,179,256,161,-1,-109,-109,-43,17,29
17800,17960,11253,10286,7606,4114,907,-1152,-1765,-1255,-309,413,588,302,-112,-337,-265,-12,210,254,131,-38,-130,-107,-27,31,33
17960,18120,11411,10404,7631,4039,780,-1261,-1805,-1222,-239,467,595,271,-148,-346,-238,30,238,250,101,-72,-146,-103,-14,41,36
18120,18280,11571,10522,7653,3962,652,-1368,-1842,-1184,-169,518,599,237,-183,-350,-207,73,261,240,68,-103,-158,-96,0,50,36
18280,18440,11732,10638,7671,3880,523,-1472,-1872,-1142,-97,567,598,201,-216,-351,-175,113,279,225,34,-132,-167,-86,15,58,37
18440,18600,11884,10750,7684,3795,394,-1571,-1895,-1093,-24,612,593,164,-247,-348,-141,151,292,205,-1,-158,-170,-73,30,65,37
18600,18760,12039,10859,7694,3708,267,-1666,-1911,-1039,50,655,584,125,-276,-342,-105,186,299,182,-37,-180,-170,-57,45,71,37
18760,18920,12180,10960,7700,3621,141,-1755,-1918,-978,126,692,569,83,-304,-333,-71,217,301,154,-72,-198,-162,-36,61,73,33
18920,19080,12324,11057,7702,3533,21,-1837,-1923,-916,203,731,552,36,-334,-320,-30,247,295,119,-106,-207,-147,-16,71,73,30
19080,19240,12462,11153,7702,3442,-101,-1914,-1917,-847,278,760,528,-8,-357,-305,6,271,287,87,-136,-215,-132,5,81,71,26
19240,19400,12595,11246,7700,3349,-221,-1986,-1905,-775,350,786,501,-52,-377,-287,43,291,274,54,-163,-218,-115,25,90,69,22
19400,19560,12728,11336,7695,3258,-338,-2056,-1891,-700,425,809,468,-102,-397,-263,82,308,253,15,-186,-211,-90,44,92,61,17
19560,19660,12853,11420,7688,3167,-448,-2113,-1866,-625,489,820,431,-145,-408,-238,117,320,233,-19,-206,-204,-68,61,95,55,13
19660,19760,12931,11480,7687,3108,-522,-2152,-1848,-570,536,827,404,-177,-416,-220,140,325,214,-44,-215,-192,-46,74,91,42,3
19760,19860,13013,11543,7686,3046,-599,-2191,-1828,-516,582,835,376,-209,-423,-199,164,326,192,-68,-221,-177,-24,86,87,29,-8
19860,19960,13100,11607,7682,2981,-676,-2230,-1808,-459,629,840,346,-239,-427,-178,185,326,169,-93,-227,-159,-1,96,82,16,-17
19960,20060,13187,11670,7678,2917,-754,-2266,-1785,-402,673,842,316,-268,-429,-156,206,323,145,-116,-229,-140,21,105,74,3,-25
20060,20160,13283,11735,7672,2848,-835,-2303,-1760,-345,714,842,288,-293,-428,-135,223,318,123,-138,-232,-124,42,114,68,-9,-32
20160,20260,13375,11801,7664,2778,-916,-2339,-1733,-288,754,840,258,-316,-425,-114,238,312,99,-159,-232,-106,64,122,60,-19,-38
20260,20420,13484,11872,7656,2701,-1005,-2380,-1708,-228,799,842,230,-340,-422,-92,255,305,74,-179,-232,-88,82,128,54,-27,-41
20420,20580,13636,11972,7638,2586,-1130,-2432,-1665,-140,857,834,182,-374,-411,-52,279,288,33,-208,-226,-58,107,130,43,-37,-43
20580,20740,13788,12067,7617,2470,-1252,-2477,-1616,-51,911,822,132,-406,-396,-12,299,267,-9,-232,-214,-26,129,129,29,-46,-43
20740,20900,13932,12158,7592,2355,-1369,-2515,-1562,38,961,803,80,-435,-378,28,315,241,-50,-249,-195,7,147,123,14,-55,-43
20900,21060,14076,12245,7565,2240,-1482,-2546,-1502,125,1004,780,27,-460,-355,67,327,214,-89,-262,-173,39,161,115,-2,-63,-42
21060,21220,14213,12329,7536,2125,-1591,-2571,-1439,214,1041,749,-26,-480,-331,102,333,185,-124,-270,-149,71,171,103,-18,-69,-39
21220,21380,14348,12408,7504,2012,-1695,-2588,-1370,297,1072,715,-78,-497,-303,137,337,154,-156,-272,-123,98,178,89,-34,-74,-37
21380,21540,14479,12484,7472,1900,-1795,-2600,-1298,381,1097,676,-130,-510,-273,171,336,121,-186,-270,-93,125,180,72,-49,-76,-33
21540,21700,14605,12558,7438,1791,-1890,-2609,-1226,464,1121,633,-186,-522,-238,207,331,83,-214,-258,-57,147,172,50,-61,-73,-28
21700,21800,14721,12625,7402,1685,-1974,-2606,-1151,536,1131,586,-233,-524,-202,236,322,47,-237,-247,-27,166,166,32,-72,-72,-25
21800,21900,14796,12669,7379,1617,-2029,-2604,-1102,584,1136,554,-263,-525,-179,253,315,26,-250,-238,-7,177,160,19,-77,-69,-22
21900,22000,14872,12713,7356,1547,-2084,-2602,-1052,632,1142,523,-295,-525,-155,271,306,2,-260,-225,14,185,151,7,-82,-67,-19
22000,22100,14945,12756,7333,1481,-2137,-2599,-1002,679,1146,488,-327,-523,-128,289,295,-23,-270,-210,35,189,137,-7,-83,-60,-16
22100,22200,15023,12810,7314,1407,-2197,-2592,-943,729,1144,450,-355,-518,-103,303,284,-43,-277,-194,59,197,122,-28,-88,-48,-2
22200,22300,15099,12864,7291,1332,-2254,-2584,-887,777,1144,412,-388,-513,-75,316,268,-69,-281,-172,81,198,104,-45,-91,-35,11
22300,22400,15185,12917,7268,1257,-2311,-2577,-829,826,1143,372,-418,-506,-48,328,251,-94,-283,-150,104,198,83,-62,-89,-23,21
22400,22500,15272,12969,7242,1181,-2368,-2567,-770,874,1139,333,-447,-497,-20,338,233,-117,-283,-126,125,195,62,-78,-87,-11,28
22500,22600,15357,13022,7214,1103,-2424,-2556,-711,920,1133,292,-473,-487,7,347,213,-139,-282,-101,145,189,40,-92,-83,0,36
22600,22700,15448,13074,7183,1022,-2479,-2542,-654,964,1128,255,-497,-476,34,353,190,-162,-278,-77,162,185,24,-103,-83,7,41
22700,22800,15535,13122,7151,943,-2532,-2527,-595,1005,1119,216,-519,-461,60,357,168,-182,-273,-53,178,180,8,-113,-80,14,43
22800,22900,15622,13168,7119,866,-2582,-2510,-537,1044,1107,177,-539,-445,86,360,146,-202,-268,-30,193,173,-9,-121,-75,21,44
22900,23000,15709,13213,7086,788,-2633,-2492,-477,1083,1093,137,-557,-427,112,361,124,-220,-260,-7,206,163,-27,-128,-69,28,45
23000,23100,15797,13258,7051,710,-2682,-2472,-416,1121,1077,97,-574,-409,136,360,101,-237,-251,18,218,152,-45,-133,-62,34,45
23100,23200,15880,13302,7016,632,-2729,-2449,-356,1155,1059,57,-589,-389,160,358,77,-252,-239,41,227,141,-61,-137,-55,41,46
23200,23300,15964,13345,6980,555,-2774,-2424,-296,1188,1039,18,-603,-368,185,355,52,-265,-226,63,234,128,-78,-140,-47,47,46
23300,23400,16051,13386,6944,479,-2817,-2400,-236,1221,1020,-24,-618,-345,211,350,25,-278,-209,88,237,110,-93,-139,-37,52,44
23400,23500,16129,13428,6907,402,-2859,-2373,-176,1252,997,-65,-630,-321,235,343,-2,-289,-191,111,239,92,-106,-137,-27,56,43
23500,23600,16215,13468,6869,326,-2900,-2344,-115,1281,972,-106,-638,-296,256,335,-25,-298,-174,133,240,75,-120,-134,-17,61,41
23600,23700,16297,13508,6831,249,-2939,-2312,-54,1306,945,-144,-645,-271,277,326,-49,-305,-157,152,240,58,-133,-132,-7,65,40
23700,23800,16378,13547,6793,174,-2977,-2280,7,1331,916,-185,-651,-244,296,315,-73,-311,-137,171,236,39,-144,-125,3,67,37
23800,23900,16460,13587,6754,99,-3013,-2248,68,1357,887,-227,-658,-215,318,301,-101,-313,-113,190,228,18,-151,-117,13,68,35
23900,24000,16541,13625,6715,23,-3049,-2212,129,1377,854,-266,-659,-187,336,288,-124,-315,-93,206,221,-1,-159,-108,23,70,32
24000,24100,16618,13662,6674,-53,-3081,-2174,188,1394,821,-303,-659,-158,351,273,-146,-315,-72,220,214,-18,-166,-100,33,72,30
24100,24200,16699,13701,6634,-129,-3115,-2136,250,1413,786,-342,-658,-129,366,257,-168,-312,-49,234,203,-38,-171,-90,42,71,27
24200,24300,16777,13738,6593,-201,-3144,-2098,308,1429,750,-382,-656,-96,383,238,-192,-308,-24,244,188,-55,-170,-78,48,69,24
24300,24400,16855,13776,6552,-277,-3174,-2055,370,1443,713,-417,-651,-67,394,220,-212,-302,-2,254,174,-74,-173,-67,56,67,21
24400,24500,16933,13816,6510,-354,-3203,-2012,430,1455,674,-454,-644,-36,405,200,-231,-294,22,262,158,-91,-172,-53,64,63,15
24500,24600,17015,13863,6470,-433,-3235,-1967,496,1467,629,-494,-637,-2,416,178,-250,-282,49,267,135,-111,-165,-33,72,53,3
24600,24700,17096,13910,6429,-515,-3265,-1917,560,1474,583,-530,-625,29,423,156,-266,-269,73,270,113,-130,-158,-11,81,43,-9
24700,24800,17181,13958,6383,-600,-3292,-1866,623,1481,539,-564,-613,60,429,134,-280,-254,96,270,90,-146,-151,7,89,33,-22
24800,24900,17272,14004,6336,-681,-3319,-1816,686,1487,493,-599,-600,92,433,109,-293,-237,120,267,65,-161,-139,27,92,24,-31
24900,25060,17373,14052,6284,-771,-3350,-1762,755,1495,446,-636,-588,123,438,86,-306,-219,143,263,41,-174,-127,45,94,14,-37
25060,25220,17518,14116,6203,-901,-3387,-1679,849,1498,376,-681,-562,169,435,47,-321,-187,177,255,5,-190,-110,66,95,5,-40
25220,25380,17658,14177,6121,-1028,-3417,-1594,939,1493,304,-721,-531,212,429,7,-333,-155,206,242,-29,-201,-91,84,94,-5,-42
25380,25540,17800,14236,6036,-1155,-3445,-1506,1026,1485,232,-757,-498,253,419,-32,-339,-120,232,224,-63,-208,-69,102,90,-15,-44
25540,25700,17943,14293,5951,-1279,-3467,-1417,1110,1471,160,-788,-462,292,406,-69,-341,-84,254,203,-96,-210,-45,116,84,-26,-46
25700,25860,18079,14347,5865,-1398,-3484,-1327,1189,1453,87,-816,-423,330,389,-106,-340,-46,271,177,-126,-206,-20,126,74,-35,-46
25860,26020,18211,14397,5781,-1513,-3498,-1236,1267,1430,12,-840,-379,367,368,-144,-333,-6,283,145,-154,-194,8,132,60,-43,-43
26020,26180,18340,14447,5694,-1629,-3506,-1142,1337,1401,-60,-858,-335,397,344,-177,-323,29,290,115,-178,-183,32,138,48,-51,-42
26180,26340,18467,14495,5610,-1740,-3513,-1048,1407,1368,-135,-873,-285,428,316,-212,-308,69,292,78,-198,-162,57,135,31,-56,-37
26340,26500,18597,14542,5523,-1851,-3515,-951,1472,1329,-207,-881,-236,453,287,-241,-290,104,290,45,-214,-143,81,133,15,-62,-34
26500,26660,18719,14587,5437,-1958,-3513,-855,1533,1287,-281,-886,-182,477,252,-271,-267,140,282,6,-224,-116,101,123,-1,-62,-29
26660,26820,18843,14632,5349,-2065,-3505,-755,1589,1239,-350,-883,-130,494,217,-294,-243,171,271,-28,-233,-92,119,115,-15,-64,-25
26820,26920,18959,14678,5267,-2166,-3495,-657,1638,1184,-417,-872,-74,505,176,-316,-212,202,254,-65,-234,-59,135,97,-33,-60,-15
26920,27020,19036,14716,5211,-2237,-3488,-588,1674,1146,-466,-865,-35,513,149,-328,-190,221,237,-91,-229,-32,144,80,-48,-53,-1
27020,27120,19120,14753,5153,-2310,-3480,-518,1708,1109,-513,-858,4,520,120,-339,-166,237,218,-115,-220,-7,150,62,-61,-46,11
27120,27220,19207,14789,5093,-2384,-3470,-447,1741,1068,-559,-848,42,524,92,-348,-141,252,197,-138,-211,19,155,44,-72,-38,21
27220,27380,19303,14830,5023,-2465,-3459,-368,1776,1024,-607,-835,77,527,69,-353,-121,263,181,-160,-203,44,160,26,-85,-32,34
27380,27540,19442,14877,4919,-2576,-3434,-258,1818,957,-670,-811,132,523,25,-359,-81,281,148,-191,-188,77,163,5,-95,-25,39
27540,27700,19579,14921,4815,-2683,-3406,-148,1853,887,-729,-782,185,516,-19,-361,-40,295,113,-218,-168,107,161,-17,-101,-16,42
27700,27860,19721,14963,4710,-2788,-3373,-39,1883,814,-785,-749,237,505,-63,-360,0,304,76,-239,-144,136,154,-39,-105,-6,46
27860,28020,19855,15002,4604,-2888,-3336,68,1909,739,-838,-713,288,490,-105,-353,41,307,37,-256,-116,160,142,-60,-105,4,47
28020,28180,19988,15039,4500,-2984,-3297,173,1929,663,-887,-673,338,471,-149,-344,82,305,-3,-266,-84,179,124,-78,-100,14,47
28180,28340,20117,15074,4394,-3078,-3252,278,1944,584,-929,-630,383,449,-189,-331,120,300,-39,-270,-54,195,106,-95,-94,24,47
28340,28500,20249,15107,4290,-3168,-3205,381,1952,504,-968,-581,425,423,-224,-314,153,291,-74,-273,-23,207,86,-110,-86,34,46
28500,28660,20376,15139,4187,-3255,-3158,483,1959,423,-1004,-530,467,393,-262,-293,189,276,-111,-267,12,211,60,-120,-73,41,42
28660,28820,20502,15171,4083,-3340,-3105,583,1958,340,-1033,-478,502,361,-293,-271,219,259,-142,-259,42,214,37,-128,-61,48,39
28820,28980,20625,15202,3977,-3425,-3051,684,1957,257,-1063,-422,538,325,-325,-243,249,235,-174,-242,75,208,11,-131,-46,52,35
28980,29140,20754,15234,3869,-3510,-2992,784,1949,173,-1085,-366,566,289,-350,-215,273,211,-201,-226,104,203,-14,-135,-32,57,31
29140,29240,20870,15262,3770,-3584,-2934,875,1935,92,-1100,-306,591,245,-374,-179,296,180,-227,-201,131,188,-38,-130,-16,57,26
29240,29340,20948,15285,3701,-3637,-2895,940,1926,36,-1110,-267,606,219,-386,-158,307,160,-241,-184,149,177,-55,-125,-4,57,20
29340,29440,21029,15314,3633,-3692,-2853,1006,1914,-23,-1119,-223,623,189,-400,-133,317,135,-253,-160,165,159,-74,-115,15,54,5
29440,29540,21113,15343,3560,-3750,-2807,1075,1898,-84,-1123,-180,633,162,-408,-112,323,112,-263,-138,181,142,-95,-105,34,51,-10
29540,29640,21201,15370,3485,-3807,-2761,1143,1883,-144,-1129,-137,645,132,-416,-87,329,86,-271,-112,195,121,-112,-93,49,45,-20
29640,29740,21291,15394,3408,-3861,-2714,1208,1867,-202,-1133,-94,653,102,-421,-62,332,60,-277,-86,206,100,-126,-81,62,42,-29
29740,29840,21382,15415,3329,-3915,-2665,1272,1850,-257,-1134,-54,659,73,-424,-36,334,34,-283,-62,217,83,-138,-72,71,39,-32
29840,30000,21484,15437,3244,-3972,-2613,1341,1832,-317,-1137,-12,667,44,-428,-11,336,8,-286,-38,225,64,-149,-62,80,36,-35
30000,30160,21626,15466,3119,-4050,-2530,1438,1796,-404,-1130,52,668,-3,-427,30,333,-33,-288,1,234,33,-163,-44,91,28,-39
30160,30320,21765,15492,2993,-4124,-2445,1531,1754,-489,-1118,116,665,-49,-422,70,325,-73,-284,40,238,1,-171,-23,99,20,-42
30320,30480,21907,15517,2866,-4195,-2357,1621,1708,-572,-1101,179,659,-94,-413,108,313,-112,-275,79,236,-31,-176,-2,106,10,-46
30480,30640,22042,15538,2745,-4257,-2269,1703,1659,-652,-1079,244,647,-144,-401,149,297,-150,-259,115,224,-63,-171,20,106,1,-46
30640,30800,22180,15558,2623,-4319,-2179,1784,1603,-730,-1050,305,631,-188,-385,185,277,-183,-240,149,212,-93,-166,41,105,-11,-46
30800,30960,22310,15577,2501,-4376,-2084,1859,1544,-803,-1018,363,611,-230,-365,217,255,-213,-218,179,195,-120,-158,60,103,-20,-47
30960,31120,22439,15593,2383,-4428,-1992,1930,1482,-874,-980,422,585,-275,-342,250,229,-242,-191,204,171,-144,-141,78,94,-30,-44
31120,31280,22567,15610,2262,-4480,-1896,1999,1415,-942,-938,477,557,-313,-317,276,200,-265,-162,228,147,-165,-125,95,85,-39,-41
31280,31440,22692,15626,2147,-4526,-1802,2062,1346,-1006,-891,530,522,-352,-287,304,169,-286,-131,245,118,-180,-102,106,71,-45,-37
31440,31600,22818,15641,2029,-4571,-1704,2123,1274,-1068,-841,582,487,-389,-254,326,134,-301,-94,259,86,-192,-79,115,58,-49,-33
31600,31760,22946,15657,1909,-4615,-1602,2181,1197,-1126,-787,628,448,-418,-221,344,101,-312,-60,269,55,-202,-55,123,44,-53,-29
31760,31920,23073,15687,1787,-4663,-1496,2241,1113,-1185,-724,678,399,-451,-179,362,61,-317,-18,267,13,-199,-16,122,12,-53,-5
31920,32080,23210,15716,1653,-4712,-1380,2302,1022,-1242,-657,719,351,-474,-141,369,24,-316,22,263,-29,-196,23,121,-18,-54,17
32080,32240,23350,15735,1519,-4752,-1266,2353,934,-1292,-592,758,302,-496,-97,374,-18,-309,63,252,-67,-187,54,116,-39,-52,28
32240,32400,23495,15748,1384,-4789,-1152,2400,845,-1336,-526,789,252,-510,-55,374,-58,-300,102,241,-102,-177,81,110,-55,-49,33
32400,32560,23639,15759,1249,-4822,-1037,2443,754,-1376,-459,816,200,-520,-13,369,-97,-285,139,224,-134,-163,106,100,-71,-44,38
32560,32720,23780,15768,1115,-4851,-920,2482,662,-1412,-390,838,149,-526,29,359,-134,-266,173,202,-164,-144,129,87,-84,-37,41
32720,32880,23918,15774,985,-4875,-807,2514,569,-1442,-319,857,94,-529,74,346,-172,-242,204,174,-189,-119,146,69,-93,-28,43
32880,33040,24052,15778,857,-4895,-693,2541,476,-1465,-246,869,39,-525,114,329,-203,-217,231,145,-210,-93,160,49,-100,-18,44
33040,33200,24182,15781,728,-4911,-578,2561,382,-1482,-173,875,-14,-518,153,309,-232,-188,252,115,-226,-66,171,31,-107,-8,47
33200,33360,24314,15784,602,-4925,-465,2580,287,-1497,-98,880,-69,-508,193,285,-259,-154,270,79,-236,-34,175,8,-106,2,46
33360,33520,24446,15785,478,-4934,-352,2591,192,-1504,-25,876,-122,-493,227,260,-281,-123,283,46,-242,-5,178,-12,-107,13,46
33520,33680,24569,15785,358,-4940,-243,2598,98,-1505,49,869,-176,-474,264,230,-302,-87,291,10,-242,25,172,-32,-101,22,43
33680,33840,24696,15785,236,-4944,-130,2602,2,-1505,123,859,-229,-451,297,197,-317,-49,292,-27,-236,56,165,-51,-94,29,40
33840,34000,24814,15785,118,-4944,-22,2600,-91,-1497,197,840,-281,-423,328,162,-330,-12,291,-61,-225,82,151,-67,-83,35,35
34000,34160,24937,15784,-3,-4943,90,2593,-185,-1482,269,818,-328,-393,352,128,-337,23,286,-93,-213,108,138,-83,-73,42,32
34160,34320,25066,15798,-130,-4946,208,2587,-289,-1463,351,789,-382,-356,378,87,-339,64,268,-131,-185,135,104,-99,-44,49,8
34320,34480,25200,15810,-267,-4944,334,2572,-394,-1439,428,756,-430,-319,396,48,-333,103,247,-163,-156,159,73,-114,-15,56,-13
34480,34640,25341,15811,-402,-4937,455,2555,-494,-1411,501,720,-473,-278,410,6,-324,140,223,-192,-124,177,43,-122,7,57,-24
34640,34800,25486,15806,-538,-4925,576,2534,-590,-1380,568,682,-509,-236,419,-35,-310,176,196,-218,-93,192,17,-128,23,57,-29
34800,34960,25624,15799,-672,-4909,695,2507,-685,-1344,633,640,-542,-192,423,-75,-292,207,166,-238,-60,201,-11,-128,39,54,-34
34960,35120,25763,15790,-803,-4889,810,2476,-776,-1302,694,593,-570,-148,422,-113,-272,235,134,-255,-26,206,-38,-125,55,49,-37
35120,35280,25898,15780,-936,-4866,926,2440,-865,-1258,751,545,-594,-103,419,-149,-247,259,99,-265,9,204,-64,-119,70,44,-42
35280,35440,26033,15768,-1063,-4839,1037,2399,-950,-1209,804,494,-616,-57,412,-185,-219,279,63,-269,43,198,-89,-109,83,36,-44
35440,35600,26166,15754,-1188,-4809,1145,2357,-1033,-1157,856,440,-634,-9,401,-218,-189,295,24,-268,77,184,-111,-92,92,26,-46
35600,35760,26294,15740,-1311,-4777,1251,2308,-1111,-1100,900,384,-645,36,386,-246,-159,306,-11,-263,108,171,-131,-78,100,17,-46
35760,35920,26422,15725,-1429,-4742,1352,2258,-1185,-1041,942,326,-654,84,368,-276,-124,313,-49,-252,136,150,-145,-58,103,7,-45
35920,36080,26545,15710,-1551,-4704,1456,2203,-1259,-979,980,268,-659,128,347,-299,-89,314,-84,-236,162,128,-158,-39,106,-2,-45
36080,36240,26671,15694,-1669,-4665,1555,2145,-1328,-913,1013,207,-658,173,323,-320,-54,312,-117,-218,185,103,-166,-19,105,-12,-43
36240,36340,26788,15679,-1776,-4624,1643,2086,-1386,-846,1037,146,-651,216,292,-339,-15,305,-150,-194,202,76,-169,1,99,-20,-39
36340,36440,26866,15670,-1848,-4599,1702,2047,-1426,-801,1055,105,-647,244,273,-348,10,297,-170,-176,212,58,-168,13,94,-24,-36
36440,36540,26940,15663,-1924,-4572,1763,2005,-1465,-754,1069,64,-640,270,253,-356,33,289,-188,-158,219,38,-166,28,86,-31,-29
36540,36640,27019,15663,-2002,-4544,1828,1959,-1508,-702,1085,17,-631,298,230,-362,59,276,-206,-132,223,11,-158,46,72,-39,-14
36640,36740,27104,15659,-2084,-4516,1895,1912,-1551,-649,1099,-28,-620,325,205,-367,84,261,-222,-106,225,-15,-149,64,58,-46,-2
36740,36840,27193,15653,-2167,-4485,1961,1864,-1591,-595,1111,-73,-608,350,180,-368,108,243,-237,-79,225,-40,-137,79,43,-52,9
36840,36940,27283,15645,-2253,-4450,2028,1812,-1629,-542,1120,-116,-595,372,155,-367,132,224,-249,-53,224,-63,-128,94,31,-58,19
36940,37040,27369,15631,-2333,-4415,2089,1763,-1663,-489,1126,-157,-578,394,128,-365,156,205,-261,-28,222,-83,-117,103,21,-59,22
37040,37140,27461,15617,-2417,-4378,2154,1711,-1700,-436,1132,-197,-561,411,102,-360,178,184,-272,-2,220,-103,-107,112,12,-59,24
37140,37240,27551,15602,-2498,-4339,2213,1658,-1730,-382,1133,-237,-541,428,76,-355,200,164,-280,22,215,-121,-96,120,2,-60,27
37240,37400,27647,15586,-2588,-4297,2280,1601,-1765,-325,1137,-279,-523,446,50,-349,219,142,-286,47,208,-139,-83,127,-8,-60,31
37400,37560,27794,15559,-2717,-4230,2373,1511,-1809,-238,1132,-340,-488,468,7,-333,249,105,-291,86,193,-164,-61,136,-25,-59,36
37560,37720,27931,15531,-2842,-4162,2462,1420,-1848,-148,1123,-402,-448,488,-39,-314,276,64,-289,124,170,-184,-33,136,-42,-53,39
37720,37880,28071,15502,-2966,-4089,2546,1325,-1880,-60,1108,-458,-406,502,-81,-292,298,24,-283,158,146,-200,-7,137,-57,-48,44
37880,38040,28205,15471,-3085,-4016,2626,1230,-1907,28,1087,-513,-360,512,-125,-266,316,-15,-272,188,117,-210,20,130,-71,-39,46
38040,38200,28342,15440,-3203,-3940,2702,1132,-1928,116,1062,-564,-313,519,-165,-238,330,-53,-257,215,88,-217,46,122,-83,-31,47
38200,38360,28473,15408,-3318,-3863,2774,1034,-1945,203,1033,-614,-263,521,-205,-207,339,-92,-235,237,54,-216,70,110,-92,-22,47
38360,38520,28599,15377,-3428,-3786,2840,935,-1955,288,997,-658,-211,519,-242,-174,344,-127,-213,254,22,-211,92,94,-97,-12,45
38520,38680,28730,15346,-3538,-3705,2904,835,-1961,371,958,-699,-158,514,-276,-141,344,-161,-187,267,-9,-202,112,78,-101,-3,44
38680,38840,28857,15313,-3647,-3624,2965,734,-1963,454,916,-736,-105,504,-308,-106,341,-191,-158,275,-41,-188,129,59,-102,6,42
38840,39000,28976,15287,-3755,-3543,3023,631,-1959,536,867,-770,-47,488,-340,-67,334,-220,-125,274,-74,-166,141,35,-96,18,32
39000,39160,29105,15269,-3872,-3457,3083,521,-1949,622,809,-801,13,469,-367,-29,320,-244,-87,269,-107,-135,151,2,-83,37,9
39160,39320,29246,15242,-3993,-3366,3144,407,-1939,709,752,-830,72,447,-390,11,299,-265,-45,255,-139,-100,156,-30,-67,50,-8
39320,39480,29390,15207,-4112,-3271,3200,295,-1924,788,694,-851,127,420,-407,50,275,-282,-4,239,-167,-68,158,-55,-54,58,-17
39480,39640,29529,15167,-4225,-3174,3248,186,-1902,861,635,-865,179,390,-419,88,249,-296,34,222,-189,-38,157,-74,-43,62,-22
39640,39800,29673,15126,-4338,-3075,3293,77,-1877,932,573,-876,228,357,-427,124,219,-304,73,201,-208,-7,153,-93,-31,65,-27
39800,39960,29814,15083,-4448,-2975,3336,-33,-1849,1001,509,-882,277,321,-430,159,186,-308,110,174,-223,26,142,-109,-16,65,-31
39960,40120,29951,15039,-4553,-2874,3372,-140,-1815,1064,443,-883,324,283,-431,194,150,-307,146,143,-231,57,128,-121,0,63,-35
40120,40280,30083,14994,-4657,-2771,3403,-247,-1775,1123,375,-878,368,243,-427,223,114,-301,177,110,-235,88,110,-132,17,60,-40
40280,40440,30218,14949,-4757,-2668,3431,-353,-1732,1179,305,-870,411,200,-419,252,75,-291,206,74,-233,117,89,-137,33,54,-43
40440,40600,30346,14903,-4852,-2566,3453,-456,-1684,1230,233,-855,452,155,-408,278,36,-276,232,37,-225,142,64,-138,48,46,-45
40600,40760,30470,14858,-4944,-2464,3469,-556,-1631,1274,161,-835,489,108,-392,301,-4,-258,252,1,-214,162,40,-136,61,38,-46
40760,40920,30594,14812,-5036,-2360,3484,-657,-1574,1317,86,-811,523,61,-373,320,-43,-235,269,-36,-197,181,14,-130,73,29,-46
40920,41020,30704,14769,-5115,-2263,3488,-746,-1513,1345,16,-778,549,13,-348,335,-81,-210,281,-70,-177,193,-10,-121,81,20,-45
41020,41120,30785,14741,-5170,-2198,3493,-808,-1473,1367,-30,-759,567,-18,-332,344,-105,-192,285,-93,-161,199,-27,-114,85,14,-43
41120,41220,30860,14712,-5224,-2132,3496,-868,-1432,1386,-76,-737,582,-48,-315,351,-128,-174,288,-113,-145,203,-42,-105,89,8,-42
41220,41320,30933,14689,-5280,-2067,3498,-928,-1388,1401,-126,-710,597,-81,-294,358,-152,-154,288,-134,-126,203,-60,-90,90,-3,-35
41320,41420,31013,14668,-5343,-1994,3502,-997,-1338,1419,-177,-682,611,-112,-275,360,-173,-131,287,-156,-102,203,-81,-72,91,-17,-21
41420,41520,31093,14645,-5404,-1924,3501,-1059,-1289,1433,-228,-651,624,-145,-252,362,-195,-106,281,-175,-78,197,-97,-52,88,-31,-9
41520,41620,31177,14620,-5464,-1852,3499,-1122,-1238,1445,-279,-619,634,-178,-228,363,-216,-82,274,-191,-52,188,-113,-32,84,-42,2
41620,41720,31268,14590,-5527,-1775,3497,-1189,-1185,1457,-328,-587,642,-206,-205,359,-233,-57,265,-208,-27,181,-129,-13,80,-53,12
41720,41820,31354,14556,-5587,-1699,3492,-1251,-1134,1466,-375,-556,648,-233,-180,354,-251,-31,255,-223,-4,174,-140,1,77,-58,15
41820,41920,31444,14520,-5644,-1623,3486,-1310,-1083,1474,-420,-524,652,-261,-154,348,-268,-5,243,-236,19,165,-150,14,74,-61,18
41920,42080,31538,14482,-5705,-1541,3478,-1375,-1027,1482,-468,-491,657,-288,-130,341,-283,20,231,-248,40,155,-158,28,69,-65,21
42080,42240,31682,14423,-5796,-1416,3462,-1468,-941,1487,-536,-437,656,-326,-88,325,-302,59,208,-262,75,136,-169,49,61,-70,26
42240,42400,31819,14363,-5879,-1295,3441,-1556,-853,1485,-602,-378,651,-363,-45,306,-319,98,180,-270,109,111,-173,69,48,-70,30
42400,42560,31957,14303,-5961,-1173,3415,-1640,-764,1478,-664,-320,640,-395,-3,283,-331,134,151,-273,139,87,-175,87,36,-71,34
42560,42720,32097,14240,-6044,-1048,3388,-1725,-672,1470,-725,-260,629,-425,39,257,-337,170,115,-270,167,57,-171,104,20,-70,38
42720,42880,32230,14179,-6120,-928,3357,-1803,-580,1454,-781,-198,610,-451,82,228,-341,202,81,-262,191,27,-162,117,5,-65,40
42880,43040,32365,14116,-6198,-804,3323,-1881,-486,1435,-837,-136,590,-473,122,197,-338,231,43,-249,212,-3,-150,127,-11,-60,43
43040,43200,32494,14055,-6269,-685,3285,-1952,-393,1410,-886,-71,564,-494,165,162,-333,257,6,-230,225,-33,-132,132,-26,-52,44
43200,43360,32625,13992,-6342,-561,3244,-2023,-297,1382,-933,-8,535,-508,201,128,-322,278,-31,-209,236,-62,-113,137,-41,-44,45
43360,43460,32743,13935,-6405,-450,3200,-2082,-207,1347,-970,54,499,-516,239,89,-306,296,-67,-182,240,-89,-91,135,-51,-36,43
43460,43560,32821,13898,-6446,-377,3170,-2119,-147,1323,-993,94,476,-520,261,65,-296,305,-89,-165,241,-104,-77,133,-57,-30,42
43560,43660,32902,13861,-6490,-302,3140,-2158,-86,1297,-1016,135,452,-524,283,41,-283,312,-111,-145,239,-119,-61,128,-64,-22,40
43660,43760,32980,13829,-6541,-219,3108,-2200,-18,1266,-1040,181,426,-525,302,16,-267,315,-136,-121,234,-137,-37,117,-73,-6,28
43760,43860,33059,13800,-6587,-143,3073,-2235,47,1232,-1059,226,394,-525,325,-11,-249,318,-156,-95,224,-150,-14,103,-77,10,15
43860,43960,33149,13762,-6637,-58,3037,-2274,115,1199,-1079,269,364,-523,342,-36,-230,317,-177,-68,213,-163,10,90,-83,25,6
43960,44060,33241,13723,-6686,27,2998,-2312,183,1163,-1096,310,335,-518,357,-60,-210,314,-196,-42,201,-175,33,77,-86,38,-4
44060,44220,33342,13677,-6738,119,2957,-2352,255,1128,-1116,354,305,-515,373,-84,-189,310,-213,-15,187,-184,54,63,-88,48,-11
44220,44380,33484,13604,-6804,250,2889,-2399,354,1069,-1133,412,256,-499,391,-122,-153,301,-239,24,168,-195,80,47,-89,56,-15
44380,44540,33629,13530,-6867,379,2819,-2441,452,1007,-1144,467,205,-480,406,-159,-116,288,-259,61,143,-201,104,29,-88,64,-20
44540,44700,33770,13456,-6925,505,2747,-2478,546,943,-1151,521,153,-458,418,-195,-76,268,-274,99,114,-200,125,8,-82,69,-24
44700,44860,33908,13380,-6982,632,2671,-2511,641,874,-1152,569,102,-433,424,-225,-38,246,-285,133,85,-197,145,-13,-74,73,-29
44860,45020,34044,13304,-7035,755,2594,-2537,731,805,-1149,617,49,-405,428,-254,2,219,-289,165,51,-187,159,-33,-65,75,-34
45020,45180,34175,13230,-7082,873,2514,-2558,818,733,-1140,659,-4,-372,427,-281,40,192,-289,192,18,-173,169,-53,-53,76,-37
45180,45340,34302,13157,-7126,987,2435,-2573,900,658,-1123,697,-58,-338,423,-303,76,162,-285,216,-13,-156,175,-71,-40,74,-40
45340,45500,34429,13083,-7170,1103,2352,-2587,983,582,-1106,734,-111,-301,415,-322,113,127,-274,236,-48,-134,177,-87,-25,70,-43
45500,45660,34553,13010,-7210,1215,2268,-2595,1061,505,-1083,764,-163,-261,403,-339,147,93,-261,250,-79,-109,174,-102,-10,65,-45
45660,45760,34662,12943,-7244,1316,2188,-2594,1128,429,-1051,786,-212,-217,385,-351,181,57,-243,259,-107,-83,166,-112,5,58,-45
45760,45860,34740,12899,-7267,1383,2134,-2594,1173,379,-1031,800,-243,-190,374,-357,200,36,-231,264,-124,-67,160,-117,13,53,-46
45860,45960,34813,12854,-7291,1451,2080,-2593,1219,329,-1010,815,-275,-161,360,-362,219,12,-215,265,-140,-48,151,-120,22,47,-45
45960,46060,34889,12811,-7315,1519,2024,-2590,1263,277,-986,826,-306,-133,346,-365,236,-11,-199,266,-155,-30,142,-123,31,40,-43
46060,46160,34967,12774,-7346,1597,1962,-2589,1314,218,-958,839,-338,-101,329,-365,253,-37,-176,262,-172,-3,125,-124,45,24,-31
46160,46260,35043,12736,-7375,1668,1902,-2581,1358,159,-925,846,-372,-67,310,-365,269,-63,-154,255,-185,21,104,-119,57,5,-19
46260,46360,35130,12689,-7405,1748,1836,-2576,1408,99,-896,855,-402,-35,289,-361,282,-88,-129,245,-198,48,84,-116,69,-10,-10
46360,46460,35213,12644,-7433,1825,1769,-2565,1452,39,-861,858,-431,-4,268,-356,293,-111,-105,234,-208,71,63,-110,78,-26,0
46460,46560,35306,12594,-7458,1901,1702,-2554,1495,-20,-826,861,-459,29,245,-349,303,-135,-79,221,-215,93,41,-103,86,-39,8
46560,46660,35398,12538,-7481,1979,1633,-2542,1537,-76,-794,862,-482,58,222,-339,311,-158,-53,209,-224,113,26,-100,91,-45,10
46660,46760,35488,12483,-7502,2054,1565,-2527,1575,-131,-759,860,-504,87,198,-329,318,-180,-29,196,-229,130,9,-94,95,-51,13
46760,46860,35577,12428,-7520,2127,1497,-2509,1610,-185,-722,856,-524,116,173,-316,324,-200,-4,182,-233,147,-7,-88,99,-57,16
46860,46960,35667,12371,-7539,2201,1426,-2491,1647,-240,-685,851,-543,144,149,-303,326,-219,21,165,-234,163,-24,-80,101,-63,19
46960,47060,35753,12316,-7554,2270,1359,-2470,1678,-293,-646,844,-562,173,122,-288,329,-237,46,147,-232,175,-41,-69,100,-67,22
47060,47160,35845,12259,-7570,2341,1289,-2448,1709,-346,-608,836,-578,200,96,-272,328,-254,71,128,-230,188,-57,-60,100,-71,25
47160,47260,35927,12202,-7584,2409,1219,-2424,1737,-398,-567,824,-592,226,71,-255,326,-268,93,109,-225,198,-73,-49,98,-75,28
47260,47360,36014,12145,-7597,2478,1149,-2399,1765,-451,-527,814,-606,252,44,-237,322,-280,117,87,-217,206,-89,-38,95,-78,31
47360,47460,36097,12090,-7607,2541,1081,-2372,1789,-501,-485,799,-618,278,17,-218,319,-292,139,66,-207,211,-103,-25,90,-79,33
47460,47560,36186,12033,-7619,2609,1010,-2344,1813,-551,-443,784,-629,301,-8,-199,311,-301,160,44,-197,217,-117,-12,85,-82,37
47560,47660,36265,11978,-7627,2670,942,-2314,1833,-599,-400,767,-637,325,-35,-179,303,-309,180,23,-185,219,-128,0,79,-82,38
47660,47760,36346,11923,-7636,2732,873,-2283,1852,-648,-356,748,-645,348,-61,-158,294,-315,199,0,-171,219,-140,13,72,-81,40
47760,47860,36429,11867,-7645,2795,803,-2251,1871,-695,-312,729,-651,369,-85,-137,283,-318,216,-22,-156,218,-150,25,66,-81,42
47860,47960,36511,11813,-7652,2856,734,-2217,1888,-743,-267,708,-656,390,-111,-114,270,-320,232,-45,-139,214,-158,37,57,-79,44
47960,48060,36586,11761,-7658,2911,668,-2182,1899,-785,-222,683,-657,410,-138,-91,258,-322,246,-64,-123,209,-163,48,49,-76,44
48060,48160,36661,11707,-7664,2970,599,-2146,1911,-830,-176,658,-658,428,-163,-68,243,-320,259,-85,-104,202,-168,58,40,-73,45
48160,48260,36743,11653,-7670,3028,530,-2109,1923,-874,-130,633,-657,445,-188,-44,227,-317,270,-106,-85,193,-172,68,31,-70,46
48260,48360,36821,11599,-7675,3086,460,-2071,1932,-917,-83,605,-655,461,-211,-21,210,-312,280,-125,-66,183,-174,78,22,-66,47
48360,48460,36894,11550,-7685,3146,388,-2029,1939,-960,-32,572,-649,477,-237,5,191,-306,288,-145,-43,167,-171,88,7,-54,42
48460,48560,36980,11500,-7699,3214,308,-1984,1950,-1010,23,538,-644,492,-262,32,167,-293,293,-167,-13,145,-167,99,-11,-36,32
48560,48660,37062,11451,-7710,3278,231,-1937,1953,-1054,78,499,-633,505,-288,60,145,-281,295,-185,13,121,-157,107,-30,-19,21
48660,48760,37149,11396,-7720,3344,149,-1886,1955,-1098,133,461,-621,515,-309,85,121,-266,296,-202,40,98,-148,114,-47,-1,11
48760,48860,37244,11335,-7728,3412,65,-1834,1958,-1142,188,423,-610,524,-329,111,95,-247,293,-218,67,73,-137,119,-62,14,3
48860,48960,37340,11273,-7734,3478,-18,-1781,1957,-1183,242,383,-595,530,-348,136,69,-227,288,-231,93,46,-123,122,-76,29,-5
48960,49120,37444,11201,-7736,3547,-106,-1725,1957,-1226,295,345,-581,536,-366,160,44,-209,284,-244,116,26,-114,125,-85,36,-8
49120,49280,37595,11093,-7734,3643,-235,-1637,1947,-1280,372,283,-551,536,-389,198,1,-175,273,-260,149,-6,-98,127,-96,47,-12
49280,49440,37749,10984,-7729,3736,-363,-1547,1933,-1331,448,220,-518,532,-407,233,-41,-138,257,-271,180,-40,-77,124,-105,56,-16
49440,49600,37896,10875,-7720,3823,-489,-1454,1912,-1375,520,156,-481,524,-423,265,-83,-100,235,-274,206,-73,-52,117,-111,66,-22
49600,49760,38043,10767,-7708,3906,-612,-1359,1885,-1414,590,91,-441,512,-434,293,-122,-60,210,-273,227,-105,-27,106,-114,75,-28
49760,50000,38197,10654,-7694,3991,-741,-1258,1856,-1454,664,22,-400,501,-445,319,-159,-21,181,-266,243,-134,1,91,-114,82,-33
50000,50240,38398,10499,-7666,4096,-913,-1112,1798,-1491,758,-77,-330,471,-449,350,-209,38,133,-246,256,-170,40,66,-108,88,-40
50240,50480,38589,10349,-7635,4191,-1075,-967,1731,-1515,842,-175,-254,431,-444,374,-254,94,82,-215,256,-196,76,36,-96,90,-46
50480,50720,38774,10205,-7602,4278,-1232,-818,1656,-1529,919,-270,-176,384,-431,388,-292,144,29,-177,245,-213,107,9,-80,87,-49
50720,50960,38950,10069,-7575,4367,-1388,-668,1571,-1531,988,-367,-87,326,-408,396,-323,193,-26,-129,218,-214,132,-26,-50,71,-46
50960,51200,39149,9935,-7555,4468,-1561,-497,1467,-1520,1054,-470,11,255,-371,391,-345,238,-87,-66,171,-198,151,-71,2,29,-23
51200,51440,39368,9775,-7520,4565,-1740,-317,1353,-1500,1112,-565,104,185,-326,370,-349,271,-145,1,116,-171,160,-106,47,-9,-3
51440,51680,39595,9601,-7468,4645,-1905,-142,1235,-1466,1152,-644,190,112,-273,339,-344,295,-194,63,62,-142,161,-130,77,-32,7
51680,51920,39812,9427,-7406,4709,-2056,25,1113,-1420,1175,-710,269,38,-214,300,-330,310,-235,119,9,-109,153,-142,98,-48,14
51920,52320,40045,9238,-7335,4775,-2217,206,981,-1369,1200,-779,350,-34,-156,260,-310,314,-266,169,-46,-67,136,-148,115,-65,22
52320,52720,40367,8965,-7213,4837,-2421,461,766,-1253,1191,-849,461,-153,-49,174,-254,298,-293,233,-127,8,89,-134,127,-85,36
52720,53120,40663,8710,-7088,4878,-2598,699,551,-1117,1152,-891,552,-263,61,79,-184,259,-292,266,-187,76,30,-100,121,-96,47
53120,53520,40944,8476,-6979,4923,-2773,942,316,-950,1080,-907,627,-368,172,-26,-93,192,-256,270,-227,141,-41,-39,79,-75,42
53520,53920,41277,8213,-6856,4969,-2962,1213,42,-738,964,-887,679,-460,280,-137,15,93,-180,230,-232,190,-122,54,-7,-13,11
53920,54320,41658,7893,-6682,4974,-3124,1467,-226,-521,830,-838,694,-514,357,-230,121,-16,-84,164,-208,209,-173,119,-65,27,-6
54320,54960,42049,7549,-6476,4949,-3263,1708,-492,-296,682,-770,689,-551,417,-307,212,-115,13,85,-161,199,-195,158,-106,55,-18
54960,55600,42563,7080,-6166,4857,-3386,1984,-836,33,424,-606,612,-540,456,-382,318,-246,155,-53,-48,128,-169,168,-139,90,-41
55600,56240,43039,6660,-5888,4774,-3503,2261,-1201,411,94,-356,448,-451,423,-392,363,-326,269,-194,108,-26,-37,72,-77,59,-30
56240,57240,43724,6059,-5468,4590,-3559,2516,-1580,829,-293,-41,218,-292,313,-315,313,-310,298,-272,230,-178,123,-73,36,-14,3
57240,58240,44564,5259,-4826,4186,-3417,2608,-1844,1192,-684,328,-106,-18,81,-118,149,-183,218,-247,260,-253,223,-178,127,-76,33
58240,59240,45264,4608,-4290,3813,-3232,2608,-2002,1461,-1017,680,-447,299,-209,155,-116,80,-43,6,27,-50,62,-61,50,-34,15
59240,60000,46239,3672,-3464,3147,-2750,2310,-1865,1450,-1090,801,-587,444,-358,313,-291,278,-263,241,-209,171,-130,91,-57,31,-12
""".strip()

CERT_P17_397 = """
p17_397,397,1000,16,16,50000,3000|508,172,101,67,42,27,18,12,11,10,9,7,6,4,3,2
1191,1203,13597,11687,6946,1917,-1068,-1415,-340,494,402,-132,-362,-127,166,181,4,-98,-59
1203,1215,13828,11832,6919,1774,-1191,-1431,-284,528,372,-178,-364,-91,190,169,-18,-105,-54
1215,1227,14048,11969,6886,1627,-1310,-1439,-224,559,340,-220,-360,-52,211,153,-40,-108,-48
1227,1239,14266,12101,6847,1478,-1426,-1441,-162,586,305,-259,-349,-11,228,135,-60,-109,-42
1239,1247,14459,12216,6802,1336,-1525,-1428,-96,608,265,-294,-331,29,239,113,-79,-106,-35
1247,1255,14602,12303,6772,1233,-1599,-1423,-52,622,237,-317,-317,57,244,97,-89,-103,-31
1255,1263,14753,12401,6742,1124,-1677,-1415,-6,633,206,-340,-300,86,246,76,-102,-94,-18
1263,1271,14905,12501,6710,1012,-1752,-1403,39,639,174,-360,-282,114,247,54,-114,-84,-3
1271,1279,15061,12600,6675,900,-1827,-1390,86,645,141,-378,-261,142,243,31,-122,-72,10
1279,1287,15220,12698,6637,786,-1900,-1374,132,648,106,-394,-237,168,237,8,-128,-58,21
1287,1295,15384,12795,6597,671,-1971,-1355,178,650,70,-408,-212,193,229,-15,-131,-44,31
1295,1303,15547,12893,6553,554,-2038,-1332,222,647,36,-419,-186,215,220,-37,-134,-30,41
1303,1311,15718,12991,6507,436,-2103,-1308,265,642,2,-427,-160,237,208,-59,-135,-16,51
1311,1319,15879,13081,6457,321,-2162,-1279,309,637,-32,-432,-131,255,193,-80,-134,-2,57
1319,1327,16028,13157,6401,210,-2211,-1243,356,631,-64,-434,-100,271,175,-101,-134,9,61
1327,1335,16171,13229,6343,100,-2257,-1204,402,624,-96,-432,-68,284,155,-121,-131,20,63
1335,1343,16315,13301,6285,-11,-2302,-1164,446,614,-128,-429,-36,294,133,-139,-125,32,65
1343,1351,16458,13368,6223,-119,-2340,-1119,489,603,-157,-423,-5,303,112,-156,-119,43,66
1351,1359,16597,13435,6160,-228,-2376,-1074,530,589,-185,-415,25,310,90,-170,-112,54,67
1359,1367,16738,13500,6096,-336,-2411,-1028,570,574,-214,-404,57,313,66,-183,-102,63,66
1367,1375,16877,13564,6031,-442,-2443,-980,610,557,-241,-391,88,314,42,-193,-91,71,64
1375,1383,17016,13628,5964,-550,-2472,-930,646,539,-266,-377,117,314,18,-202,-80,79,62
1383,1391,17153,13689,5897,-655,-2499,-879,684,519,-292,-360,148,309,-7,-208,-68,85,59
1391,1399,17290,13751,5828,-761,-2524,-828,718,497,-316,-341,176,303,-31,-211,-55,90,56
1399,1404,17413,13804,5761,-856,-2537,-773,747,471,-338,-322,202,294,-55,-214,-41,95,52
1404,1409,17499,13842,5717,-921,-2551,-740,769,456,-353,-307,219,286,-70,-212,-32,96,50
1409,1414,17580,13879,5672,-985,-2561,-704,787,440,-364,-293,234,280,-85,-213,-24,97,47
1414,1419,17668,13917,5627,-1051,-2574,-670,807,423,-378,-277,251,270,-99,-210,-15,98,44
1419,1424,17754,13955,5581,-1117,-2583,-635,823,407,-388,-262,265,263,-113,-209,-6,99,41
1424,1429,17837,13993,5536,-1182,-2593,-599,842,389,-401,-244,280,250,-127,-204,3,97,38
1429,1434,17923,14039,5488,-1252,-2602,-561,858,369,-410,-227,294,240,-141,-199,15,96,28
1434,1439,18015,14084,5440,-1322,-2611,-523,873,349,-420,-209,308,229,-155,-193,26,93,18
1439,1444,18107,14129,5392,-1392,-2619,-484,889,328,-429,-189,322,216,-168,-185,37,89,9
1444,1449,18199,14173,5342,-1462,-2625,-445,903,306,-438,-169,334,202,-181,-176,48,84,0
1449,1454,18291,14217,5291,-1531,-2631,-405,916,284,-445,-149,346,187,-192,-166,57,79,-8
1454,1459,18388,14260,5239,-1600,-2636,-365,929,262,-451,-128,357,171,-203,-156,67,73,-17
1459,1464,18483,14303,5186,-1668,-2638,-325,941,239,-457,-106,366,155,-212,-145,75,67,-25
1464,1469,18576,14342,5132,-1734,-2637,-284,952,216,-463,-85,373,138,-221,-134,84,61,-31
1469,1474,18653,14369,5078,-1791,-2627,-239,961,193,-468,-66,377,118,-230,-122,94,58,-35
1474,1479,18732,14397,5023,-1848,-2615,-195,969,169,-472,-47,379,99,-238,-109,103,54,-39
1479,1484,18812,14424,4967,-1905,-2603,-151,976,146,-475,-28,381,80,-245,-96,111,50,-43
1484,1489,18892,14451,4911,-1961,-2590,-107,982,122,-478,-9,382,60,-250,-82,119,45,-46
1489,1494,18973,14477,4855,-2017,-2576,-62,986,97,-479,9,382,41,-256,-67,126,39,-49
1494,1499,19055,14504,4798,-2073,-2562,-18,990,73,-480,28,381,22,-259,-53,132,33,-52
1499,1504,19136,14529,4740,-2128,-2546,25,993,49,-480,48,379,2,-261,-39,138,27,-55
1504,1509,19218,14555,4683,-2183,-2531,69,996,24,-480,68,375,-18,-261,-24,141,20,-57
1509,1514,19300,14580,4624,-2237,-2514,112,998,-1,-478,89,371,-38,-261,-9,144,14,-59
1514,1519,19382,14605,4565,-2290,-2496,155,998,-25,-475,107,367,-56,-260,6,147,7,-62
1519,1524,19464,14630,4505,-2345,-2477,198,996,-48,-471,125,362,-75,-259,20,149,0,-63
1524,1529,19545,14653,4446,-2397,-2457,241,996,-74,-467,145,354,-95,-255,35,149,-6,-63
1529,1534,19629,14678,4385,-2450,-2438,283,993,-97,-462,164,347,-113,-251,49,148,-13,-65
1534,1539,19708,14700,4325,-2501,-2414,325,989,-120,-456,181,338,-130,-247,63,149,-20,-65
1539,1544,19795,14725,4263,-2555,-2395,368,986,-145,-449,201,328,-148,-240,76,146,-27,-65
1544,1549,19877,14748,4202,-2606,-2371,409,980,-168,-442,217,318,-165,-235,89,144,-34,-65
1549,1554,19960,14770,4141,-2657,-2346,450,974,-191,-434,234,307,-181,-227,102,141,-40,-64
1554,1559,20044,14795,4078,-2710,-2324,492,968,-214,-424,251,295,-197,-219,113,136,-46,-63
1559,1564,20124,14817,4015,-2759,-2297,532,959,-236,-414,266,283,-212,-211,125,133,-51,-62
1564,1569,20209,14839,3953,-2809,-2271,573,951,-258,-403,283,269,-227,-200,136,128,-56,-60
1569,1574,20292,14862,3890,-2858,-2244,613,941,-280,-392,297,255,-241,-190,146,123,-61,-59
1574,1579,20377,14884,3826,-2907,-2216,653,932,-301,-380,311,240,-254,-179,156,117,-65,-57
1579,1582,20451,14903,3767,-2949,-2186,689,918,-322,-366,325,225,-265,-167,164,110,-69,-55
1582,1585,20500,14917,3728,-2979,-2169,712,911,-335,-358,333,215,-272,-159,169,105,-71,-53
1585,1588,20552,14930,3688,-3008,-2151,735,904,-346,-350,340,206,-279,-153,174,102,-74,-52
1588,1591,20603,14944,3649,-3037,-2134,758,897,-358,-341,348,196,-285,-145,178,97,-76,-51
1591,1594,20653,14958,3610,-3066,-2117,781,889,-370,-332,356,186,-291,-137,182,92,-77,-50
1594,1597,20702,14971,3570,-3094,-2097,803,881,-381,-323,362,176,-297,-130,186,88,-79,-49
1597,1600,20753,14985,3531,-3123,-2079,827,872,-393,-314,369,165,-302,-121,189,83,-80,-47
1600,1603,20807,15002,3490,-3154,-2060,850,863,-404,-304,375,155,-308,-113,193,76,-82,-41
1603,1606,20859,15020,3449,-3184,-2039,873,853,-415,-294,381,143,-314,-104,197,69,-83,-35
1606,1609,20909,15037,3408,-3213,-2019,896,843,-427,-283,387,131,-319,-94,199,63,-83,-30
1609,1612,20965,15055,3366,-3244,-1999,919,833,-437,-272,394,119,-324,-84,201,55,-84,-24
1612,1615,21020,15072,3324,-3275,-1979,942,823,-448,-260,400,107,-328,-75,202,48,-84,-19
1615,1618,21074,15089,3281,-3306,-1959,965,812,-458,-249,405,95,-332,-65,203,40,-83,-14
1618,1621,21133,15107,3237,-3336,-1938,987,801,-468,-237,410,84,-336,-56,205,33,-83,-8
1621,1624,21185,15124,3193,-3366,-1916,1008,791,-477,-225,414,72,-339,-47,206,26,-84,-2
1624,1627,21246,15141,3149,-3395,-1894,1029,779,-485,-214,419,61,-342,-38,207,18,-83,4
1627,1630,21301,15158,3105,-3424,-1872,1050,767,-494,-202,422,49,-344,-29,207,11,-82,9
1630,1633,21359,15174,3061,-3453,-1850,1071,755,-503,-190,426,36,-346,-19,206,4,-80,14
1633,1636,21417,15190,3017,-3482,-1828,1092,743,-512,-177,429,24,-347,-9,204,-4,-78,19
1636,1639,21475,15206,2973,-3510,-1805,1113,731,-520,-164,432,11,-348,0,203,-11,-76,23
1639,1642,21526,15217,2930,-3532,-1779,1132,717,-529,-153,434,-1,-347,11,202,-18,-76,26
1642,1645,21573,15225,2889,-3552,-1752,1150,702,-538,-143,434,-12,-346,23,202,-24,-76,28
1645,1648,21625,15233,2847,-3571,-1725,1169,687,-547,-132,435,-24,-344,34,201,-31,-76,30
1648,1651,21670,15241,2805,-3589,-1698,1186,672,-555,-121,435,-35,-342,45,199,-38,-76,32
1651,1654,21718,15249,2764,-3608,-1671,1204,656,-563,-110,435,-47,-339,55,197,-44,-75,34
1654,1657,21768,15257,2722,-3626,-1643,1221,641,-571,-99,435,-58,-336,66,195,-51,-75,36
1657,1660,21814,15265,2680,-3644,-1616,1237,625,-578,-88,434,-69,-332,76,192,-58,-74,38
1660,1663,21862,15272,2638,-3662,-1588,1253,610,-586,-77,434,-80,-329,86,189,-64,-72,40
1663,1666,21913,15280,2595,-3680,-1560,1269,594,-592,-65,433,-91,-325,96,186,-70,-71,42
1666,1669,21962,15287,2553,-3697,-1532,1285,578,-599,-54,431,-101,-320,105,183,-77,-69,44
1669,1672,22011,15294,2511,-3714,-1504,1300,561,-605,-43,429,-112,-316,115,179,-83,-67,46
1672,1675,22060,15301,2469,-3731,-1476,1314,545,-611,-32,427,-122,-311,124,175,-89,-65,48
1675,1678,22106,15308,2426,-3748,-1448,1329,529,-616,-20,425,-133,-305,132,170,-94,-63,50
1678,1681,22156,15315,2385,-3764,-1420,1343,512,-622,-8,422,-143,-299,141,165,-100,-60,51
1681,1684,22207,15322,2342,-3782,-1392,1358,496,-626,4,420,-154,-294,150,159,-105,-57,52
1684,1687,22254,15328,2300,-3798,-1363,1372,479,-632,15,416,-164,-286,159,153,-109,-53,53
1687,1690,22308,15335,2257,-3815,-1335,1386,462,-636,28,413,-175,-280,166,147,-114,-50,55
1690,1693,22354,15340,2215,-3829,-1306,1398,445,-640,39,409,-184,-273,174,142,-119,-47,56
1693,1696,22401,15346,2172,-3844,-1277,1410,429,-644,50,405,-193,-266,181,136,-123,-44,58
1696,1699,22449,15352,2129,-3858,-1248,1422,412,-647,61,401,-202,-259,188,130,-127,-42,60
1699,1702,22500,15358,2088,-3873,-1219,1435,394,-650,72,396,-212,-251,195,123,-131,-37,59
1702,1705,22551,15364,2044,-3890,-1191,1448,377,-653,85,391,-222,-242,202,115,-133,-33,60
1705,1708,22597,15369,2002,-3902,-1162,1459,360,-655,96,385,-230,-234,208,109,-137,-30,61
1708,1711,22645,15374,1960,-3914,-1132,1469,342,-657,106,380,-238,-226,214,102,-141,-27,62
1711,1714,22696,15380,1916,-3930,-1103,1481,326,-659,118,374,-247,-218,219,95,-143,-23,62
1714,1717,22746,15386,1873,-3945,-1074,1493,308,-661,130,367,-256,-208,224,87,-144,-19,63
1717,1720,22793,15391,1830,-3957,-1044,1502,290,-662,140,361,-264,-199,230,80,-147,-15,63
1720,1723,22844,15395,1788,-3969,-1014,1511,273,-663,150,355,-271,-191,235,73,-150,-12,64
1723,1726,22891,15400,1745,-3983,-985,1522,255,-664,163,347,-279,-179,239,65,-150,-8,63
1726,1729,22943,15406,1701,-3997,-955,1532,238,-664,174,340,-287,-171,243,57,-151,-3,64
1729,1732,22992,15411,1658,-4009,-925,1540,220,-663,183,333,-293,-162,247,50,-153,1,64
1732,1735,23041,15416,1615,-4022,-895,1550,202,-664,196,324,-301,-150,250,41,-153,4,63
1735,1738,23089,15420,1572,-4032,-864,1557,184,-663,205,317,-307,-141,254,34,-154,8,63
1738,1741,23138,15425,1529,-4044,-834,1565,166,-662,215,308,-313,-130,257,26,-155,11,62
1741,1744,23186,15429,1486,-4055,-804,1574,147,-661,226,299,-319,-119,259,18,-154,15,62
1744,1747,23235,15434,1441,-4066,-773,1581,130,-659,236,291,-324,-110,261,10,-155,19,62
1747,1750,23286,15440,1397,-4080,-742,1590,112,-657,247,281,-331,-97,262,2,-153,22,60
1750,1753,23336,15444,1353,-4090,-712,1596,95,-654,256,272,-336,-88,264,-6,-153,26,60
1753,1756,23387,15449,1309,-4102,-681,1604,76,-652,267,262,-341,-76,265,-14,-151,29,59
1756,1759,23432,15453,1265,-4111,-649,1609,58,-649,276,252,-345,-65,266,-21,-150,32,59
1759,1762,23485,15458,1221,-4122,-618,1616,40,-646,286,242,-349,-54,267,-29,-148,35,57
1762,1764,23528,15461,1180,-4129,-588,1619,21,-642,295,232,-353,-43,266,-37,-146,38,56
1764,1766,23563,15464,1151,-4135,-567,1622,10,-639,300,226,-355,-36,267,-42,-146,40,56
1766,1768,23595,15468,1122,-4142,-546,1626,-3,-637,307,217,-357,-27,266,-47,-143,42,55
1768,1770,23627,15470,1092,-4148,-525,1629,-15,-634,313,210,-359,-20,266,-52,-142,44,54
1770,1772,23660,15473,1062,-4153,-504,1632,-27,-631,318,204,-361,-13,266,-57,-141,46,53
1772,1774,23691,15476,1032,-4160,-482,1635,-40,-628,325,196,-363,-4,264,-62,-139,47,52
1774,1776,23729,15480,1002,-4167,-461,1639,-53,-625,331,188,-365,4,263,-67,-136,49,51
1776,1778,23764,15486,970,-4175,-438,1642,-65,-621,337,180,-367,12,262,-73,-133,52,47
1778,1780,23797,15492,937,-4182,-416,1645,-77,-617,342,172,-370,20,261,-78,-129,55,43
1780,1782,23834,15498,904,-4190,-393,1647,-89,-612,348,164,-372,27,260,-84,-126,58,39
1782,1784,23870,15504,871,-4197,-370,1650,-102,-608,353,156,-373,36,259,-89,-122,60,35
1784,1785,23899,15508,843,-4201,-349,1650,-114,-602,359,147,-374,44,256,-95,-118,62,32
1785,1787,23924,15512,823,-4207,-336,1654,-121,-601,362,143,-375,48,255,-97,-117,63,30
1787,1788,23951,15516,795,-4210,-314,1653,-134,-595,367,134,-376,57,252,-103,-113,64,26
1788,1789,23970,15518,780,-4213,-303,1654,-140,-593,370,130,-376,61,251,-105,-111,65,24
1789,1790,23988,15521,763,-4216,-292,1655,-147,-591,372,125,-377,65,250,-107,-109,66,22
1790,1791,24008,15524,746,-4219,-280,1656,-153,-588,375,121,-377,69,249,-110,-107,67,20
1791,1792,24025,15526,730,-4223,-269,1658,-160,-585,377,117,-378,74,247,-112,-105,68,18
1792,1793,24042,15529,713,-4226,-258,1658,-166,-582,380,112,-378,78,246,-114,-102,68,17
1793,1794,24061,15531,697,-4229,-246,1659,-172,-580,382,108,-378,82,244,-116,-100,69,15
1794,1795,24082,15534,680,-4233,-235,1660,-178,-577,385,103,-379,86,243,-118,-98,70,13
1795,1796,24101,15536,663,-4236,-223,1661,-184,-574,387,99,-379,90,242,-121,-96,70,11
1796,1797,24116,15539,646,-4239,-212,1661,-190,-571,389,95,-379,93,240,-123,-94,71,9
1797,1798,24138,15541,629,-4242,-200,1662,-196,-569,391,91,-380,97,239,-125,-91,72,8
1798,1799,24159,15544,612,-4245,-189,1662,-202,-566,394,86,-380,101,238,-128,-89,73,6
1799,1801,24183,15548,591,-4250,-176,1665,-208,-564,396,82,-380,105,237,-130,-87,74,4
1801,1803,24222,15553,557,-4256,-152,1665,-220,-558,400,74,-381,112,235,-134,-83,75,0
1803,1805,24258,15557,523,-4261,-129,1665,-231,-552,404,65,-381,120,232,-138,-78,76,-4
1805,1806,24292,15560,494,-4264,-108,1664,-243,-545,408,56,-380,127,228,-142,-73,77,-7
1806,1808,24317,15564,473,-4269,-95,1666,-250,-543,410,51,-380,132,226,-144,-71,77,-9
1808,1810,24354,15568,439,-4274,-72,1666,-262,-536,414,42,-379,139,222,-147,-66,78,-13
1810,1812,24393,15572,405,-4279,-48,1666,-274,-530,418,33,-378,147,218,-151,-61,78,-16
1812,1814,24431,15576,371,-4284,-25,1666,-286,-523,422,23,-377,154,214,-154,-56,78,-19
1814,1816,24465,15577,341,-4283,-2,1664,-299,-517,426,15,-375,162,209,-158,-52,79,-21
1816,1818,24499,15577,311,-4283,20,1661,-312,-512,429,7,-372,169,204,-163,-49,81,-22
1818,1820,24531,15577,281,-4282,43,1658,-324,-505,433,-1,-369,176,199,-167,-45,82,-23
1820,1822,24564,15576,251,-4281,66,1654,-337,-499,436,-9,-366,183,194,-171,-41,83,-25
1822,1824,24595,15576,221,-4279,89,1650,-350,-493,439,-16,-363,190,189,-175,-37,84,-26
1824,1826,24629,15576,191,-4278,111,1647,-362,-486,442,-24,-360,197,183,-179,-33,85,-27
1826,1828,24662,15575,161,-4276,134,1643,-375,-480,445,-32,-356,203,178,-183,-29,86,-29
1828,1830,24697,15575,131,-4275,156,1639,-387,-473,448,-40,-353,210,172,-186,-24,87,-30
1830,1832,24726,15574,101,-4273,179,1634,-400,-466,451,-47,-349,216,166,-189,-20,87,-31
1832,1834,24762,15574,71,-4271,201,1630,-412,-459,453,-55,-346,222,161,-192,-16,88,-33
1834,1837,24797,15574,38,-4270,225,1627,-424,-453,456,-63,-342,229,155,-195,-12,88,-34
1837,1840,24848,15572,-7,-4267,259,1620,-442,-443,460,-74,-336,237,146,-199,-5,89,-36
1840,1843,24898,15571,-53,-4264,292,1612,-460,-432,463,-86,-330,245,137,-203,1,89,-38
1843,1846,24946,15569,-97,-4259,325,1604,-477,-421,466,-97,-323,253,128,-206,8,89,-40
1846,1849,24995,15568,-142,-4254,357,1596,-494,-409,468,-108,-317,261,118,-209,14,89,-42
1849,1852,25045,15566,-188,-4250,390,1587,-511,-398,470,-119,-310,268,109,-212,21,89,-44
1852,1855,25097,15564,-232,-4246,424,1578,-528,-386,473,-131,-303,276,99,-214,28,87,-45
1855,1858,25148,15562,-277,-4242,456,1570,-544,-374,475,-143,-295,283,89,-214,35,86,-47
1858,1861,25193,15559,-321,-4236,488,1561,-561,-362,477,-154,-287,289,78,-215,41,84,-48
1861,1864,25246,15557,-366,-4231,520,1551,-577,-350,478,-165,-278,295,68,-216,47,83,-50
1864,1867,25293,15554,-411,-4224,552,1541,-593,-338,479,-175,-270,300,59,-216,53,82,-52
1867,1870,25344,15551,-454,-4217,583,1530,-608,-326,480,-185,-262,305,49,-217,59,81,-54
1870,1873,25396,15549,-500,-4212,616,1520,-623,-313,479,-196,-254,311,39,-217,66,78,-55
1873,1876,25442,15545,-544,-4205,648,1509,-639,-300,480,-207,-244,315,28,-215,71,75,-56
1876,1879,25494,15542,-588,-4198,679,1498,-654,-287,480,-218,-235,319,18,-214,77,73,-57
1879,1882,25544,15539,-633,-4190,710,1487,-667,-275,479,-228,-227,323,9,-213,83,71,-59
1882,1885,25593,15535,-677,-4183,742,1474,-682,-262,479,-237,-217,327,-1,-212,88,68,-59
1885,1888,25642,15532,-720,-4176,773,1463,-697,-248,478,-248,-206,330,-12,-208,93,65,-59
1888,1891,25691,15528,-766,-4168,803,1451,-710,-236,476,-257,-197,333,-21,-206,98,62,-61
1891,1894,25738,15524,-809,-4159,834,1438,-723,-222,475,-266,-187,335,-31,-204,103,59,-61
1894,1897,25790,15520,-852,-4150,865,1426,-738,-208,473,-276,-176,337,-42,-200,107,56,-62
1897,1900,25836,15516,-895,-4141,895,1412,-750,-196,471,-284,-167,339,-51,-198,113,53,-62
1900,1903,25889,15513,-941,-4134,927,1400,-763,-181,468,-295,-155,340,-61,-193,116,49,-63
1903,1906,25936,15508,-984,-4123,957,1386,-775,-168,465,-303,-145,341,-70,-190,120,47,-63
1906,1909,25985,15504,-1027,-4114,987,1373,-789,-154,462,-312,-133,341,-80,-185,124,43,-63
1909,1912,26034,15499,-1070,-4103,1016,1358,-800,-141,459,-319,-123,341,-89,-181,128,40,-63
1912,1915,26083,15496,-1114,-4094,1047,1344,-813,-126,455,-328,-111,341,-99,-175,130,36,-62
1915,1918,26131,15491,-1158,-4083,1076,1328,-823,-113,452,-334,-100,341,-107,-172,134,33,-63
1918,1921,26182,15487,-1203,-4074,1108,1315,-836,-98,447,-343,-88,339,-116,-165,136,29,-62
1921,1924,26233,15483,-1248,-4063,1137,1300,-846,-85,442,-350,-77,339,-125,-160,139,25,-63
1924,1927,26280,15478,-1291,-4052,1167,1284,-857,-71,437,-357,-65,337,-133,-155,141,21,-62
1927,1930,26331,15474,-1335,-4042,1197,1269,-869,-56,432,-364,-53,334,-142,-148,142,18,-61
1930,1933,26377,15469,-1378,-4029,1225,1252,-878,-42,427,-370,-42,332,-150,-143,145,15,-61
1933,1936,26424,15464,-1422,-4017,1255,1236,-888,-28,421,-376,-30,329,-158,-137,146,11,-60
1936,1939,26474,15460,-1465,-4005,1284,1219,-899,-13,415,-382,-18,325,-166,-130,147,8,-59
1939,1942,26524,15455,-1509,-3993,1313,1202,-908,1,409,-388,-6,322,-174,-124,148,4,-59
1942,1945,26572,15450,-1552,-3980,1342,1185,-917,15,403,-392,6,318,-181,-117,149,1,-58
1945,1947,26615,15445,-1592,-3966,1368,1166,-925,30,395,-398,18,313,-188,-109,149,-2,-57
1947,1949,26649,15442,-1621,-3957,1387,1155,-931,40,390,-401,26,310,-193,-105,150,-4,-56
1949,1951,26680,15439,-1651,-3949,1407,1143,-937,50,385,-404,34,307,-197,-100,149,-7,-54
1951,1953,26718,15439,-1683,-3940,1429,1131,-943,60,379,-408,43,303,-202,-93,149,-10,-51
1953,1955,26749,15438,-1716,-3932,1450,1118,-949,70,373,-411,52,299,-206,-87,147,-14,-47
1955,1957,26783,15438,-1749,-3923,1470,1105,-954,79,367,-414,60,296,-211,-81,147,-18,-44
1957,1959,26821,15437,-1781,-3914,1491,1093,-958,89,362,-416,69,293,-216,-75,146,-22,-40
1959,1961,26855,15436,-1814,-3904,1512,1080,-962,99,356,-419,77,290,-220,-69,144,-26,-36
1961,1963,26890,15435,-1847,-3895,1532,1067,-967,109,349,-421,86,285,-224,-63,143,-29,-33
1963,1965,26929,15433,-1880,-3886,1553,1054,-972,119,343,-424,95,281,-228,-56,141,-32,-29
1965,1967,26963,15432,-1913,-3876,1573,1041,-977,129,336,-426,104,276,-232,-50,138,-36,-25
1967,1969,26999,15430,-1945,-3867,1593,1027,-981,139,330,-428,112,271,-235,-44,136,-39,-22
1969,1971,27036,15428,-1978,-3857,1613,1014,-985,149,323,-430,121,267,-239,-38,134,-42,-18
1971,1973,27072,15426,-2010,-3846,1633,1000,-990,159,316,-431,130,261,-242,-32,131,-44,-15
1973,1975,27108,15424,-2043,-3835,1652,986,-994,169,309,-432,138,256,-245,-26,129,-47,-11
1975,1977,27148,15422,-2076,-3825,1672,972,-998,179,301,-434,147,250,-248,-20,126,-50,-7
1977,1979,27186,15420,-2109,-3814,1692,959,-1001,188,294,-435,155,245,-250,-14,124,-52,-3
1979,1981,27221,15417,-2143,-3802,1711,944,-1004,197,287,-436,163,240,-253,-8,121,-55,0
1981,1983,27260,15415,-2176,-3791,1730,930,-1006,206,280,-436,171,235,-256,-2,118,-58,4
1983,1986,27300,15412,-2211,-3779,1751,915,-1010,216,273,-437,179,229,-258,4,116,-61,7
1986,1989,27347,15404,-2253,-3756,1775,890,-1013,231,263,-437,189,219,-261,14,113,-65,11
1989,1992,27394,15396,-2294,-3734,1799,865,-1016,246,254,-436,199,208,-264,25,109,-69,13
1992,1995,27446,15387,-2338,-3713,1825,841,-1019,259,243,-435,209,197,-267,35,106,-72,15
1995,1998,27497,15378,-2381,-3691,1849,816,-1022,273,233,-433,219,187,-270,45,103,-74,17
1998,2001,27544,15369,-2422,-3668,1872,791,-1024,287,223,-432,229,175,-271,55,99,-77,19
2001,2004,27594,15359,-2464,-3644,1895,765,-1026,302,212,-430,238,164,-272,64,95,-80,21
2004,2007,27642,15350,-2505,-3621,1917,740,-1027,316,202,-427,247,152,-272,74,91,-83,23
2007,2010,27691,15340,-2547,-3597,1940,715,-1028,329,190,-425,256,140,-272,83,86,-85,25
2010,2013,27742,15330,-2588,-3573,1962,689,-1029,343,179,-422,265,128,-272,92,82,-88,27
2013,2016,27790,15320,-2630,-3549,1984,664,-1029,356,168,-419,273,116,-270,101,76,-89,29
2016,2019,27838,15309,-2671,-3524,2004,639,-1029,369,157,-415,281,104,-269,109,71,-91,31
2019,2022,27889,15299,-2712,-3499,2025,613,-1028,382,146,-411,288,93,-268,117,66,-93,34
2022,2027,27950,15288,-2761,-3474,2051,588,-1030,394,135,-407,296,81,-267,126,62,-95,36
2027,2032,28032,15270,-2831,-3432,2085,545,-1027,413,116,-400,308,63,-263,138,52,-97,40
2032,2037,28118,15251,-2898,-3390,2117,502,-1023,433,98,-392,318,43,-259,151,42,-98,43
2037,2042,28202,15232,-2968,-3348,2151,461,-1020,452,77,-382,329,23,-251,161,32,-98,46
2042,2047,28285,15212,-3034,-3304,2180,418,-1014,470,58,-373,338,3,-245,171,22,-99,49
2047,2052,28370,15193,-3102,-3260,2211,376,-1007,486,39,-363,346,-15,-238,181,12,-98,52
2052,2057,28453,15172,-3169,-3216,2241,334,-1001,504,18,-351,354,-35,-229,189,2,-96,54
2057,2062,28536,15152,-3236,-3172,2268,291,-993,519,0,-339,360,-54,-220,197,-8,-94,57
2062,2067,28621,15131,-3303,-3127,2297,249,-984,534,-20,-327,367,-73,-210,204,-18,-92,58
2067,2072,28706,15111,-3370,-3082,2325,208,-976,548,-41,-313,372,-91,-198,208,-28,-89,60
2072,2077,28788,15089,-3435,-3036,2350,166,-965,561,-59,-300,375,-109,-188,214,-37,-86,62
2077,2082,28871,15068,-3500,-2990,2374,125,-954,574,-78,-286,378,-126,-177,218,-47,-83,63
2082,2087,28952,15047,-3564,-2944,2398,83,-942,586,-97,-271,380,-144,-164,221,-56,-79,64
2087,2092,29039,15025,-3631,-2897,2424,42,-931,596,-116,-255,382,-160,-152,222,-64,-74,65
2092,2097,29123,15003,-3696,-2850,2447,1,-918,606,-135,-239,383,-176,-139,223,-73,-70,66
2097,2102,29201,14982,-3760,-2803,2470,-41,-904,616,-153,-222,382,-192,-124,223,-80,-65,65
2102,2107,29288,14961,-3824,-2755,2491,-82,-890,626,-172,-204,380,-207,-110,222,-87,-60,65
2107,2112,29370,14938,-3887,-2706,2511,-123,-875,633,-189,-188,377,-221,-96,222,-94,-55,65
2112,2117,29454,14917,-3951,-2658,2532,-165,-859,641,-207,-169,373,-235,-81,219,-100,-50,64
2117,2122,29534,14895,-4013,-2608,2550,-206,-842,647,-224,-151,369,-248,-66,216,-106,-45,63
2122,2127,29617,14873,-4077,-2559,2569,-247,-825,653,-241,-132,363,-261,-51,211,-111,-39,61
2127,2130,29693,14855,-4139,-2509,2583,-287,-804,656,-259,-112,357,-273,-34,205,-116,-29,56
2130,2133,29744,14845,-4182,-2477,2596,-313,-792,657,-269,-99,353,-281,-24,200,-119,-22,51
2133,2136,29797,14834,-4226,-2446,2608,-339,-780,659,-280,-85,349,-288,-13,194,-121,-16,46
2136,2139,29851,14823,-4269,-2413,2620,-365,-767,660,-290,-72,344,-295,-3,189,-123,-9,42
2139,2142,29904,14812,-4312,-2380,2631,-390,-754,660,-299,-60,339,-302,7,183,-126,-2,36
2142,2145,29957,14801,-4355,-2346,2640,-415,-741,660,-308,-47,334,-309,17,178,-127,4,31
2145,2148,30012,14789,-4397,-2313,2650,-441,-727,661,-318,-34,328,-315,28,171,-128,10,25
2148,2151,30067,14777,-4440,-2279,2660,-467,-713,660,-327,-20,322,-320,38,165,-128,16,20
2151,2154,30122,14764,-4482,-2245,2669,-493,-699,659,-336,-7,316,-325,49,157,-128,22,15
2154,2157,30181,14751,-4525,-2211,2678,-518,-685,658,-345,7,309,-330,59,150,-128,28,10
2157,2160,30236,14737,-4565,-2177,2685,-543,-670,656,-354,20,301,-334,69,142,-128,33,5
2160,2163,30280,14722,-4597,-2141,2685,-568,-652,656,-362,31,293,-336,80,134,-129,39,2
2163,2166,30326,14707,-4628,-2106,2685,-593,-635,655,-370,42,284,-337,91,126,-130,44,-2
2166,2169,30372,14691,-4660,-2070,2685,-617,-617,654,-378,53,276,-338,101,117,-131,50,-5
2169,2172,30417,14675,-4691,-2034,2684,-641,-599,652,-385,64,266,-339,112,109,-131,54,-7
2172,2175,30467,14658,-4723,-1998,2684,-666,-582,651,-392,75,256,-339,122,100,-132,59,-10
2175,2180,30522,14639,-4762,-1958,2688,-693,-566,651,-399,87,246,-340,133,92,-132,63,-12
2180,2185,30611,14609,-4821,-1897,2691,-733,-539,647,-409,107,228,-341,149,80,-133,67,-14
2185,2190,30689,14578,-4874,-1835,2688,-771,-510,642,-418,124,211,-340,165,67,-132,73,-16
2190,2195,30771,14548,-4923,-1774,2683,-809,-479,636,-427,141,194,-338,180,51,-130,80,-20
2195,2200,30849,14517,-4972,-1713,2677,-846,-448,629,-436,159,175,-333,193,35,-127,85,-24
2200,2205,30930,14485,-5021,-1651,2671,-883,-417,622,-445,177,156,-327,206,19,-123,90,-27
2205,2210,31008,14453,-5071,-1589,2663,-917,-386,613,-452,193,138,-321,217,4,-118,95,-31
2210,2215,31087,14420,-5118,-1528,2654,-952,-354,604,-458,209,119,-314,228,-12,-113,99,-34
2215,2220,31169,14387,-5167,-1465,2646,-986,-323,594,-464,226,99,-306,238,-27,-106,102,-38
2220,2225,31248,14354,-5214,-1404,2635,-1019,-292,583,-469,242,79,-297,246,-42,-100,104,-42
2225,2230,31330,14320,-5263,-1340,2625,-1052,-261,571,-473,257,60,-288,254,-57,-92,107,-45
2230,2235,31406,14286,-5309,-1278,2613,-1083,-229,559,-476,272,40,-277,260,-71,-84,108,-48
2235,2240,31490,14252,-5355,-1216,2601,-1115,-197,546,-479,287,20,-266,266,-85,-76,109,-51
2240,2245,31573,14216,-5405,-1153,2590,-1145,-167,533,-480,301,0,-254,270,-98,-67,109,-54
2245,2250,31654,14182,-5450,-1090,2576,-1175,-135,518,-481,314,-20,-242,274,-111,-58,109,-57
2250,2255,31733,14147,-5495,-1027,2561,-1203,-103,504,-481,327,-40,-228,276,-123,-50,108,-59
2255,2260,31815,14112,-5541,-965,2546,-1232,-71,488,-480,339,-60,-214,278,-135,-40,105,-61
2260,2265,31893,14076,-5586,-902,2530,-1260,-40,472,-478,350,-80,-199,278,-146,-32,104,-62
2265,2270,31977,14041,-5630,-839,2513,-1287,-8,456,-476,361,-99,-184,278,-156,-23,102,-64
2270,2275,32057,14006,-5675,-775,2496,-1313,24,439,-472,370,-118,-168,277,-166,-14,99,-65
2275,2280,32136,13970,-5720,-712,2479,-1340,56,420,-468,380,-138,-151,274,-174,-4,95,-65
2280,2285,32220,13935,-5765,-647,2461,-1365,87,402,-463,388,-157,-135,271,-182,4,92,-66
2285,2290,32301,13899,-5810,-583,2442,-1390,119,383,-456,396,-175,-118,266,-189,13,88,-66
2290,2295,32380,13863,-5854,-519,2422,-1414,150,363,-449,402,-193,-100,261,-195,21,84,-66
2295,2300,32461,13828,-5898,-454,2400,-1437,182,343,-441,408,-211,-83,255,-200,29,79,-66
2300,2305,32547,13795,-5950,-384,2380,-1461,215,320,-431,414,-230,-63,247,-205,40,69,-61
2305,2310,32635,13762,-6004,-312,2358,-1485,247,297,-421,418,-250,-43,239,-208,52,57,-54
2310,2315,32722,13729,-6056,-240,2334,-1508,279,273,-408,423,-269,-23,228,-210,62,45,-47
2315,2320,32813,13694,-6108,-167,2310,-1530,312,248,-395,425,-287,-3,217,-211,71,33,-39
2320,2325,32903,13658,-6159,-95,2283,-1550,344,223,-381,426,-304,18,205,-211,80,22,-32
2325,2330,32998,13620,-6211,-22,2257,-1569,376,198,-366,427,-320,39,193,-209,87,10,-24
2330,2335,33091,13581,-6262,52,2228,-1587,406,173,-350,426,-335,58,180,-207,94,-2,-16
2335,2340,33190,13542,-6310,126,2197,-1603,436,148,-334,425,-349,78,167,-204,101,-13,-8
2340,2345,33266,13502,-6342,192,2158,-1611,469,121,-321,421,-358,97,149,-200,109,-23,-3
2345,2350,33347,13461,-6374,259,2118,-1619,501,94,-306,417,-366,116,131,-195,117,-33,2
2350,2355,33429,13419,-6405,326,2077,-1627,532,67,-291,412,-373,135,113,-190,124,-41,6
2355,2363,33525,13370,-6446,403,2039,-1641,564,43,-276,405,-380,154,96,-186,130,-48,8
2363,2371,33670,13296,-6501,514,1975,-1653,608,5,-250,392,-390,184,69,-180,139,-57,11
2371,2379,33800,13224,-6545,619,1906,-1658,653,-37,-223,378,-394,209,39,-167,145,-69,16
2379,2387,33929,13150,-6587,722,1837,-1660,695,-78,-195,363,-397,232,10,-151,149,-79,21
2387,2395,34063,13076,-6629,825,1766,-1659,734,-118,-167,346,-397,253,-19,-134,150,-89,27
2395,2403,34194,13000,-6669,928,1695,-1656,771,-156,-138,327,-395,271,-47,-116,149,-98,33
2403,2411,34326,12924,-6709,1030,1624,-1651,804,-194,-109,307,-391,287,-72,-97,147,-105,39
2411,2419,34456,12848,-6744,1128,1552,-1644,837,-231,-80,286,-384,301,-98,-77,142,-111,44
2419,2431,34607,12764,-6792,1241,1479,-1643,871,-265,-51,263,-376,314,-123,-58,137,-116,49
2431,2443,34800,12649,-6843,1387,1369,-1626,913,-317,-6,226,-359,327,-157,-27,125,-120,55
2443,2451,34973,12541,-6882,1517,1261,-1597,943,-364,39,187,-337,333,-185,4,110,-121,61
2451,2459,35102,12465,-6915,1612,1187,-1581,965,-394,68,160,-320,335,-203,23,99,-120,64
2459,2467,35228,12389,-6946,1706,1113,-1563,984,-423,97,133,-302,335,-219,42,88,-119,66
2467,2475,35357,12313,-6978,1800,1038,-1544,1002,-450,125,104,-282,333,-232,59,77,-116,68
2475,2483,35491,12241,-7024,1909,956,-1522,1018,-477,158,69,-257,330,-247,82,55,-100,62
2483,2491,35629,12167,-7068,2017,871,-1497,1031,-502,190,34,-232,324,-260,104,32,-82,53
2491,2499,35769,12091,-7109,2123,784,-1467,1041,-525,219,0,-204,315,-270,125,10,-64,43
2499,2507,35917,12009,-7149,2232,697,-1437,1048,-546,249,-37,-173,303,-276,141,-11,-45,33
2507,2515,36070,11925,-7186,2337,608,-1403,1051,-564,277,-72,-143,289,-280,157,-31,-25,21
2515,2523,36229,11836,-7221,2443,519,-1368,1053,-580,304,-108,-110,272,-280,169,-50,-5,10
2523,2535,36371,11746,-7236,2537,421,-1318,1052,-601,328,-136,-79,249,-277,184,-72,11,3
2535,2547,36572,11612,-7247,2660,283,-1241,1042,-624,361,-178,-30,209,-265,202,-101,31,-5
2547,2559,36787,11468,-7256,2786,147,-1166,1030,-640,388,-219,22,167,-253,216,-124,47,-9
2559,2571,36985,11329,-7253,2894,14,-1082,1009,-655,415,-255,69,121,-229,222,-146,65,-17
2571,2583,37183,11187,-7246,3000,-117,-997,983,-664,438,-290,116,75,-201,220,-162,83,-25
2583,2595,37383,11044,-7236,3102,-246,-911,953,-668,457,-322,160,28,-169,213,-174,100,-34
2595,2607,37582,10900,-7225,3201,-373,-823,919,-668,472,-351,203,-19,-135,202,-180,113,-43
2607,2619,37772,10758,-7209,3295,-499,-732,880,-663,483,-376,243,-66,-98,185,-182,124,-51
2619,2639,38004,10595,-7205,3418,-644,-640,848,-660,490,-398,283,-113,-61,168,-181,131,-58
2639,2659,38329,10364,-7189,3589,-873,-467,759,-628,489,-425,342,-192,12,118,-159,128,-61
2659,2679,38685,10119,-7184,3784,-1132,-262,641,-570,467,-438,397,-277,103,42,-104,92,-45
2679,2699,39085,9840,-7146,3956,-1382,-52,509,-495,426,-431,430,-340,179,-31,-43,48,-23
2699,2731,39484,9536,-7051,4075,-1618,179,352,-412,385,-408,428,-373,244,-108,20,10,-7
2731,2763,40119,9030,-6854,4198,-1926,502,117,-269,290,-333,387,-388,314,-202,101,-37,8
2763,2813,40757,8506,-6628,4288,-2203,801,-103,-135,198,-252,320,-359,338,-263,168,-85,29
2813,2863,41543,7855,-6335,4383,-2546,1198,-429,101,10,-71,147,-224,262,-245,186,-113,47
2863,2913,42366,7170,-5967,4364,-2777,1524,-736,351,-208,149,-86,6,63,-93,83,-52,21
2913,3000,43405,6254,-5346,4100,-2809,1721,-963,536,-351,289,-258,213,-151,88,-40,13,-3
""".strip()


def main():
    ast_nodes, neg_cnt = run_audit_0()
    n_certs, tot_rows, tot_splits = run_audit_1()
    j_gt, min_u, u_gt_cnt = run_audit_2()
    n_towers, b10_h, b4_hits, b3_hits = run_audit_3()

    lines = [
        "PHASE 58 W1-W NEON ZERO-FLOAT VERIFIER: ALL AUDITS PASSED",
        f"Audit 0 (AST): nodes={ast_nodes} negatives_rejected={neg_cnt} violations=0",
        f"Audit 1 (WF Dual): certs={n_certs} rows={tot_rows} splits={tot_splits} T26=19999/60000 p29=13/40 p19=19/50 p17=397/1000 T58=14999/60000",
        f"Audit 2 (p=23 BA-266): reapp_gt={j_gt}/23 u_ss=665/47996 min_k={min_u} gt_third={u_gt_cnt}/23 Mneg_cutoff=-12",
        f"Audit 3 (All-Base CP): towers={n_towers} b4_m9_1e6_ep=3641/6144 b4_m9_1e7_H=8 b10_m27_1e25_H={b10_h} b3_m8_gap=5/81 global_gaps=7 hits={b4_hits}+{b3_hits}",
        f"TOTAL_EXACT_CHECKS={CHECKS} FAILURES=0",
    ]
    out = ("\n".join(lines) + "\n").encode("ascii")
    sys.stdout.buffer.write(out)


if __name__ == "__main__":
    main()
