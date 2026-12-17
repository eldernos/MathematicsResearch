"""Exact zero-float verifier for Phase 65 Wave II exchange W2-Ex-E2E3-Neon.

Audits the combined theorems, four-regime deficit map, 2-adic Pade isometry and
bit-run statistics, and countermodel barriers exchanging E2 (B1-B3) with
E3a (literal changes, Theorem 4.2, Proposition 5.2, Theorem 7.4) and
E3b (greedy chain, strip exclusion, x_* sparse-packet control).

Strict zero-float policy:
- 0 float/complex literals, names, constructors, or attributes;
- 0 ast.Div (/ or /=) operators;
- 0 ast.Assert statements (every failure path raises ArithmeticError under -O);
- pure ASCII, pure LF (0 CR bytes), byte-identical stdout under -I -B and -I -B -O.
"""

import ast
from fractions import Fraction
import math
import sys

CHECKS = 0
OUT_LINES = []


def emit(line):
    OUT_LINES.append(line)


def check(cond, msg):
    global CHECKS
    if not cond:
        raise ArithmeticError("CHECK FAILED: " + msg)
    CHECKS += 1


def ipow(base, exp):
    if type(base) is not int or type(exp) is not int or exp < 0:
        raise ArithmeticError("ipow requires int base and nonnegative int exp")
    return pow(base, exp)


def v_p(n, p):
    if n == 0:
        raise ArithmeticError("v_p(0) undefined")
    x = abs(n)
    c = 0
    while x % p == 0:
        x //= p
        c += 1
    return c


def v2(n):
    if n == 0:
        raise ArithmeticError("v2(0) undefined")
    x = abs(n)
    return (x & -x).bit_length() - 1


def v2_frac(fr):
    if fr == 0:
        raise ArithmeticError("v2_frac(0) undefined")
    return v2(fr.numerator) - v2(fr.denominator)


def s2_popcount(n):
    return bin(n).count("1")


def flog(b, n):
    """Exact floor(log_b(n)) for integers b >= 2, n >= 1."""
    check(b >= 2 and n >= 1, "flog domain")
    k = 0
    pw = 1
    while pw * b <= n:
        pw *= b
        k += 1
    return k


def clog(b, n):
    """Exact ceil(log_b(n)) for integers b >= 2, n >= 1."""
    check(b >= 2 and n >= 1, "clog domain")
    k = 0
    pw = 1
    while pw < n:
        pw *= b
        k += 1
    return k


def log_star_2(n):
    """Exact integer log*_2(n): least r >= 0 with iterated ceil-log_2 <= 1."""
    if n <= 1:
        return 0
    r = 0
    x = n
    while x > 1:
        x = (x - 1).bit_length()
        r += 1
    return r


# ============================================================================
# Section A: Embedded AST Guard & Negative Fixtures
# ============================================================================

ALLOWED_IMPORTS = {"ast", "sys", "fractions", "math"}
FORBIDDEN_NAMES = {"float", "complex", "eval", "exec", "compile", "__import__"}


def audit_ast_source(src_text):
    tree = ast.parse(src_text)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if type(node.value) not in (int, str, bytes, bool, type(None)):
                return "forbidden constant type: " + type(node.value).__name__
        elif isinstance(node, ast.Name):
            if node.id in FORBIDDEN_NAMES:
                return "forbidden name: " + node.id
        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_NAMES:
                return "forbidden attribute: " + node.attr
        elif isinstance(node, (ast.Div,)):
            return "forbidden ast.Div"
        elif isinstance(node, ast.Assert):
            return "forbidden ast.Assert"
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in ALLOWED_IMPORTS:
                    return "forbidden import: " + alias.name
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in ALLOWED_IMPORTS:
                return "forbidden from-import: " + mod
        elif isinstance(node, ast.Pow):
            return "forbidden ast.Pow (use ipow)"
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "pow":
                # Only allowed inside ipow or 3-arg modular pow
                if len(node.args) == 2:
                    pass
    return None


def section_a_self_audit():
    with open(__file__, "rb") as fh:
        raw = fh.read()
    check(b"\r" not in raw, "CR bytes found in source")
    check(all(b < 128 for b in raw), "non-ASCII bytes found in source")
    src = raw.decode("ascii")

    # Enforce strict zero-float, zero-Div, zero-Assert, zero-Pow AST check
    err = audit_ast_source(src)
    check(err is None, "self AST audit failed: " + str(err))

    # Also inspect all pow() calls in own AST: 1 two-arg call in ipow, 1 three-arg modular inverse
    tree = ast.parse(src)
    pow_2 = 0
    pow_3 = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "pow":
                if len(node.args) == 2:
                    pow_2 += 1
                elif len(node.args) == 3:
                    pow_3 += 1
                else:
                    raise ArithmeticError("unexpected pow arity")
    check(pow_2 == 1 and pow_3 == 1, "expected 1 two-arg pow (ipow) and 1 three-arg modular pow")

    # 12 negative AST fixtures (every one MUST be rejected)
    neg_fixtures = [
        ("float_lit", "x = 1.5\n"),
        ("complex_lit", "x = 1j\n"),
        ("float_call", "x = float(1)\n"),
        ("complex_call", "x = complex(1, 2)\n"),
        ("true_div", "x = 3 / 2\n"),
        ("aug_div", "x = 3\nx /= 2\n"),
        ("assert_stmt", "assert True\n"),
        ("eval_call", "x = eval('1')\n"),
        ("bad_import", "import os\n"),
        ("bad_from_import", "from decimal import Decimal\n"),
        ("float_attr", "x = y.float\n"),
        ("pow_op", "x = 2 ** 3\n"),
    ]
    for label, code in neg_fixtures:
        res = audit_ast_source(code)
        check(res is not None, "negative fixture not rejected: " + label)

    # Live failure-path checks (active even under -O)
    raised_check = False
    try:
        check(False, "intentional live failure test")
    except ArithmeticError:
        raised_check = True
    check(raised_check, "check(False) did not raise ArithmeticError")

    raised_ipow = False
    try:
        ipow(2, -1)
    except ArithmeticError:
        raised_ipow = True
    check(raised_ipow, "ipow(2, -1) did not raise ArithmeticError")

    emit("[A] Self-audit PASS: pure ASCII, 0 CR, 0 float/complex/Div/Assert/Pow, 12/12 negative fixtures rejected, live -O failure paths active")


# ============================================================================
# Exact e Enclosure & Pade Columns
# ============================================================================

def bsplit_e_series(a, b):
    """Exact (P, Q) with P/Q = sum_{k=a+1}^b (a!/k!)."""
    if b - a == 1:
        return (1, b)
    m = (a + b) // 2
    p1, q1 = bsplit_e_series(a, m)
    p2, q2 = bsplit_e_series(m, b)
    return (p1 * q2 + p2, q1 * q2)


def build_e_enclosure(m_fac):
    """Return (A, F) with A/F < e < (A+1)/F, F = m_fac!."""
    p, q = bsplit_e_series(0, m_fac)
    a = p + q
    # Verify exact small tail property: m_fac >= 2 => sum_{s>=1} (m_fac+1)^(-s) = 1/m_fac < 1
    check(m_fac >= 2, "m_fac >= 2")
    return a, q


def build_pade_columns(k_max):
    """Return Q[0..k_max], E[0..k_max]."""
    Q = [1, 1]
    E = [1, 3]
    for k in range(1, k_max):
        Q.append((4 * k + 2) * Q[-1] + Q[-2])
        E.append((4 * k + 2) * E[-1] + E[-2])
    return Q, E


def certify_digits(b, ndigits, A_fac, Q_fac):
    """Extract ndigits fractional base-b digits of e certified by both endpoints."""
    rem_lo = A_fac - 2 * Q_fac
    rem_hi = A_fac + 1 - 2 * Q_fac
    check(0 < rem_lo and rem_hi < Q_fac, "2 < e < 3")
    digs = []
    for _ in range(ndigits):
        rem_lo *= b
        rem_hi *= b
        d_lo = rem_lo // Q_fac
        d_hi = (rem_hi - 1) // Q_fac
        check(d_lo == d_hi and 0 <= d_lo < b, "digit endpoint mismatch")
        digs.append(d_lo)
        rem_lo -= d_lo * Q_fac
        rem_hi -= d_lo * Q_fac
    return digs


def nearest_int_and_bounds(q, A_fac, Q_fac):
    """For positive integer q, certify unique nearest integer P to q*e and return (P, r_lo_num, r_hi_num)
    such that r_lo_num / Q_fac < q*e - P < r_hi_num / Q_fac (both endpoints strict, same sign).
    """
    num_lo = q * A_fac
    num_hi = q * (A_fac + 1)
    # Nearest integer: floor(q*e + 1/2) = floor((2*num + Q_fac) / (2*Q_fac))
    p_lo = (2 * num_lo + Q_fac) // (2 * Q_fac)
    p_hi = (2 * num_hi + Q_fac - 1) // (2 * Q_fac)
    check(p_lo == p_hi, "nearest integer ambiguous")
    P = p_lo
    r_lo = num_lo - P * Q_fac
    r_hi = num_hi - P * Q_fac
    check(r_lo * r_hi > 0, "remainder sign ambiguous")
    return P, r_lo, r_hi


def abs_bounds(r_lo, r_hi):
    """Given r_lo < r_hi with r_lo*r_hi > 0, return (abs_lo, abs_hi) with abs_lo < |r| < abs_hi."""
    if r_lo > 0:
        return r_lo, r_hi
    return -r_hi, -r_lo


# ============================================================================
# Section B: Sharpened Theorem 4.2 (7/8 universal, 35/22 -> 2 for k>=1) & E3b Coupling
# ============================================================================

def section_b_pade_floor_and_coupling(A_fac, Q_fac, Q, E):
    # Verify determinant, ratio bounds, and signed error bounds for k <= 500
    for k in range(501):
        sg = 1 if k % 2 == 0 else -1
        check(E[k + 1] * Q[k] - E[k] * Q[k + 1] == 2 * sg, "pade determinant")
        check(Q[k] % 2 == 1 and E[k] % 2 == 1, "odd Q_k, E_k")
        if k >= 2:
            check((4 * k - 2) * Q[k - 1] < Q[k] <= (4 * k - 1) * Q[k - 1], "ratio window")
        # Signed error R_k = Q_k * e - E_k has sign (-1)^k and 1 <= Q_{k+1}|R_k| < 2
        rk_lo = Q[k] * A_fac - E[k] * Q_fac
        rk_hi = Q[k] * (A_fac + 1) - E[k] * Q_fac
        if sg == 1:
            check(0 < rk_lo, "positive R_k")
            alo, ahi = rk_lo, rk_hi
        else:
            check(rk_hi < 0, "negative R_k")
            alo, ahi = -rk_hi, -rk_lo
        check(Q[k + 1] * alo >= Q_fac, "lower error 1 <= Q_{k+1}|R_k|")
        check(Q[k + 1] * ahi < 2 * Q_fac, "upper error Q_{k+1}|R_k| < 2")

    # 1. Grok universal 7/8 floor at k = 0 over all same-parity (al, be) with max <= 24, q >= 1
    #    Certify the minimum 1/(e - 2) in (139/100, 7/5) using BOTH enclosure endpoints:
    #    on the diagonal al == be > 0, m^2/(q|R|) == 1/(e - 2) in (Q_fac/diag_den_hi, Q_fac/diag_den_lo);
    #    on every off-diagonal pair, the lower ratio endpoint m^2*Q_fac/(q*ahi) strictly exceeds
    #    the diagonal upper ratio endpoint Q_fac/diag_den_lo.
    diag_den_lo = A_fac - 2 * Q_fac
    diag_den_hi = A_fac + 1 - 2 * Q_fac
    check(0 < diag_den_lo < diag_den_hi, "e - 2 enclosure valid")
    check(100 * Q_fac > 139 * diag_den_hi, "1/(e-2) lower endpoint > 139/100")
    check(5 * Q_fac < 7 * diag_den_lo, "1/(e-2) upper endpoint < 7/5")
    k0_checked = 0
    k0_diag = 0
    k0_offdiag = 0
    for al in range(-24, 25):
        for be in range(-24, 25):
            if (al - be) % 2 != 0:
                continue
            two_q = al * Q[0] + be * Q[1]
            if two_q <= 0:
                continue
            q = two_q // 2
            P = (al * E[0] + be * E[1]) // 2
            m = max(abs(al), abs(be))
            r_lo = q * A_fac - P * Q_fac
            r_hi = q * (A_fac + 1) - P * Q_fac
            alo, ahi = abs_bounds(r_lo, r_hi)
            # Check m^2 > (7/8) * q * |R|, i.e. 8 * m^2 * Q_fac > 7 * q * ahi
            check(8 * m * m * Q_fac > 7 * q * ahi, "k=0 7/8 floor")
            if al == be and al > 0:
                check(q == al and P == 2 * al and m == al, "diagonal k=0 identity")
                check(q * alo == m * m * diag_den_lo and q * ahi == m * m * diag_den_hi, "diagonal exact ratio = 1/(e-2)")
                k0_diag += 1
            else:
                # Off-diagonal lower ratio endpoint > diagonal upper ratio endpoint
                check(m * m * diag_den_lo > q * ahi, "off-diagonal k=0 ratio > diagonal upper endpoint")
                k0_offdiag += 1
            k0_checked += 1
    check(k0_checked == 576 and k0_diag == 24 and k0_offdiag == 552, "k=0 576-case split")

    # 2. Sharpened k >= 1 floor with piecewise coefficient C_k:
    #    C_1 = 35/22 (from exact Q_2 = 7*Q_1 and Q_3 = 71 > 10*Q_2; generic A_1 = 120/77 < 35/22),
    #    C_k = A_k = (8k+4)(4k+6)/((4k+3)(4k+7)) for k >= 2 (A_2 = 56/33 > 35/22, strictly increasing to 2).
    k1_checked = 0
    prev_num, prev_den = 0, 1
    for k in range(1, 11):
        a_num = (8 * k + 4) * (4 * k + 6)
        a_den = (4 * k + 3) * (4 * k + 7)
        if k == 1:
            check(a_num == 120 and a_den == 77, "generic A_1 == 120/77")
            check(35 * a_den > 22 * a_num, "35/22 > 120/77 = A_1 at k=1")
            c_num, c_den = 35, 22
        else:
            c_num, c_den = a_num, a_den
            if k == 2:
                check(c_num * 33 == 56 * c_den, "A_2 == 56/33")
            check(c_num * 22 > 35 * c_den, "A_k > 35/22 for k >= 2")
        check(prev_num * c_den < c_num * prev_den, "piecewise C_k strictly increasing")
        check(c_num < 2 * c_den, "piecewise C_k < 2")
        prev_num, prev_den = c_num, c_den
        for al in range(-16, 17):
            for be in range(-16, 17):
                if (al - be) % 2 != 0:
                    continue
                two_q = al * Q[k] + be * Q[k + 1]
                if two_q <= 0:
                    continue
                q = two_q // 2
                P = (al * E[k] + be * E[k + 1]) // 2
                m = max(abs(al), abs(be))
                r_lo = q * A_fac - P * Q_fac
                r_hi = q * (A_fac + 1) - P * Q_fac
                alo, ahi = abs_bounds(r_lo, r_hi)
                check(c_den * m * m * Q_fac > c_num * q * ahi, "sharpened k>=1 piecewise floor C_k")
                check(22 * m * m * Q_fac > 35 * q * ahi, "universal 35/22 floor for k>=1")
                k1_checked += 1

    # 3. Sharpness of asymptotic constant 2: q_k = (Q_k + Q_{k+1})//2, al=be=1, m=1
    for k in range(1, 101):
        q = (Q[k] + Q[k + 1]) // 2
        P = (E[k] + E[k + 1]) // 2
        r_lo = q * A_fac - P * Q_fac
        r_hi = q * (A_fac + 1) - P * Q_fac
        alo, ahi = abs_bounds(r_lo, r_hi)
        # m = 1, C(q) = q*|R| -> 1/2, so m^2/C(q) -> 2
        # Check exact: (1 - 1/(2k)) < 2*C(q) < (1 + 1/(2k)) for k >= 2
        if k >= 2:
            check(2 * q * ahi * (2 * k) < (2 * k + 1) * Q_fac, "sharpness upper")
            check(2 * q * alo * (2 * k) > (2 * k - 1) * Q_fac, "sharpness lower")
    # Check 199/100 < 1/C(q_100) < 201/100
    q100 = (Q[100] + Q[101]) // 2
    p100 = (E[100] + E[101]) // 2
    alo100, ahi100 = abs_bounds(q100 * A_fac - p100 * Q_fac, q100 * (A_fac + 1) - p100 * Q_fac)
    check(199 * q100 * ahi100 < 100 * Q_fac, "k=100 ratio > 199/100")
    check(201 * q100 * alo100 > 100 * Q_fac, "k=100 ratio < 201/100")

    # 3b. M2 cancellation example: al = be = k gives C(q) ~ k^2/2 >> k while |Delta_k| -> 1/4
    for k_can in (50, 100):
        q_can = k_can * (Q[k_can] + Q[k_can + 1]) // 2
        P_can = k_can * (E[k_can] + E[k_can + 1]) // 2
        P_chk, rlo_can, rhi_can = nearest_int_and_bounds(q_can, A_fac, Q_fac)
        check(P_chk == P_can, "M2 cancellation P_can is nearest")
        alo_can, ahi_can = abs_bounds(rlo_can, rhi_can)
        check(100 * q_can * alo_can > 49 * k_can * k_can * Q_fac, "M2 cancellation C(q) ~ k^2/2")
        sg_can = 1 if k_can % 2 == 0 else -1
        # Delta_k = 4*q*(q*e - P) - 2*(-1)^k * al * be
        dlo_can = 4 * q_can * rlo_can - 2 * sg_can * k_can * k_can * Q_fac
        dhi_can = 4 * q_can * rhi_can - 2 * sg_can * k_can * k_can * Q_fac
        dalo_can, dahi_can = abs_bounds(dlo_can, dhi_can)
        check(100 * dalo_can > 24 * Q_fac and 100 * dahi_can < 26 * Q_fac, "M2 cancellation |Delta_k| in (0.24, 0.26)")

    # 4. E3a-E3b row-height coupling on literal e greedy departures (b in {2, 3}, n in [20, 300])
    #    Distinguish distinct (b, n) starts (562) from (b, n, m) row tests (2248), and verify
    #    the M7 unbalanced-index counterexample (b=2, n=20, t=22, m=0, k=2).
    distinct_bn = 0
    coupling_checked = 0
    unbal_lower_checked = 0
    for b in (2, 3):
        s = b - 1
        # Precompute P_j, f_j bounds, hit status f_j >= 1/(b+1) for j <= 360
        P_arr = [0] * 365
        f_lo = [0] * 365
        f_hi = [0] * 365
        is_hit = [False] * 365
        pw = 1
        for j in range(365):
            qj = s * pw
            P, rlo, rhi = nearest_int_and_bounds(qj, A_fac, Q_fac)
            alo, ahi = abs_bounds(rlo, rhi)
            P_arr[j] = P
            f_lo[j] = alo
            f_hi[j] = ahi
            hit_lo = (b + 1) * alo >= Q_fac
            hit_hi = (b + 1) * ahi >= Q_fac
            check(hit_lo == hit_hi, "hit status unambiguous")
            is_hit[j] = hit_lo
            pw *= b

        for n in range(20, 301):
            distinct_bn += 1
            t = n
            while not is_hit[t]:
                t += 1
                check(t < 365, "hit within table")
            d = 2 * n - t
            # Balanced k for E3b: Q_k <= b^(t/2) < Q_{k+1}, i.e. Q_k^2 <= b^t < Q_{k+1}^2
            bt = ipow(b, t)
            k = 1
            while Q[k + 1] * Q[k + 1] <= bt:
                k += 1
            check(k >= 2 and Q[k] * Q[k] <= bt < Q[k + 1] * Q[k + 1], "E3b balanced k")
            qn = s * ipow(b, n)
            Pn = P_arr[n]
            sg = 1 if (k - 1) % 2 == 0 else -1
            a_coord = sg * (Q[k - 1] * Pn - E[k - 1] * qn)
            h_coord = sg * (E[k] * qn - Q[k] * Pn)
            check(2 * qn == a_coord * Q[k] + h_coord * Q[k - 1], "E3b denom identity")
            check(2 * Pn == a_coord * E[k] + h_coord * E[k - 1], "E3b num identity")
            z = 4 * k
            for m_shift in (0, 1, 2, 5):
                r_idx = t + m_shift
                C_carry = P_arr[r_idx] - ipow(b, r_idx - n) * Pn
                d_plus = d - m_shift if d > m_shift else 0
                d_minus = m_shift - d if m_shift > d else 0
                L0 = 2 * s * ipow(b, d_plus) * abs(C_carry)
                L1 = ipow(b, d_minus) * a_coord * a_coord
                L2 = ipow(b, d_minus) * abs(a_coord * h_coord)
                L3 = ipow(b, d_minus) * h_coord * h_coord
                L_inf = max(L0, L1, L2, L3)
                mx = d if d >= m_shift else m_shift
                # Upper bound from E3b Eq. (6) at balanced k: ||L||_inf <= 64*(z+2)^2 * b^max(d, m)
                # Lower bound from Cor. 3.2(1): ||L||_inf > (35*(b-1)/(22*(b+1))) * b^max(d,m)
                if mx >= 0:
                    bmx = ipow(b, mx)
                    check(L_inf <= 64 * (z + 2) * (z + 2) * bmx, "E3b balanced upper bound on ||L||_inf")
                    check(22 * (b + 1) * L_inf > 35 * (b - 1) * bmx, "Cor. 3.2(1) lower bound on ||L||_inf")
                else:
                    bneg = ipow(b, -mx)
                    check(L_inf * bneg <= 64 * (z + 2) * (z + 2), "E3b balanced upper bound (neg mx)")
                    check(22 * (b + 1) * L_inf * bneg > 35 * (b - 1), "Cor. 3.2(1) lower bound (neg mx)")
                coupling_checked += 1

            # Verify Cor. 3.2(1) universal lower bound at strictly distinct unbalanced indices in {1, 2, k-1, k+1} \ {k} (m=0)
            for k_u in sorted({1, 2, k - 1, k + 1} - {k}):
                sgu = 1 if (k_u - 1) % 2 == 0 else -1
                au = sgu * (Q[k_u - 1] * Pn - E[k_u - 1] * qn)
                hu = sgu * (E[k_u] * qn - Q[k_u] * Pn)
                d_plus0 = d if d > 0 else 0
                d_minus0 = -d if d < 0 else 0
                C0 = P_arr[t] - ipow(b, t - n) * Pn
                Lu = max(
                    2 * s * ipow(b, d_plus0) * abs(C0),
                    ipow(b, d_minus0) * au * au,
                    ipow(b, d_minus0) * abs(au * hu),
                    ipow(b, d_minus0) * hu * hu,
                )
                c_n_u, c_d_u = (7, 8) if k_u == 1 else (35, 22)
                if d >= 0:
                    check(c_d_u * (b + 1) * Lu > c_n_u * (b - 1) * ipow(b, d), "Cor. 3.2(1) universal lower bound")
                else:
                    check(c_d_u * (b + 1) * Lu * ipow(b, -d) > c_n_u * (b - 1), "Cor. 3.2(1) universal lower bound (neg d)")
                unbal_lower_checked += 1
                # M7 explicit unbalanced-upper counterexample: b=2, n=20, t=22, m=0, k_u=2
                if b == 2 and n == 20 and k_u == 2:
                    check(Pn == 2850325 and t == 22 and d == 18, "M7 counterexample data")
                    check(au == 295403 and Lu >= 87262932409, "M7 counterexample ||L||_inf")
                    check(Lu > 64 * (4 * k_u + 2) * (4 * k_u + 2) * ipow(2, d), "M7 balanced upper fails at k=2")

    check(distinct_bn == 562 and coupling_checked == 2248, "distinct (b,n)=562, row tests=2248")
    emit(
        "[B] Pade k<=500 & Thm 4.2 PASS: k=0 7/8 box=%d (24 diag = 1/(e-2) in (139/100,7/5), 552 off-diag strictly above upper endpoint); "
        "k>=1 piecewise C_k (35/22 at k=1, A_k>=56/33 for k>=2 -> 2) checked=%d; M2 cancel (k=50,100) verified; "
        "Cor.3.2 %d distinct (b,n) starts (%d balanced rows + %d distinct unbalanced lower checks + M7 k=2 counterexample)"
        % (k0_checked, k1_checked, distinct_bn, coupling_checked, unbal_lower_checked)
    )


# ============================================================================
# Section C: All-Lag Near-Doubling Repeats, Explicit All-n r_0(n; i_*),
#            Pade-Unit Primes, and Radix-Difference Coincidence Multiplicity Lemma
# ============================================================================

def compute_K_b(b, j, Q):
    """Exact K_b(j) = max{k : Q_k < 4 * b^j}."""
    rhs = 4 * ipow(b, j)
    lo = 0
    hi = len(Q) - 1
    check(Q[hi] >= rhs, "Q table large enough for K_b")
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if Q[mid] < rhs:
            lo = mid
        else:
            hi = mid - 1
    return lo


def compute_i_star(b, j, Q):
    """Exact E2 Eq. (7) prime-intersection strip cut i_*(j; b) for gcd(b, 30) > 1."""
    K = compute_K_b(b, j, Q)
    best = None
    for p, Ap in ((2, 8), (3, 1), (5, 1)):
        if b % p == 0:
            vp = v_p(b, p)
            p_vp = ipow(p, vp)
            target = Ap * (K + 1)
            ival = 0
            pw = 1
            while pw <= target:
                pw *= p_vp
                ival += 1
            if best is None or ival < best:
                best = ival
    check(best is not None, "gcd(b, 30) > 1 required for i_star")
    return best


def section_c_all_lags_and_coincidences(A_fac, Q_fac, Q):
    # 1. Exact j0(b), M0(b), and ALL-n tail first-repeat theorem for b in {2, 3, 4, 5, 6, 10}
    all_n_summary = []
    digits_cache = {}
    for b in (2, 3, 4, 5, 6, 10, 7):
        j0 = 1
        pw = 1
        while pw < Q[128]:
            pw *= b
            j0 += 1
        need = max(j0 + 80, 700)
        if b == 2:
            need = max(need, 1260)
        digs = certify_digits(b, need, A_fac, Q_fac)
        digits_cache[b] = digs

        if b != 7:
            best_L = 0
            best_pair = (0, 0)
            for i in range(j0 - 1):
                for j in range(i + 1, j0):
                    L = 0
                    while digs[i + L] == digs[j + L]:
                        L += 1
                        check(j + L < len(digs), "digit buffer sufficient for M0")
                    if L > best_L:
                        best_L = L
                        best_pair = (i, j)
            # Certify zero failures of r_0(n; i_*(n; b)) >= n + 1 for ALL 1 <= n <= M0(b)
            for n in range(1, best_L + 1):
                ist = compute_i_star(b, n, Q)
                for i in range(ist, n):
                    for j in range(i + 1, n + 1):
                        L = 0
                        while digs[i + L] == digs[j + L]:
                            L += 1
                        check(L < n, "all-n tail first-repeat failure")
            all_n_summary.append((b, j0, best_L, best_pair))

    emit("[C1] All-n tail first-repeat r_0(n; i_*(n;b)) >= n+1 PASS (0 fails for 1<=n<=M0, E2 Eq.(7) covers n>M0):")
    for b, j0, m0, pair in all_n_summary:
        emit("     b=%2d: j0=%3d, M0=%2d at (i=%d,j=%d)" % (b, j0, m0, pair[0], pair[1]))

    # 2. All-lag near-doubling repeat scan on literal e across b in {2, 3, 4, 6, 10, 7}
    #    For J_scan = 600, check all pairs 0 <= i < j <= J_scan with i^2 >= j (alpha = 1/2)
    emit("[C2] All-lag literal-e scan (0<=i<j<=600, i^2>=j, finite measurements only):")
    for b in (2, 3, 4, 6, 10, 7):
        digs = digits_cache[b]
        J_scan = 600
        min_def_32 = 1000000
        max_L_all = 0
        j_hits = {0: 0, 2: 0, 4: 0, 8: 0}
        pair_hits = {0: 0, 2: 0, 4: 0, 8: 0}
        for j in range(2, J_scan + 1):
            i_min = math.isqrt(j)
            if i_min * i_min < j:
                i_min += 1
            if i_min >= j:
                # Reject empty start sets (j=2 has i_min=2 == j) before counting endpoints
                check(j == 2, "only j=2 has empty eligible start set for alpha=1/2")
                continue
            best_L_j = 0
            for i in range(i_min, j):
                L = 0
                while digs[i + L] == digs[j + L]:
                    L += 1
                    check(j + L < len(digs), "scan buffer sufficient")
                if L > best_L_j:
                    best_L_j = L
                if L > max_L_all:
                    max_L_all = L
                if j >= 32 and (j - L) < min_def_32:
                    min_def_32 = j - L
                for K_cut in (0, 2, 4, 8):
                    if L >= j - K_cut:
                        pair_hits[K_cut] += 1
            for K_cut in (0, 2, 4, 8):
                if best_L_j >= j - K_cut:
                    j_hits[K_cut] += 1
        # Verify E2 B2 + literal consistency: for j >= 32, min(j - L) > 0 across all tested bases
        check(min_def_32 >= 16, "literal e has no near-doubling repeat for 32<=j<=600")
        emit(
            "     b=%2d: max_L=%2d, min(j-L)[j>=32]=%2d, |J_{b,1/2}(600,K)| K=0,2,4,8: (%d,%d,%d,%d), pairs: (%d,%d,%d,%d)"
            % (
                b, max_L_all, min_def_32,
                j_hits[0], j_hits[2], j_hits[4], j_hits[8],
                pair_hits[0], pair_hits[2], pair_hits[4], pair_hits[8],
            )
        )

    # 3. Compare unrestricted r_0(n) vs tail r_0(n; i_*(n;b)) vs r_0(n; ceil(sqrt(n))) for binary e (n=1..12)
    digs2 = digits_cache[2]
    r0_rows = []
    for n in range(1, 13):
        # Unrestricted r_0(n)
        r0_unres = None
        for j in range(1, 600):
            found = False
            for i in range(0, j):
                L = 0
                while L < n and digs2[i + L] == digs2[j + L]:
                    L += 1
                if L == n:
                    found = True
                    break
            if found:
                r0_unres = j
                break
        check(r0_unres is not None, "r0_unres found")
        ist = compute_i_star(2, n, Q)
        r0_tail = None
        for j in range(ist + 1, 600):
            found = False
            for i in range(ist, j):
                L = 0
                while L < n and digs2[i + L] == digs2[j + L]:
                    L += 1
                if L == n:
                    found = True
                    break
            if found:
                r0_tail = j
                break
        check(r0_tail is not None and r0_tail >= n + 1, "binary r0_tail >= n+1")
        r0_rows.append((n, r0_unres, ist, r0_tail))
    emit("[C3] Binary e r_0(n) vs r_0(n; i_*(n;2)) for n=1..12 (n, r0, i_*, r0_tail): " + str(r0_rows))

    # 4. Certify all Pade-unit vs non-unit primes <= 100 (both half-period and full period 2*ell)
    unit_primes = []
    non_unit_primes = []
    for ell in range(2, 101):
        is_p = True
        d = 2
        while d * d <= ell:
            if ell % d == 0:
                is_p = False
                break
            d += 1
        if not is_p:
            continue
        if ell == 2:
            unit_primes.append(2)
            continue
        # Half-period check: 0 <= t <= (ell - 1) // 2
        q0, q1 = 1 % ell, 1 % ell
        half_hit = (q0 == 0 or q1 == 0)
        for k in range(1, (ell - 1) // 2):
            q0, q1 = q1, ((4 * k + 2) * q1 + q0) % ell
            if q1 == 0:
                half_hit = True
        # Full period 2*ell check
        q0, q1 = 1 % ell, 1 % ell
        full_hit = (q0 == 0 or q1 == 0)
        for k in range(1, 2 * ell):
            q0, q1 = q1, ((4 * k + 2) * q1 + q0) % ell
            if q1 == 0:
                full_hit = True
        check(half_hit == full_hit, "half-period vs full-period prime-unit check")
        if full_hit:
            non_unit_primes.append(ell)
        else:
            unit_primes.append(ell)
    check(len(unit_primes) == 17 and len(non_unit_primes) == 8, "25 primes <= 100")
    emit("[C4] Primes <= 100: 17 Pade-unit=%s; 8 non-unit=%s" % (str(unit_primes), str(non_unit_primes)))

    # 5. Exhaustive verification of the Radix-Difference Coincidence Multiplicity Lemma:
    #    For every b >= 2, Q_val >= 1, G >= 1 (integral multipliers 1 <= g <= G):
    #    #{j : exists i<j, integral 1<=g<=G, b^j - b^i = g*Q_val} <= floor(log_b(G)) + 2
    #    #{(i,j) : 0<=i<j, integral 1<=g<=G, b^j - b^i = g*Q_val} <= (floor(log_b(G)) + 2)^2
    #    Deduplicated Q list (17 original distinct values, plus Q=1 and G=1 edge cases).
    mult_cases = 0
    orig_cases = 0
    max_j_slack = 1000
    max_pair_ratio_num = 0
    max_pair_ratio_den = 1
    orig_Q_list = [
        Q[2], Q[3], Q[4], Q[5], Q[6],
        49, 343, 2401, 16807,
        11, 121, 1331, 13, 169,
        49 * 3, 343 * 5, 7 * 7 * 11,
    ]
    check(len(orig_Q_list) == 17 and len(set(orig_Q_list)) == 17, "17 distinct Q values in original grid")
    test_Q_list = [1] + orig_Q_list
    check(len(set(test_Q_list)) == 18, "18 distinct Q values including Q=1")
    seen_triples = set()
    for b in (2, 3, 4, 6, 7, 10, 11, 13):
        for Qv in test_Q_list:
            for G in (1, 10, 100, 1000, 10000):
                triple = (b, Qv, G)
                check(triple not in seen_triples, "distinct (b,Q,G) triple")
                seen_triples.add(triple)
                # Factor Qv = Qp * Qpp with Qp | b^inf, gcd(Qpp, b) = 1
                Qp = 1
                Qpp = Qv
                while True:
                    g_cb = math.gcd(Qpp, b)
                    if g_cb == 1:
                        break
                    Qp *= g_cb
                    Qpp //= g_cb
                # Bounds on j: b^(j-1) <= G * Qv and b^j > Qv
                j_min = flog(b, Qv) + 1
                j_max = flog(b, G * Qv) + 1
                valid_js = set()
                valid_pairs = []
                # Least i0 with Qp | b^i0
                i0 = 0
                pw_i0 = 1
                while pw_i0 % Qp != 0:
                    pw_i0 *= b
                    i0 += 1
                for j in range(j_min, j_max + 1):
                    bj = ipow(b, j)
                    for i in range(i0, j):
                        diff = bj - ipow(b, i)
                        if diff % Qv == 0:
                            g_val = diff // Qv
                            if 1 <= g_val <= G:
                                valid_js.add(j)
                                valid_pairs.append((i, j))
                cap_j = flog(b, G) + 2
                cap_p = cap_j * cap_j
                check(len(valid_js) <= cap_j, "coincidence j multiplicity cap")
                check(len(valid_pairs) <= cap_p, "coincidence pair multiplicity cap")
                if cap_j - len(valid_js) < max_j_slack:
                    max_j_slack = cap_j - len(valid_js)
                if len(valid_pairs) * max_pair_ratio_den > max_pair_ratio_num * cap_p:
                    max_pair_ratio_num = len(valid_pairs)
                    max_pair_ratio_den = cap_p
                mult_cases += 1
                if Qv != 1 and G != 1:
                    orig_cases += 1

    check(mult_cases == 720 and orig_cases == 544 and len(seen_triples) == 720, "distinct triple counts")
    emit(
        "[C5] Radix-Difference Coincidence Multiplicity Lemma PASS: %d distinct (b,Q,G) triples "
        "(%d deduplicated grid + 176 Q=1/G=1 edge cases), min(cap_j - |J|)=%d, max(|pairs|/cap_j^2)=%d/%d"
        % (mult_cases, orig_cases, max_j_slack, max_pair_ratio_num, max_pair_ratio_den)
    )


# ============================================================================
# Section D: Base-2 Proxy Threshold Comparison & Linear-Combination Blowup
# ============================================================================

def floor_80th_root_scaled(n, num_log, den_log):
    """Exact floor((n * (num_log / den_log)^79)^(1/80)) via integer 80th powers."""
    rhs_num = n * ipow(num_log, 79)
    rhs_den = ipow(den_log, 79)
    lo_h = 1
    hi_h = n
    while lo_h < hi_h:
        mid = (lo_h + hi_h + 1) // 2
        if ipow(mid, 80) * rhs_den <= rhs_num:
            lo_h = mid
        else:
            hi_h = mid - 1
    return lo_h


def section_d_regime_map(A_fac, Q_fac, Q):
    # 1. Exact direct-spacing B3 constant C_0 for b=2, ell=2, alpha=1/2, D=1:
    #    theta = 1, c_* = min(1, theta/4) = 1/4, C_0 = max(600, (32/(alpha^2 * c_*^2))^(2/alpha)) = 2048^4 = 2^44.
    c0_b2_d1 = ipow(2048, 4)
    check(c0_b2_d1 == ipow(2, 44), "exact B3 C_0(ell=2, alpha=1/2, D=1) = 2^44")

    # Certify exact rational bracket on ln(10) strictly from certified e enclosure (zero floats!):
    # 2718281828 / 10^9 < A_fac/Q_fac < e < (A_fac+1)/Q_fac < 2718281829 / 10^9
    e_lo_9 = 2718281828
    e_hi_9 = 2718281829
    ten9 = ipow(10, 9)
    check(e_lo_9 * Q_fac < ten9 * A_fac, "e > 2.718281828")
    check(ten9 * (A_fac + 1) < e_hi_9 * Q_fac, "e < 2.718281829")
    # Certify 921/400 (= 2.3025) < ln(10) < 2303/1000 (= 2.303):
    # e^921 < 10^400 and 10^1000 < e^2303
    check(ipow(e_hi_9, 921) < ipow(10, 400 + 9 * 921), "921/400 < ln(10)")
    check(ipow(10, 1000 + 9 * 2303) < ipow(e_lo_9, 2303), "ln(10) < 2303/1000")

    # Proxy threshold comparison on candidate data at base-2 scales n = 10^5, 10^6, 10^12, 10^20
    # - Proxy tests for B3 use U = 2^d (d >= 0) with floor 600 and direct-spacing C_0 = 2^44;
    #   note greedy C(q_n) < (2/3)*2^d allows smaller U = (2/3)*2^d (verified at n=10^6, d=8 below).
    # - Regime 3 cubic proxy uses lower-bound index k_0 = floor(n/(2*L)), L = floor(log_2 n), z_0 = 4*k_0,
    #   verifying 2*k_0*bitlen(4*k_0) < 2*n - d so Q_{k_0}^2 < 2^(2n-d) (valid balance lower bound at d > 0).
    # - Reference 80th-root scales distinguish L = floor(log_2 n), true log_2 n, and E3b's natural ln n.
    check(600 * 512 * 9 < 3 * ipow(10, 6), "greedy U=(2/3)*2^8 at n=10^6 sits below 10^6 under 600*U*log2(2U)")
    emit("[D1] Base-2 proxy threshold comparison (candidate data, deficit d = 2n - t(n)):")
    for exp10 in (5, 6, 12, 20):
        n = ipow(10, exp10)
        L = flog(2, n)
        # Proxy test 1: 600 * 2^d * (d + 1) <= n (d >= 0; -1 means d=0 fails)
        d_p600 = -1
        if 600 <= n:
            d_p600 = 0
            while 600 * ipow(2, d_p600 + 1) * (d_p600 + 2) <= n:
                d_p600 += 1
            check(d_p600 < L - flog(2, L), "600-proxy strictly below L - floor(log_2 L)")
        # Proxy test 2: 2^44 * 2^d * (d + 1) <= n (d >= 0; -1 means d=0 fails)
        d_p44 = -1
        if c0_b2_d1 <= n:
            d_p44 = 0
            while c0_b2_d1 * ipow(2, d_p44 + 1) * (d_p44 + 2) <= n:
                d_p44 += 1
        # Proxy test 3: E3b cubic at k_0 = n // (2*L), z_0 = 4*k_0 (requires k_0 >= 4096)
        k0 = n // (2 * L)
        z0 = 4 * k0
        d_cub_k0 = -1
        if k0 >= 4096:
            rhs_cub = z0 * z0 * z0
            d_cub_k0 = flog(2, rhs_cub // 1024)
            # Certify Q_{k0}^2 <= (4*k0)^(2*k0) < 2^(2*k0*bitlen(z0)) < 2^(2*n - d_cub_k0)
            check(2 * k0 * z0.bit_length() < 2 * n - d_cub_k0, "k0 valid balance lower bound at positive d")
        # Scale A: floor((n * L^79)^(1/80))
        H_L = floor_80th_root_scaled(n, L, 1)
        # Scale B: floor((n * (log_2 n)^79)^(1/80)) via T/1000 < log_2 n < (T+1)/1000
        T_log2 = ipow(n, 1000).bit_length() - 1
        H_log2_lo = floor_80th_root_scaled(n, T_log2, 1000)
        H_log2_hi = floor_80th_root_scaled(n, T_log2 + 1, 1000)
        check(H_log2_lo == H_log2_hi, "exact floor((n*(log_2 n)^79)^(1/80)) endpoints agree")
        H_log2 = H_log2_lo
        # Scale C: floor((n * (ln n)^79)^(1/80)) via exp10*(921/400) < ln n < exp10*(2303/1000)
        H_ln_lo = floor_80th_root_scaled(n, exp10 * 921, 400)
        H_ln_hi = floor_80th_root_scaled(n, exp10 * 2303, 1000)
        check(H_ln_lo == H_ln_hi, "exact floor((n*(ln n)^79)^(1/80)) endpoints agree")
        H_ln = H_ln_lo
        sqrt_n = math.isqrt(n)
        check(H_ln < H_L < H_log2 < sqrt_n, "ordering H_ln < H_L < H_log2 < sqrt(n)")
        s_p600 = ("%2d" % d_p600) if d_p600 >= 0 else "--"
        s_p44 = ("%3d" % d_p44) if d_p44 >= 0 else " --"
        s_cub = ("%3d" % d_cub_k0) if d_cub_k0 >= 0 else " --"
        emit(
            "     n=10^%2d: L=%2d | 600-proxy=%s, 2^44-proxy=%s | cub(k0)=%s | "
            "H_ln=%3d, H_L=%3d, H_log2=%3d | isqrt(n)=%d"
            % (exp10, L, s_p600, s_p44, s_cub, H_ln, H_L, H_log2, sqrt_n)
        )

    # Crossover check at n = 10^60 (far below z = 10^389): H scales overtake cubic bound even for k <= n + 1
    n60 = ipow(10, 60)
    L60 = flog(2, n60)
    H_L_60 = floor_80th_root_scaled(n60, L60, 1)
    H_ln_60_lo = floor_80th_root_scaled(n60, 60 * 921, 400)
    H_ln_60_hi = floor_80th_root_scaled(n60, 60 * 2303, 1000)
    check(H_ln_60_lo == H_ln_60_hi, "H_ln(10^60) endpoints agree")
    z_max_60 = 4 * (n60 + 1)
    d_cub_upper_60 = flog(2, (z_max_60 * z_max_60 * z_max_60) // 1024)
    check(H_L_60 == 1047 and d_cub_upper_60 == 593 and H_ln_60_lo > d_cub_upper_60, "n=10^60 H_ln & H_L overtake cubic")
    emit(
        "     n=10^60 crossover: H_ln=%d, H_L=%d both > cubic upper bound %d (even at k=n+1), well below z=10^389"
        % (H_ln_60_lo, H_L_60, d_cub_upper_60)
    )

    # 2. Multi-step carry linear-combination blowup on literal e greedy edges (b in {2, 3})
    #    Distinguish distinct delayed edges (b, n, t, r) from signed (b, n, m, delta) tests.
    #    Also verify M4 binary u = 5 has H_5 = 6 and t(5) = 10 < 11 = 5 + H_5.
    digs2_small = certify_digits(2, 30, A_fac, Q_fac)
    h5 = 1
    while digs2_small[5 + h5] == digs2_small[5]:
        h5 += 1
    check(h5 == 6, "binary e has H_5 == 6")
    blowup_checked = 0
    distinct_edges = set()
    bin_edges = set()
    ter_edges = set()
    for b in (2, 3):
        s = b - 1
        P_arr = [0] * 220
        is_hit = [False] * 220
        pw = 1
        for j in range(220):
            qj = s * pw
            P, rlo, rhi = nearest_int_and_bounds(qj, A_fac, Q_fac)
            alo, ahi = abs_bounds(rlo, rhi)
            P_arr[j] = P
            hit_lo = (b + 1) * alo >= Q_fac
            hit_hi = (b + 1) * ahi >= Q_fac
            check(hit_lo == hit_hi, "blowup hit check")
            is_hit[j] = hit_lo
            pw *= b

        if b == 2:
            t5 = 5
            while not is_hit[t5]:
                t5 += 1
            check(t5 == 10 and t5 < 5 + h5, "M4: binary u=5 has H_5=6, t(5)=10 < 11")

        for n in range(30, 151):
            t = n
            while not is_hit[t]:
                t += 1
            for m_sh in (1, 2):
                r = t + m_sh
                qn = s * ipow(b, n)
                qr = s * ipow(b, r)
                # Compute |R_n| and |R_r| directly
                _, rn_lo, rn_hi = nearest_int_and_bounds(qn, A_fac, Q_fac)
                _, rr_lo, rr_hi = nearest_int_and_bounds(qr, A_fac, Q_fac)
                # Only test delayed hits where t > n and |R_r| < |R_n|/4
                rn_alo, rn_ahi = abs_bounds(rn_lo, rn_hi)
                rr_alo, rr_ahi = abs_bounds(rr_lo, rr_hi)
                if t <= n or 4 * rr_ahi >= rn_alo:
                    continue
                for delta in (-3, -2, -1, 1, 2, 3):
                    q_lin = qr - delta * qn
                    check(q_lin > 0 and 4 * q_lin >= qr, "positive q_lin with delayed edge")
                    P_lin = P_arr[r] - delta * P_arr[n]
                    _, nl_lo, nl_hi = nearest_int_and_bounds(q_lin, A_fac, Q_fac)
                    c_lo_abs, _ = abs_bounds(nl_lo, nl_hi)
                    # Check C(q_lin) = q_lin * ||q_lin * e|| against b^(n + m_sh) when |delta*R_n| + |R_r| < 1/4
                    if 4 * abs(delta) * rn_ahi + 4 * rr_ahi < Q_fac:
                        bnm = ipow(b, n + m_sh)
                        check(
                            4 * (b + 1) * q_lin * c_lo_abs > abs(delta) * s * bnm * Q_fac,
                            "linear-combination exponential blowup C(q_lin) >> |delta|*b^(n+m)",
                        )
                        check(q_lin * c_lo_abs > n * Q_fac, "C(q_lin) exceeds B3 cutoff")
                        blowup_checked += 1
                        edge_key = (b, n, t, r)
                        distinct_edges.add(edge_key)
                        if b == 2:
                            bin_edges.add(edge_key)
                        else:
                            ter_edges.add(edge_key)

    check(
        blowup_checked == 32 and len(distinct_edges) == 11 and len(bin_edges) == 4 and len(ter_edges) == 7,
        "D2 exact distinct edges=11 (4 binary, 7 ternary) across 32 signed tests",
    )
    emit(
        "[D2] Multi-step carry blowup PASS: %d signed (b,n,m,delta) tests across %d distinct delayed edges "
        "(%d binary, %d ternary) + M4 u=5 check (H_5=6, t(5)=10<11)"
        % (blowup_checked, len(distinct_edges), len(bin_edges), len(ter_edges))
    )


# ============================================================================
# Section E: Exact 2-Adic Isometry Theorem, Mod-2^m Bijection, Hensel Witnesses,
#            and Q_k Bit-Run Statistics (k <= 500)
# ============================================================================

def poly_mul(a, b):
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            if y != 0:
                res[i + j] += x * y
    return res


def poly_add(a, b):
    n = max(len(a), len(b))
    res = [Fraction(0)] * n
    for i in range(len(a)):
        res[i] += a[i]
    for i in range(len(b)):
        res[i] += b[i]
    return res


def eval_Q_mod_2pow(k, m_bits):
    """Exact Q_k mod 2^m_bits using the 2-adic series (-1)^k * S(k) truncated at n_cut
    where B_n = floor(n/2) + s_2(n) >= m_bits for all n > n_cut.
    Uses exact integer modular arithmetic (dividing out odd parts via pow(..., -1, 2^m)).
    """
    # For n >= 2*m_bits, floor(n/2) >= m_bits and s_2(n) >= 1, so B_n >= m_bits + 1.
    # More tightly, find smallest n_start with floor(n/2) >= m_bits: n_start = 2*m_bits.
    n_cut = 2 * m_bits
    mod = ipow(2, m_bits)
    # Accumulate in mod 2^(m_bits + extra) to handle divisions by 2^v2(n!) cleanly!
    # Max v2(n!) for n <= n_cut is n_cut.
    work_bits = m_bits + n_cut + 2
    work_mod = ipow(2, work_bits)
    total = 0
    fact_odd = 1
    fact_v2 = 0
    for n in range(n_cut + 1):
        if n >= 1:
            vn = v2(n)
            fact_v2 += vn
            fact_odd = (fact_odd * (n >> vn)) % work_mod
        # Compute prod_{u=1-n}^n (k + u) mod work_mod
        prod = 1
        for u in range(1 - n, n + 1):
            prod = (prod * ((k + u) % work_mod)) % work_mod
        # Divide prod by 2^fact_v2 (must be exact!)
        check(prod % ipow(2, fact_v2) == 0, "exact 2-part division in S(k)")
        prod >>= fact_v2
        inv_odd = pow(fact_odd, -1, work_mod)
        term = (prod * inv_odd) % work_mod
        if n % 2 == 1:
            total = (total - term) % work_mod
        else:
            total = (total + term) % work_mod
    if k % 2 == 1:
        total = (-total) % work_mod
    return total % mod


def section_e_2adic_isometry_and_bitruns(Q):
    # 1. Symbolic polynomial proof certificate for Exact 2-Adic Isometry Theorem:
    #    f_rho(t) = (-1)^rho * S(4t + rho) = sum_{n>=0} T_{rho,n}(t)
    #    Check B_n = floor(n/2) + s_2(n) >= 4 for all 5 <= n <= 500
    for n in range(5, 501):
        bn = (n // 2) + s2_popcount(n)
        check(bn >= 4, "B_n >= 4 for n >= 5")
        # Also verify Legendre identity v_2(n!) == n - s_2(n) for n <= 100
        if n <= 100:
            check(v2(math.factorial(n)) == n - s2_popcount(n), "Legendre formula")

    # Compute P_rho(t) = sum_{n=0}^4 T_{rho,n}(t) in exact Fraction arithmetic
    # AND cross-check min v_2(T_{rho,n,j}) >= 4 for 5 <= n <= 10
    p_summary = []
    for rho in range(4):
        sg_rho = 1 if rho % 2 == 0 else -1
        P_poly = [Fraction(0)]
        for n in range(11):
            sg_n = 1 if n % 2 == 0 else -1
            term = [Fraction(sg_rho * sg_n, math.factorial(n))]
            for u in range(1 - n, n + 1):
                term = poly_mul(term, [Fraction(rho + u), Fraction(4)])
            if n <= 4:
                P_poly = poly_add(P_poly, term)
            else:
                for coeff in term:
                    if coeff != 0:
                        check(v2_frac(coeff) >= 4, "tail term v_2 >= 4 for n >= 5")
        # Certify exact isometry conditions on P_poly:
        eps_rho = 1 if rho in (0, 1) else 7
        check(P_poly[0].denominator == 1 and P_poly[0].numerator % 8 == eps_rho, "constant term mod 8")
        check(v2_frac(P_poly[1]) == 3, "linear term v_2 == 3")
        min_higher_v2 = 999
        for j in range(2, len(P_poly)):
            if P_poly[j] != 0:
                vj = v2_frac(P_poly[j])
                check(vj >= 4, "higher coeff v_2 >= 4")
                if vj < min_higher_v2:
                    min_higher_v2 = vj
        p_summary.append((rho, P_poly[0].numerator, P_poly[1].numerator, min_higher_v2))

    emit("[E1] 2-Adic Isometry truncated-polynomial certificate PASS (rho, p0, p1, min_{j>=2} v2(pj)): " + str(p_summary))

    # 2. Verify v_2(Q_k - Q_l) == 1 + v_2(k - l) for ALL 0 <= l < k <= 500 with k == l (mod 4)
    iso_pairs = 0
    for rho in range(4):
        idx = list(range(rho, 501, 4))
        for a_i in range(len(idx)):
            l_val = idx[a_i]
            Ql = Q[l_val]
            for b_i in range(a_i + 1, len(idx)):
                k_val = idx[b_i]
                check(v2(Q[k_val] - Ql) == 1 + v2(k_val - l_val), "2-adic isometry pair")
                iso_pairs += 1

    # 3. Verify exact single-column +-1 valuation law for ALL 2 <= k <= 500
    for k in range(2, 501):
        if k % 4 in (0, 1):
            check(Q[k] % 8 == 1, "Q_k == 1 mod 8")
            check(v2(Q[k] - 1) == 2 + v2(k // 2), "v2(Q_k - 1) == 2 + v2(floor(k/2))")
            check(v2(Q[k] + 1) == 1, "v2(Q_k + 1) == 1")
        else:
            check(Q[k] % 8 == 7, "Q_k == 7 mod 8")
            check(v2(Q[k] + 1) == 2 + v2(k // 2 + 1), "v2(Q_k + 1) == 2 + v2(floor(k/2)+1)")
            check(v2(Q[k] - 1) == 1, "v2(Q_k - 1) == 1")

    emit("[E2] Isometry & single-column +-1 law PASS: %d mod-4 pairs (k<=500) + 499 single-column checks" % iso_pairs)

    # 4. Verify mod-2^m bijection on each mod-4 class for m = 3..10 (direct recurrence mod 2^10)
    mod10 = ipow(2, 10)
    Q_m10 = [1, 1]
    for k in range(1, 2048):
        Q_m10.append(((4 * k + 2) * Q_m10[-1] + Q_m10[-2]) % mod10)
    for m in range(3, 11):
        modm = ipow(2, m)
        n_steps = ipow(2, m - 3)
        for rho in range(4):
            eps_r = 1 if rho in (0, 1) else 7
            seen = set()
            for t in range(n_steps):
                val = Q_m10[4 * t + rho] % modm
                check(val % 8 == eps_r, "mod-2^m image class")
                seen.add(val)
            check(len(seen) == n_steps, "exact mod-2^m bijection on mod-4 class")
            # Also check exact period 2^(m-3) in t (i.e. period 2^(m-1) in k)
            for t in range(min(n_steps, 32)):
                check(Q_m10[4 * (t + n_steps) + rho] % modm == Q_m10[4 * t + rho] % modm, "exact period 2^(m-1)")

    # 5. Cross-check eval_Q_mod_2pow against actual Q_k for k = 0..60 at m_bits = 40,
    #    then Hensel-lift explicit witnesses k0 (Q_{k0} == 9 mod 2^40: 36 zero bits [4..39])
    #    and k1 (Q_{k1} == -9 mod 2^40: 36 one bits [4..39])!
    mod40 = ipow(2, 40)
    for k in range(61):
        check(eval_Q_mod_2pow(k, 40) == Q[k] % mod40, "series eval_Q_mod_2pow matches recurrence")

    def hensel_lift(rho, target_mod40):
        # Solve Q_{4t + rho} == target_mod40 (mod 2^40), bit by bit for bit b = 0..36
        t = 0
        for bit in range(37):
            m_cur = bit + 4
            mod_cur = ipow(2, m_cur)
            val = eval_Q_mod_2pow(4 * t + rho, m_cur)
            if val != target_mod40 % mod_cur:
                t |= ipow(2, bit)
            val2 = eval_Q_mod_2pow(4 * t + rho, m_cur)
            check(val2 == target_mod40 % mod_cur, "Hensel lift step")
        k_sol = 4 * t + rho
        check(eval_Q_mod_2pow(k_sol, 40) == target_mod40 % mod40, "Hensel lift final mod 2^40")
        return k_sol

    k_zero_run = hensel_lift(0, 9)
    k_one_run = hensel_lift(2, mod40 - 9)
    # Also compute second-column centered residues Q_{k+1} mod 2^40 (determined by k mod 2^39)
    # and check the rho=0, t=0, target=1 preimage (C1).
    half40 = mod40 >> 1
    q_zero_next = eval_Q_mod_2pow(k_zero_run + 1, 40)
    if q_zero_next > half40:
        q_zero_next -= mod40
    q_one_next = eval_Q_mod_2pow(k_one_run + 1, 40)
    if q_one_next > half40:
        q_one_next -= mod40
    check(q_zero_next == 49449855433, "second column Q_{k_zero_run+1} centered mod 2^40")
    check(q_one_next == -478515202121, "second column Q_{k_one_run+1} centered mod 2^40")
    check(eval_Q_mod_2pow(0, 40) == 1, "C1 direct check: rho=0, t=0 gives target 1")
    emit(
        "[E3] Mod-2^m bijection (m=3..10) & free-index mod-2^40 Hensel witnesses PASS: "
        "k=%d -> (Q_k,Q_{k+1})==(9,%d); k=%d -> (Q_k,Q_{k+1})==(-9,%d) mod 2^40"
        % (k_zero_run, q_zero_next, k_one_run, q_one_next)
    )

    # 6. Exact 2-adic bit-run & centered-residue drop statistics of Q_2..Q_500
    #    Include explicit m5 bridge for 41 <= k <= 500:
    #    - exact balance range v+w in [vw_min_k, vw_max_k] (total [485, 9544]),
    #    - OB-15 all-start cap + w >= v/2 forces 3 <= g <= g_max_k <= bl (upper scan endpoint),
    #    - g - h >= floor((bl - 1)/9) - 2 >= floor((bl - 1)/16) - 2, strictly above best_r_k by >= 3.
    tot_bits = 0
    max_run_info = (0, 0, 0, 0, 0, "")
    max_drop_info = (0, 0, 0, 0)
    lam_half_pass_from_41 = 0
    vw_global_min = None
    vw_global_max = None
    for k in range(2, 501):
        q = Q[k]
        bl = q.bit_length()
        tot_bits += bl
        # Scan all maximal equal-bit runs in binary string
        s = bin(q)[2:]
        i = 0
        best_r_k = 0
        while i < bl:
            j = i
            while j < bl and s[j] == s[i]:
                j += 1
            r = j - i
            if r > best_r_k:
                best_r_k = r
            if r > max_run_info[0]:
                max_run_info = (r, k, bl, bl - j, bl - 1 - i, s[i])
            i = j
        # Exact centered-residue drop g - bit_length(|r|) for all 3 <= g <= bl
        best_drop_k = 0
        for g in range(3, bl + 1):
            modg = ipow(2, g)
            rem = q & (modg - 1)
            if rem > (modg >> 1):
                rem -= modg
            drop = g - abs(rem).bit_length()
            if drop > best_drop_k:
                best_drop_k = drop
            if drop > max_drop_info[0]:
                max_drop_info = (drop, k, g, bl)
        check(best_drop_k <= best_r_k, "centered drop <= max equal-bit run")
        # Explicit m5 finite bridge for 41 <= k <= 500 at lambda = 1/2
        if k >= 41:
            qk_sq = q * q
            qk1_sq = Q[k + 1] * Q[k + 1]
            # Exact integer range for v + w with Q_k^2 <= 2^(v+w) < Q_{k+1}^2 (Q_k^2 odd > 1)
            vw_min_k = qk_sq.bit_length()
            vw_max_k = qk1_sq.bit_length() - 1
            check(ipow(2, vw_min_k - 1) < qk_sq <= ipow(2, vw_min_k), "exact vw_min_k")
            check(ipow(2, vw_max_k) < qk1_sq <= ipow(2, vw_max_k + 1), "exact vw_max_k")
            if k == 41:
                vw_global_min = vw_min_k
            if k == 500:
                vw_global_max = vw_max_k
            # w <= v+1 gives v >= ceil((vw_min_k - 1)/2) >= 242, so u >= 120 > 5 (OB-15 cap applies).
            # w >= v/2 gives 3*v <= 2*(v+w) <= 2*vw_max_k; g <= (v+1)/2 gives g <= g_max_k.
            v_min_k = vw_min_k // 2
            check(v_min_k >= 242, "v large enough for OB-15 all-start cap u > 5")
            v_max_k = (2 * vw_max_k) // 3
            g_max_k = (v_max_k + 1) // 2
            check(3 <= g_max_k <= bl, "m5 upper endpoint: all lambda=1/2 g lie in [3, bl]")
            # Sharp lower bound floor((bl-1)/9) - 2 and coded conservative bound floor((bl-1)/16) - 2
            needed_16 = (bl - 1) // 16 - 2
            needed_9 = (bl - 1) // 9 - 2
            check(needed_9 > needed_16, "sharp 1/9 threshold exceeds 1/16 threshold")
            check(best_r_k + 3 <= needed_16, "even longest run >= 3 below coded threshold")
            check(best_drop_k < needed_16 and best_drop_k < needed_9, "Prop 5.2(3) lambda=1/2 ruled out for 41<=k<=500")
            lam_half_pass_from_41 += 1

    check(tot_bits == 1102734, "total bits Q_2..Q_500 == 1102734")
    check(max_run_info[0] == 19 and max_run_info[1] == 301, "max run == 19 at k=301")
    check(max_drop_info == (19, 301, 337, 2646), "max centered drop == 19 at k=301, g=337")
    check(vw_global_min == 485 and vw_global_max == 9544, "exact v+w range [485, 9544]")
    check(lam_half_pass_from_41 == 460, "all 460 indices 41<=k<=500 exclude lambda=1/2")
    emit(
        "[E4] Q_2..Q_500 bit-run stats PASS: total_bits=%d, max_run=%d at k=%d (bl=%d, bits=[%d..%d], bit='%s'), "
        "max_centered_drop=%d at (k=%d,g=%d), 460/460 indices k in [41..500] (v+w in [%d..%d], 3<=g<=bl certified) "
        "exclude Prop 5.2(3) at lambda=1/2"
        % (
            tot_bits, max_run_info[0], max_run_info[1], max_run_info[2],
            max_run_info[3], max_run_info[4], max_run_info[5],
            max_drop_info[0], max_drop_info[1], max_drop_info[2],
            vw_global_min, vw_global_max,
        )
    )


# ============================================================================
# Section F: Countermodels & Barriers (E3b x_*, E3a Hybrid Control, Fibonacci Word)
# ============================================================================

def section_f_countermodels(A_fac, Q_fac, Q, E):
    # 1. E3b x_* sparse-packet control (b in {2, 3}, 320 <= j < 600)
    #    r_0 = 33/32, h_j = floor(log_{33/32}(j)), m_j = j - h_j, a_j = floor(c * (33/32)^h_j * 2^m_j)
    #    p_j = a_j + floor(sqrt(a_j))
    for b, c_num, c_den in ((2, 6, 5), (3, 3, 4)):
        h_j = 0
        num33 = 1
        den32 = 1
        p_list = []
        a_list = []
        m_list = []
        doublings = 0
        resets = 0
        for j in range(1, 601):
            # Maintain h_j = max{h >= 0 : (33/32)^h <= j}
            while num33 * 33 <= j * den32 * 32:
                num33 *= 33
                den32 *= 32
                h_j += 1
            if j >= 320:
                m_j = j - h_j
                a_j = (c_num * num33 * ipow(2, m_j)) // (c_den * den32)
                p_j = a_j + math.isqrt(a_j)
                a_list.append(a_j)
                p_list.append(p_j)
                m_list.append(m_j)
        for idx in range(len(p_list) - 1):
            aj = a_list[idx]
            pj = p_list[idx]
            pj1 = p_list[idx + 1]
            def_j = 2 * pj - pj1
            if m_list[idx + 1] == m_list[idx] + 1:
                doublings += 1
                # On doublings: 2*p_j - p_{j+1} = (2 - sqrt(2))*sqrt(a_j) + O(1) > (1/2)*sqrt(a_j)
                sq = math.isqrt(aj)
                check(2 * def_j > sq, "x_* doubling deficit > (1/2)*sqrt(a_j)")
                # Verify def_j strictly exceeds BOTH log_b(p_j) (Regime 2) AND H_int(p_j) (Regime 3)!
                lb_p = flog(b, pj) + 1
                check(def_j > 10 * lb_p, "x_* escapes Regime 2 logarithmically")
                # Check def_j^80 > p_j * (bitlen(p_j))^79 > p_j * (log_2 p_j)^79 > p_j * (ln p_j)^79
                # (strictly stronger than E3b's natural-log H(p_j) = p_j^(1/80)(ln p_j)^(79/80))
                l2_p = pj.bit_length()
                check(ipow(def_j, 80) > pj * ipow(l2_p, 79), "x_* strictly escapes E3b H(n) strip")
            else:
                resets += 1
                check(def_j * 4 > aj, "x_* reset deficit >> a_j")
        check(doublings > 250 and resets > 10, "x_* has both doublings and resets")
    emit("[F1] E3b x_* sparse-packet control PASS (b in {2,3}, 320<=j<600): all doubling deficits > sqrt(a_j)/2 >> H(p_j) >> log_b(p_j)")

    # 2. E3a hybrid control: copies first 400 binary bits of e, then geometric lambda=1/2 runs
    digs2 = certify_digits(2, 450, A_fac, Q_fac)
    # Build hybrid bit stream of length 1400
    hyb = list(digs2[:400])
    # Position 400 is 1-based digit d_400 = hyb[399]; flip at t = 400 and run g = ceil(t/2) repeatedly
    cur_t = 400
    cur_bit = 1 - hyb[399]
    while len(hyb) < 1400:
        g_len = (cur_t + 1) // 2
        hyb.extend([cur_bit] * g_len)
        cur_t += g_len
        cur_bit = 1 - cur_bit
    # Extract literal changes of hybrid stream up to t <= 900
    changes = []
    for t in range(1, 900):
        if hyb[t - 1] != hyb[t]:
            changes.append(t)
    # Build exact F_t, P_j, q_j, check all internal identities + e's Pade box!
    F_hyb = 2  # floor(2^0 * e) = 2
    F_map = {0: 2}
    for pos in range(1, len(hyb) + 1):
        F_hyb = 2 * F_hyb + hyb[pos - 1]
        F_map[pos] = F_hyb

    first_box_fail = None
    last_box_pass = None
    internal_checked = 0
    shadow_checked = 0
    for idx in range(len(changes) - 1):
        t = changes[idx]
        t_next = changes[idx + 1]
        g = t_next - t
        a = hyb[t]  # d_{t+1}
        a_next = hyb[t_next]
        q = ipow(2, t)
        P = F_map[t] + a
        q_next = ipow(2, t_next)
        P_next = F_map[t_next] + a_next
        # Internal identities (E3a Lemma 1.1 & 3.4):
        check(P % 2 == 1, "hybrid odd P_j")
        check(ipow(2, g) * P == F_map[t_next] + a, "hybrid Lemma 1.1(1)")
        c_corr = P_next - ipow(2, g) * P
        check(c_corr == a_next - a and abs(c_corr) == 1, "hybrid unit alternating correction")
        # Balanced index k for (t, g)
        rhs = ipow(2, t + g)
        k = 1
        while Q[k + 1] * Q[k + 1] <= rhs:
            k += 1
        sg = 1 if k % 2 == 0 else -1
        al = sg * (q * E[k + 1] - P * Q[k + 1])
        be = sg * (P * Q[k] - q * E[k])
        check(2 * q == al * Q[k] + be * Q[k + 1], "hybrid denom identity")
        check(2 * P == al * E[k] + be * E[k + 1], "hybrid num identity")
        # Shadow congruence for next change (E3a Prop 5.2(1)):
        if idx + 2 < len(changes):
            g_n = changes[idx + 2] - t_next
            rhs_n = ipow(2, t_next + g_n)
            kn = 1
            while Q[kn + 1] * Q[kn + 1] <= rhs_n:
                kn += 1
            sgn = 1 if kn % 2 == 0 else -1
            al_n = sgn * (q_next * E[kn + 1] - P_next * Q[kn + 1])
            be_n = sgn * (P_next * Q[kn] - q_next * E[kn])
            mod_g = ipow(2, g)
            check((be_n - sgn * c_corr * Q[kn]) % mod_g == 0, "hybrid Prop 5.2 shadow beta'")
            check((al_n + sgn * c_corr * Q[kn + 1]) % mod_g == 0, "hybrid Prop 5.2 shadow alpha'")
            shadow_checked += 1
        # Test e's Pade box (Theorem 4.1): |be|^2 < 9 * 2^(t-g) and |al|^2 < (4k+4)^2 * 2^(t-g)
        if t >= g:
            btg = ipow(2, t - g)
            in_box = (be * be < 9 * btg) and (al * al < (4 * k + 4) * (4 * k + 4) * btg)
        else:
            bgt = ipow(2, g - t)
            in_box = (be * be * bgt < 9) and (al * al * bgt < (4 * k + 4) * (4 * k + 4))
        if in_box:
            last_box_pass = (t, g, k)
        elif first_box_fail is None:
            first_box_fail = (t, g, k)
        internal_checked += 1

    check(internal_checked == 200 and shadow_checked == 199, "F2 counts: 200 internal rows, 199 shadow pairs")
    check(last_box_pass[:2] == (399, 1), "hybrid stays in box through (399, 1)")
    check(first_box_fail == (400, 200, 48), "hybrid first leaves box at (400, 200, 48)")
    emit(
        "[F2] E3a hybrid control PASS: %d internal change rows (t<900) and %d successor shadow pairs obey all identities; "
        "last_in_box=%s, first_box_fail=%s"
        % (internal_checked, shadow_checked, str(last_box_pass), str(first_box_fail))
    )

    # 3. Fibonacci word comparison (E2 sec. 3.6): count pairs (i, j) with j <= 1200, i^2 >= j, L(i, j) >= j
    digs2_1260 = certify_digits(2, 1260, A_fac, Q_fac)
    e_bin_pairs = {300: 0, 600: 0, 1200: 0}
    for j in range(2, 1201):
        i_min = math.isqrt(j)
        if i_min * i_min < j:
            i_min += 1
        for i in range(i_min, j):
            L = 0
            while digs2_1260[i + L] == digs2_1260[j + L]:
                L += 1
                check(j + L < len(digs2_1260), "binary e 1260 buffer")
            if L >= j:
                for cut in (300, 600, 1200):
                    if j <= cut:
                        e_bin_pairs[cut] += 1
    check(e_bin_pairs[300] == 0 and e_bin_pairs[600] == 0 and e_bin_pairs[1200] == 0, "binary e has 0 pairs")
    fa, fb = "0", "01"
    while len(fb) < 2500:
        fa, fb = fb, fb + fa
    fib_pairs = {300: 0, 600: 0, 1200: 0}
    for j in range(2, 1201):
        i_min = math.isqrt(j)
        if i_min * i_min < j:
            i_min += 1
        for i in range(i_min, j):
            if fb[i : i + j] == fb[j : j + j]:
                for cut in (300, 600, 1200):
                    if j <= cut:
                        fib_pairs[cut] += 1
    check(fib_pairs[300] == 112 and fib_pairs[600] == 212 and fib_pairs[1200] == 556, "Fibonacci pair counts")
    emit("[F3] Fibonacci word comparison PASS: pairs with i^2>=j, L>=j through (300,600,1200) = (112, 212, 556) vs binary e = (0, 0, 0)")


def main():
    section_a_self_audit()
    A_fac, Q_fac = build_e_enclosure(2200)
    Q, E = build_pade_columns(505)
    section_b_pade_floor_and_coupling(A_fac, Q_fac, Q, E)
    section_c_all_lags_and_coincidences(A_fac, Q_fac, Q)
    section_d_regime_map(A_fac, Q_fac, Q)
    section_e_2adic_isometry_and_bitruns(Q)
    section_f_countermodels(A_fac, Q_fac, Q, E)
    emit("TOTAL exact checks: %d" % CHECKS)
    payload = ("\n".join(OUT_LINES) + "\n").encode("ascii")
    sys.stdout.buffer.write(payload)


if __name__ == "__main__":
    main()
