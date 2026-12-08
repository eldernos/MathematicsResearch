"""Exact zero-float verifier for Phase 56 Wave I Lane W1-W (Campaigns F.2 & F.3).

Audits:
  Audit 0: Embedded AST & syntax audit (zero float/complex, zero ast.Div,
           zero ast.Pow, zero built-in pow, zero assert, stdlib allowlist,
           plus 10 injected negative controls).
  Audit 1: Theorem 1 — Exact 3-distance Farey bijection, deterministic
           irrational Farey trapping on B_>(Q, M) = {G_M(y) > 1/Q} at
           M = b*Q - b (exact M_Farey^irr(2, Q) = 2*Q - 2 for all Q >= 2),
           M < Q rejection, sharpness witnesses at M = 2*Q - 3 and general
           b*(Q - 2) lower bounds, plus exact caps for (3,3):5, (3,9):22,
           (4,4):10, (4,16):57.
  Audit 2: Theorem 2 — Universal all-base Ping-Pong Farey Bridge lower bounds
           (Empty Bridge Lemma, dyadic/base-b descents, Zone B safety, full
           step-by-step intermediate iterate replay of both closed return
           bands K0_tilde, K1_tilde onto W_bar, nonpositive-cap edge check,
           Fermat-type lifting p1|(b^2+1), p2|(b^4+1) for b = 2..10, explicit
           pairs in bases 2, 3, 4, 5, and alignment separation
           M_opt(4, 1) = 6 > 3 = M_opt(2, 2)).
  Audit 3: Theorem 3 — Exact binary word-recurrence optima catalog:
           cross-check exact integer-key Markov SCC engine against Fraction on
           L = 1..4; exhaustive per-word optima for all 2^L words at L = 1..5
           (with complement symmetry and boundary-flip reduction); exact global
           M_opt(2, 6) = 89 directly across ALL 64 words (confirming tie set
           {0, 19, 44, 63}); exact code-0 optima through L = 8 (1, 3, 7, 17,
           41, 89, 195, 419) and exact 139*195 == 1 (mod 224) witness.
  Audit 4: Theorem 4 (Campaign F.3 Option C) — Sharp discrete T-point
           Cramer-von Mises / LeVeque-Jensen inequality psi_T(d) (attainment,
           exact algebraic identity T^3*(psi_T(d) - d^3) = T - z - 4r(1-r)(1-2r),
           tightening base-3 p = 29 to < 331/1000), exact refutation of the
           uniform 1-block average criterion at p = 23 via u0 = 9/1150
           (avg_D = 10437/29095 > 1/3 while min_D = 1432/6325 < 1/3), and
           complete rational enumeration over all 604 reduced a/q (q <= 44).
"""

import ast
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path


CHECKS = 0


def check(ok, message):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise ValueError(message)


def int_pow(base, exp):
    check(isinstance(exp, int) and exp >= 0, "int_pow requires nonnegative int exp")
    res = 1
    cur = base
    e = exp
    while e > 0:
        if e & 1:
            res *= cur
        cur *= cur
        e >>= 1
    return res


def mod_pow(base, exp, mod):
    check(isinstance(exp, int) and exp >= 0 and mod > 0, "mod_pow domain")
    res = 1 % mod
    cur = base % mod
    e = exp
    while e > 0:
        if e & 1:
            res = (res * cur) % mod
        cur = (cur * cur) % mod
        e >>= 1
    return res


def mod_inv(a, mod):
    check(mod > 0 and gcd(a, mod) == 1, "mod_inv requires coprime modulus")
    t, new_t = 0, 1
    r, new_r = mod, a % mod
    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r
    check(r == 1, "mod_inv gcd check")
    return t % mod


def frac_div(x, y):
    check(y != 0, "frac_div nonzero denominator")
    return F(x.numerator * y.denominator, x.denominator * y.numerator)


def floor_frac(x):
    return x.numerator // x.denominator


# ---------------------------------------------------------------------------
# Audit 0: Embedded AST & Syntax Audit
# ---------------------------------------------------------------------------

def audit_source(source):
    safe_imports = {"ast", "fractions", "math", "pathlib", "sys"}
    forbidden_names = {
        "float", "complex", "eval", "exec", "compile",
        "__debug__", "__import__", "pow",
    }
    tree = ast.parse(source)
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, (ast.Assert, ast.Div, ast.Pow)):
            raise ValueError("forbidden AST node: " + type(node).__name__)
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname in {"float", "complex"}:
                raise ValueError("forbidden literal type: " + tname)
        if isinstance(node, ast.Import):
            for item in node.names:
                if item.name not in safe_imports:
                    raise ValueError("forbidden import: " + item.name)
        if isinstance(node, ast.ImportFrom):
            if node.module not in safe_imports:
                raise ValueError("forbidden import from: " + str(node.module))
        if isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise ValueError("forbidden name: " + node.id)
        if isinstance(node, ast.Attribute):
            if node.attr in forbidden_names:
                raise ValueError("forbidden attribute: " + node.attr)
    return node_count


def run_audit_0():
    src = Path(__file__).read_bytes()
    nodes = audit_source(src)
    check(nodes > 100, "nonempty AST")
    negatives = (
        "1.0", "1j", "x / y", "x /= y", "assert False",
        "float(1)", "complex(1)", "2 ** -1", "pow(2, -1)", "x.float",
    )
    for snippet in negatives:
        rejected = False
        try:
            audit_source(snippet)
        except ValueError:
            rejected = True
        check(rejected, "negative control not rejected: " + snippet)
    return nodes, len(negatives)


# ---------------------------------------------------------------------------
# Audit 1: Theorem 1 — Sharp All-Base Farey Gap Theorem (M = b*Q - b)
# ---------------------------------------------------------------------------

def farey_sequence(M):
    pts = {F(0, 1), F(1, 1)}
    for s in range(1, M + 1):
        for a in range(1, s):
            if gcd(a, s) == 1:
                pts.add(F(a, s))
    return sorted(pts)


def exact_open_bad_components(Q, M):
    """Exact connected components of the open non-useful set B_>(Q, M).

    B_>(Q, M) := {y in R/Z : G_M(y) > 1/Q}. Its intersection with (R\\Q)/Z
    equals B^irr(Q, M) = {y irrational : G_M(y) >= 1/Q}.
    """
    fs = farey_sequence(M)
    invQ = F(1, Q)
    raw = []
    bijection_checked = 0
    for L, R in zip(fs, fs[1:]):
        a, s = L.numerator, L.denominator
        c, t = R.numerator, R.denominator
        check(c * s - a * t == 1 and s + t >= M + 1, "Farey neighbor invariant")
        # Independently verify the 3-line gap bijection at midpoint for small M
        if M <= 32:
            mid = (L + R) * F(1, 2)
            pts = sorted((m * mid) % 1 for m in range(M + 1))
            gaps = [v - u for u, v in zip(pts, pts[1:] + [pts[0] + 1])]
            u_val = s * mid - a
            v_val = c - t * mid
            expected_gaps = sorted(
                [u_val] * (M + 1 - s)
                + [v_val] * (M + 1 - t)
                + [u_val + v_val] * (s + t - (M + 1))
            )
            check(sorted(gaps) == expected_gaps, "3-distance exact multiset identity")
            check(len(expected_gaps) == M + 1, "3-distance total count")
            bijection_checked += 1
        lines = []
        if M + 1 - s > 0:
            lines.append((s, -a, F(0, 1), F(1, t)))
        if M + 1 - t > 0:
            lines.append((-t, c, F(1, s), F(0, 1)))
        if s + t > M + 1:
            lines.append((s - t, c - a, F(1, s), F(1, t)))
        segs = []
        for slope, intercept, gL, gR in lines:
            if gL <= invQ and gR <= invQ:
                continue
            if gL >= invQ and gR >= invQ:
                segs.append((L, R))
            elif gL > invQ:
                y0 = frac_div(invQ - intercept, F(slope, 1))
                segs.append((L, y0))
            else:
                y0 = frac_div(invQ - intercept, F(slope, 1))
                segs.append((y0, R))
        if segs:
            segs.sort()
            mrg = [segs[0]]
            for x0, y0 in segs[1:]:
                if x0 < mrg[-1][1]:
                    mrg[-1] = (mrg[-1][0], max(mrg[-1][1], y0))
                else:
                    mrg.append((x0, y0))
            raw.extend(mrg)
    raw.sort()
    comps = []
    for x0, y0 in raw:
        if comps and (x0 < comps[-1][1] or (x0 == comps[-1][1] and x0.denominator < Q)):
            comps[-1] = (comps[-1][0], max(comps[-1][1], y0))
        else:
            comps.append((x0, y0))
    if len(comps) >= 2 and comps[0][0] == 0 and comps[-1][1] == 1:
        circ = [[comps[-1], comps[0]]] + [[iv] for iv in comps[1:-1]]
    else:
        circ = [[iv] for iv in comps]
    return circ, bijection_checked


def is_deterministic_irrational_under_Tb(b, Q, M, circ):
    """Test deterministic irrational Farey trapping on B_>(Q, M):
      (0) Useful irrationals exist (M >= Q and measure(B_>) < 1);
      (1) Connected components of B_>(Q, M) biject with small centers S_Q;
      (2) For every r in S_Q, T_b(U_M(r)) is disjoint from U_M(r') for all
          r' in S_Q with r' != b*r mod 1;
      (3) No wraparound jump onto U_M(b*r mod 1): b*R_r + L_{br} <= 1 and
          b*L_r + R_{br} <= 1.
    """
    if M < Q:
        return False
    total_len = sum((y0 - x0) for ivs in circ for x0, y0 in ivs)
    if total_len >= 1:
        return False
    # Build small center set S_Q = {a/s in [0, 1) : 1 <= s < Q, gcd(a, s) = 1}
    small = [F(0, 1)]
    for s in range(2, Q):
        for a in range(1, s):
            if gcd(a, s) == 1:
                small.append(F(a, s))
    if len(circ) != len(small):
        return False
    center_of = []
    comp_of = {}
    radii = {}
    for j, ivs in enumerate(circ):
        hits = []
        if len(ivs) == 2:
            # Wraparound component [(c, 1), (0, d)] around 0/1
            c_left, d_right = ivs[0][0], ivs[1][1]
            for r in small:
                if r == 0 or r > c_left or r < d_right:
                    hits.append(r)
            if len(hits) != 1 or hits[0] != 0:
                return False
            radii[F(0, 1)] = (F(1, 1) - c_left, d_right)
        else:
            c_left, d_right = ivs[0]
            for r in small:
                if c_left < r < d_right:
                    hits.append(r)
            if len(hits) != 1:
                return False
            r0 = hits[0]
            radii[r0] = (r0 - c_left, d_right - r0)
        r0 = hits[0]
        center_of.append(r0)
        comp_of[r0] = j
    if len(comp_of) != len(small):
        return False
    # Check deterministic open-set transitions and no-wraparound
    for j, ivs in enumerate(circ):
        r0 = center_of[j]
        r_img = (b * r0) % 1
        if r_img not in comp_of:
            return False
        img_j = comp_of[r_img]
        L_r, R_r = radii[r0]
        L_img, R_img = radii[r_img]
        if b * R_r + L_img > 1 or b * L_r + R_img > 1:
            return False
        for x0, y0 in ivs:
            lo, hi = b * x0, b * y0
            k_start = floor_frac(lo) + 1
            k_end = floor_frac(hi)
            splits = [lo]
            for k in range(k_start, k_end + 1):
                fk = F(k, 1)
                if fk < hi:
                    splits.append(fk)
            splits.append(hi)
            for u0, v0 in zip(splits, splits[1:]):
                sh = floor_frac(u0)
                u, v = u0 - sh, v0 - sh
                for j2, jivs in enumerate(circ):
                    if j2 == img_j:
                        continue
                    for c, d in jivs:
                        if max(u, c) < min(v, d):
                            return False
    return True


def run_audit_1():
    total_bijections = 0
    # 1. Exact binary irrational Farey trapping M_Farey^irr(2, Q) = 2*Q - 2
    for Q in (2, 4, 8, 16, 32):
        circ_pass, bij = exact_open_bad_components(Q, 2 * Q - 2)
        total_bijections += bij
        check(is_deterministic_irrational_under_Tb(2, Q, 2 * Q - 2, circ_pass),
              "b=2 M=2Q-2 deterministic irrational trapping")
        circ_fail, bij2 = exact_open_bad_components(Q, 2 * Q - 3)
        total_bijections += bij2
        check(not is_deterministic_irrational_under_Tb(2, Q, 2 * Q - 3, circ_fail),
              "b=2 M=2Q-3 fails")
    # Explicit M < Q rejection checks (zero useful irrationals)
    for b_t, Q_t, M_t in ((2, 3, 2), (2, 4, 3), (3, 3, 2), (4, 4, 3)):
        c_low, bij_low = exact_open_bad_components(Q_t, M_t)
        total_bijections += bij_low
        check(not is_deterministic_irrational_under_Tb(b_t, Q_t, M_t, c_low),
              "M < Q has zero useful irrationals")

    # 2. Universal algebraic sharpness witnesses:
    #    (a) b = 2, Q = 3..64 at M = 2*Q - 3: (0/1, 1/(Q-1)) overlap identity
    sharp_q_checked = 0
    for Q in range(3, 65):
        M = 2 * Q - 3
        K = M + 1
        r1_plus = F(Q - 1, Q * M)
        check(1 * Q - 1 * (Q - 1) == 1 and (Q - 1) + Q > K, "1/Q left Farey neighbor of 1/(Q-1)")
        r2_minus = F(1, Q * (Q - 1))
        dist = F(1, Q - 1)
        ratio = frac_div(2 * r1_plus + r2_minus, dist)
        check(ratio == 1 + F(Q - 1, Q * (2 * Q - 3)) and ratio > 1,
              "exact sharpness identity 1 + (Q-1)/(Q(2Q-3)) > 1")
        sharp_q_checked += 1
    #    (b) General b >= 2, Q >= 3 at M = b*(Q - 2): b*R_+(0/1) > 1/(Q-1)
    for b_g in (2, 3, 4, 5, 10):
        for Q_g in (3, 4, 5, 9, 16):
            M_g = b_g * (Q_g - 2)
            if M_g >= Q_g:
                b_r_plus = F(b_g * (Q_g - 1), Q_g * M_g)
                check(b_r_plus > F(1, Q_g - 1), "general b*(Q-2) sharpness")

    # 3. Exhaustive congruence-locked pair verification for b=2, Q=4..32 at M=2Q-2
    #    and general base b >= 3 algebraic proof check at M = b*Q - b
    pair_checks = 0
    for Q in (4, 8, 16, 32):
        M = 2 * Q - 2
        K = M + 1
        for s in range(1, Q):
            for t in range(1, Q):
                check(2 * Q - 1 - s >= 2 * Q - 2 * s, "Case A >= Case B")
                if s % 2 == 1 and 2 * t + s >= 2 * Q + 1:
                    lhs = F(2 * t * (Q - s), Q * (2 * t - s)) + F(Q - t, Q)
                    rhs = F(1, 1) + F(t * (2 * Q - 2 * t - s), Q * (2 * t - s))
                    check(lhs == rhs and lhs < 1, "Case 4 exact cancellation")
                    pair_checks += 1
    gen_b_checks = 0
    for b in (3, 4, 5, 6, 10):
        for Q in (2, 3, 4, 5, 9, 16):
            M = b * Q - b
            K = M + 1
            for s in range(1, Q):
                Es = F(Q - s, Q * (K + 1 - 2 * s))
                check(Es <= F(1, b * Q), "uniform shadowing radius 1/(bQ)")
                check(K - s >= K + 1 - 2 * s, "s+t'=K tighter than s+t'>K")
                for t in range(1, Q):
                    Et = F(Q - t, Q * (K + 1 - 2 * t))
                    check(b * t * Es + s * Et <= 1, "b>=3 Farey separation at M=bQ-b")
                    gen_b_checks += 1

    # 4. Exact irrational Farey thresholds for (3, 3): 5, (3, 9): 22, (4, 4): 10, (4, 16): 57
    #    Combined with the general lower bound M >= b*(Q - 2) + 1, checking exact_M passes
    #    and every M in [b*(Q-2)+1, exact_M - 1] (plus b*(Q-2) as confirmation) fails
    #    establishes exact equality for M_Farey^irr(b, Q).
    exact_caps = ((3, 3, 5), (3, 9, 22), (4, 4, 10), (4, 16, 57))
    for b, Q, exact_M in exact_caps:
        lb = b * (Q - 2) + 1
        check(exact_M >= lb, "at or above general lower bound b(Q-2)+1")
        c_pass, bij = exact_open_bad_components(Q, exact_M)
        total_bijections += bij
        check(is_deterministic_irrational_under_Tb(b, Q, exact_M, c_pass), "exact b>=3 pass")
        for m_fail in range(lb - 1, exact_M):
            c_fail, bij2 = exact_open_bad_components(Q, m_fail)
            total_bijections += bij2
            check(not is_deterministic_irrational_under_Tb(b, Q, m_fail, c_fail),
                  "exact b>=3 fail below threshold")

    return total_bijections, sharp_q_checked, pair_checks, gen_b_checks, len(exact_caps)


# ---------------------------------------------------------------------------
# Audit 2: Theorem 2 — Universal All-Base Ping-Pong Farey Bridge Theorem
# ---------------------------------------------------------------------------

def ord_and_neg1(b, s):
    x = 1 % s
    k = 0
    neg_k = None
    while True:
        x = (b * x) % s
        k += 1
        if x == s - 1:
            neg_k = k
        if x == 1:
            return k, neg_k


def verify_pingpong_instance(b, s1, s2, L):
    check(gcd(s1, b) == 1 and gcd(s2, b) == 1 and gcd(s1, s2) == 1, "coprime s1, s2, b")
    P1, n1 = ord_and_neg1(b, s1)
    P2, n2 = ord_and_neg1(b, s2)
    check(n1 is not None and n2 is not None, "-1 in <b> mod s1, s2")
    Q = int_pow(b, L)
    r1 = 1
    while int_pow(b, r1) <= s1:
        r1 += 1
    r2 = 1
    while int_pow(b, r2) <= s2:
        r2 += 1
    t1 = L - r1 + 1
    t2 = L - r2 + 1
    check(t1 >= 1 and t2 >= 1 and 2 * s1 <= Q and 2 * s2 <= Q, "scale bounds")
    q1 = s1 * int_pow(b, t1)
    q2 = s2 * int_pow(b, t2)
    check(Q < q1 < b * Q and Q < q2 < b * Q, "bridging denominators in (Q, bQ)")
    M = min(q1 - (b - 1) * s2, q2 - (b - 1) * s1) - 1
    check(M >= 1, "positive M")
    a2 = mod_inv(q1, s2)
    p1 = (a2 * q1 - 1) // s2
    check(a2 * q1 - s2 * p1 == 1 and 0 < p1 < q1 and gcd(p1, b) == 1, "bridge 1")
    a1 = mod_inv(q2, s1)
    p2 = (a1 * q2 - 1) // s1
    check(a1 * q2 - s1 * p2 == 1 and 0 < p2 < q2 and gcd(p2, b) == 1, "bridge 2")
    c1, c2 = p1 % s1, p2 % s2
    h1 = next((h for h in range(P1) if (c1 * mod_pow(b, h, s1)) % s1 == a1), None)
    h2 = next((h for h in range(P2) if (c2 * mod_pow(b, h, s2)) % s2 == a2), None)
    check(h1 is not None and h2 is not None, "orbit connectivity")

    def left_margin(r):
        best = F(1, 1)
        rn, rd = r.numerator, r.denominator
        for m in range(1, M + 1):
            if m % b == 0:
                continue
            num = m * rn
            j = (num // rd - 1) if (num % rd == 0) else (num // rd)
            gap = r - (F(j, m) + F(1, m * Q))
            check(gap > 0, "strict left avoidance margin")
            if gap < best:
                best = gap
        return best

    # Zone A (Empty Bridge Lemma)
    eta1 = left_margin(F(p1, q1))
    eta2 = left_margin(F(p2, q2))
    # Verify exact analytical lower bound on Empty Bridge margin:
    # (b + 1)/(M * q1) - 1/(M * Q) > 0
    check(F(b + 1, M * q1) > F(1, M * Q), "analytic bridge 1 margin")
    check(F(b + 1, M * q2) > F(1, M * Q), "analytic bridge 2 margin")

    # Zone C (Base-b descents)
    d1_min = eta1
    cur = F(p1, q1)
    for i in range(1, t1 + 1):
        cur = (b * cur) % 1
        marg = left_margin(cur)
        scaled = marg * F(1, int_pow(b, i))
        if scaled < d1_min:
            d1_min = scaled
    check(cur == F(c1, s1), "descent 1 reaches c1/s1")

    d2_min = eta2
    cur = F(p2, q2)
    for i in range(1, t2 + 1):
        cur = (b * cur) % 1
        marg = left_margin(cur)
        scaled = marg * F(1, int_pow(b, i))
        if scaled < d2_min:
            d2_min = scaled
    check(cur == F(c2, s2), "descent 2 reaches c2/s2")

    # Zone B (All orbit points of O1 and O2)
    z1_req = F(1, b * s1 * q2)
    z2_req = F(1, b * s2 * q1)
    for u in range(1, s1):
        if gcd(u, s1) == 1:
            check(left_margin(F(u, s1)) > z1_req, "Zone B O1")
    for u in range(1, s2):
        if gcd(u, s2) == 1:
            check(left_margin(F(u, s2)) > z2_req, "Zone B O2")

    # Disjoint closed horseshoe return bands K0, K1 inside U1
    b_th1 = int_pow(b, t1 + h1)
    b_th2 = int_pow(b, t2 + h2)
    rho1 = min(F(1, 2 * b * s1 * q2), d1_min * b_th1)
    rho2 = min(F(1, 2 * b * s2 * q1), d2_min * b_th2)
    delta2_hi = min(d2_min * F(1, 2), rho2 * F(1, b_th2), F(1, 2 * b * s1 * q2))
    delta1_hi = min(d1_min * F(1, 2), rho1 * F(1, b_th1), F(1, 2 * b * s2 * q1))
    R1 = delta1_hi * b_th1
    R2 = delta2_hi * b_th2
    m1 = 1
    while F(1, s1 * q2) + delta2_hi > R1 * int_pow(b, m1 * P1):
        m1 += 1
    m2 = 1
    while F(1, s2 * q1) + delta1_hi > R2 * int_pow(b, m2 * P2):
        m2 += 1
    delta2_lo = F(1, 2 * s2 * q1) * F(1, int_pow(b, m2 * P2 + t2 + h2))
    delta1_lo = F(1, 2 * s1 * q2) * F(1, int_pow(b, (m1 + 1) * P1 + t1 + h1))
    check(0 < delta2_lo < delta2_hi and 0 < delta1_lo < delta1_hi, "delta bands")
    b0_lo = (F(1, s1 * q2) + delta2_lo) * F(1, int_pow(b, m1 * P1))
    b0_hi = (F(1, s1 * q2) + delta2_hi) * F(1, int_pow(b, m1 * P1))
    b1_lo = (F(1, s1 * q2) + delta2_lo) * F(1, int_pow(b, (m1 + 1) * P1))
    b1_hi = (F(1, s1 * q2) + delta2_hi) * F(1, int_pow(b, (m1 + 1) * P1))
    W1_lo = delta1_lo * b_th1
    check(W1_lo < b1_lo < b1_hi < b0_lo < b0_hi <= R1, "strict disjoint horseshoe bands")

    # Direct step-by-step replay of BOTH pulled-back closed return bands
    # K0_tilde, K1_tilde through every intermediate iterate j = 0..N_sigma.
    W_left = F(a1, s1) - R1
    W_right = F(a1, s1) - W1_lo
    admissible_ms = [m for m in range(1, M + 1) if m % b != 0]

    def interval_avoids_F(u_iv, v_iv):
        un, ud = u_iv.numerator, u_iv.denominator
        vn, vd = v_iv.numerator, v_iv.denominator
        for m in admissible_ms:
            k_max = (m * vn) // vd
            # Need k_max/m + 1/(m*Q) <= u_iv  <=>  (k_max*Q + 1)*ud <= un*m*Q
            if (k_max * Q + 1) * ud > un * m * Q:
                return False
        return True

    replayed_steps = 0
    scale_21 = F(1, int_pow(b, m2 * P2 + t2 + h2))
    j21_lo = (F(1, s2 * q1) + delta1_lo) * scale_21
    j21_hi = (F(1, s2 * q1) + delta1_hi) * scale_21
    check(delta2_lo <= j21_lo < j21_hi <= delta2_hi, "return band pullback in delta2 range")
    bands = []
    for sigma in (0, 1):
        wait1 = (m1 + sigma) * P1
        scale_1 = F(1, int_pow(b, wait1))
        eps_lo = (F(1, s1 * q2) + j21_lo) * scale_1
        eps_hi = (F(1, s1 * q2) + j21_hi) * scale_1
        u_cur = F(a1, s1) - eps_hi
        v_cur = F(a1, s1) - eps_lo
        check(W_left <= u_cur < v_cur <= W_right, "K_tilde subset of W_bar")
        bands.append((u_cur, v_cur))
        n_steps = wait1 + t2 + h2 + m2 * P2 + t1 + h1
        for _ in range(n_steps):
            check(0 < u_cur < v_cur < 1, "intermediate interval inside (0, 1)")
            check(interval_avoids_F(u_cur, v_cur), "intermediate interval avoids F_b(Q, M)")
            bu = b * u_cur
            bv = b * v_cur
            sh_u = floor_frac(bu)
            sh_v = floor_frac(bv)
            check(sh_u == sh_v, "single affine T_b branch")
            u_cur = bu - sh_u
            v_cur = bv - sh_v
            replayed_steps += 1
        check(u_cur == W_left and v_cur == W_right, "exact return onto W_bar")
    # Confirm strict disjointness of K0_tilde and K1_tilde
    check(bands[0][1] < bands[1][0], "strictly disjoint pulled-back return bands")
    return M, replayed_steps


def smallest_odd_prime_factor(n):
    while n % 2 == 0:
        n //= 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return d
        d += 2
    return n


def run_audit_2():
    # 1. Verify elementary Fermat-type prime pair p1|(b^2+1), p2|(b^4+1) and Hensel lifting
    fermat_pairs = []
    for b in range(2, 11):
        n1 = b * b + 1
        n2 = int_pow(b, 4) + 1
        check(gcd(n1, n2) in (1, 2), "coprime Fermat-type values")
        p1 = smallest_odd_prime_factor(n1)
        p2 = smallest_odd_prime_factor(n2)
        check(p1 >= 3 and p2 >= 3 and p1 != p2, "distinct odd primes")
        check(gcd(p1, b) == 1 and gcd(p2, b) == 1, "coprime to b")
        for a in (1, 2, 3, 4):
            mod1 = int_pow(p1, a)
            exp1 = 2 * int_pow(p1, a - 1)
            check(mod_pow(b, exp1, mod1) == mod1 - 1, "Hensel lift p1^a")
            mod2 = int_pow(p2, a)
            exp2 = 4 * int_pow(p2, a - 1)
            check(mod_pow(b, exp2, mod2) == mod2 - 1, "Hensel lift p2^a")
        fermat_pairs.append((b, p1, p2))

    # 2. Verify concrete Ping-Pong Horseshoe instances across bases 2, 3, 4, 5
    instances = [
        (2, 3, 5, 4),
        (2, 3, 5, 5),
        (2, 11, 13, 5),
        (2, 11, 13, 6),
        (2, 27, 29, 6),
        (2, 27, 29, 7),
        (2, 59, 61, 7),
        (3, 7, 25, 4),
        (3, 25, 79, 5),
        (4, 13, 61, 4),
        (5, 17, 23, 3),
    ]
    results = []
    total_replayed_steps = 0
    for b, s1, s2, L in instances:
        M, steps = verify_pingpong_instance(b, s1, s2, L)
        results.append((b, s1, s2, L, M))
        total_replayed_steps += steps

    # Check nonpositive-cap vacuous edge case: b=4, L=3, (s1, s2)=(5, 29)
    check(mod_pow(4, 1, 5) == 4 and mod_pow(4, 7, 29) == 28, "edge case -1 in <4>")
    q1_edge, q2_edge = 5 * 16, 29 * 4
    m_pp_edge = min(q1_edge - 3 * 29, q2_edge - 3 * 5) - 1
    check(m_pp_edge == -8 and m_pp_edge <= 0, "nonpositive-cap edge case M_pp = -8")

    # 3. Verify explicit high-coefficient binary pair (1019, 1021) arithmetic conditions
    for s in (1019, 1021):
        # Verify primality by trial division
        d = 3
        while d * d <= s:
            check(s % d != 0, "prime check")
            d += 2
        check(s % 8 in (3, 5), "3 or 5 mod 8")
        check(mod_pow(2, (s - 1) // 2, s) == s - 1, "-1 in <2> mod s")
    check(gcd(1019, 1021) == 1 and 512 < 1019 < 1021 < 1024, "1019/512 > 1.99")

    # 4. Alignment separation: M_opt(4, 1) = 6 > 3 = M_opt(2, 2)
    check(has_irrational_survivor_fraction(4, 4, 0, 5), "b=4 L=1 fails at M=5")
    check(not any(has_irrational_survivor_fraction(4, 4, a, 6) for a in range(4)),
          "b=4 L=1 succeeds at M=6")
    return len(fermat_pairs), results, total_replayed_steps


# ---------------------------------------------------------------------------
# Audit 3: Theorem 3 — Exact Binary Word-Recurrence Optima Catalog
# ---------------------------------------------------------------------------

def has_irrational_survivor_fraction(b, q, code, max_m):
    """Independent Fraction-based Markov SCC check (all multipliers 1..max_m)."""
    ends = {F(i, b) for i in range(b + 1)}
    forb_spans = []
    for m in range(1, max_m + 1):
        if m % b == 0:
            continue
        mq = m * q
        for j in range(m):
            a = F(j * q + code, mq)
            c = F(j * q + code + 1, mq)
            forb_spans.append((a, c))
            for v in (a, c):
                while v not in ends:
                    ends.add(v)
                    v = (b * v) % 1
    pts = sorted(ends)
    idx = {v: i for i, v in enumerate(pts)}
    n = len(pts) - 1
    diff = [0] * (n + 1)
    for a, c in forb_spans:
        diff[idx[a]] += 1
        diff[idx[c]] -= 1
    alive = [False] * n
    cur = 0
    for i in range(n):
        cur += diff[i]
        if cur == 0:
            alive[i] = True
    graph = {}
    for i in range(n):
        if not alive[i]:
            continue
        lo, hi = pts[i], pts[i + 1]
        mid = (lo + hi) * F(1, 2)
        sh = floor_frac(b * mid)
        t0 = idx[b * lo - sh]
        t1 = idx[b * hi - sh]
        graph[i] = [v for v in range(t0, t1) if alive[v]]
    return _has_branching_scc(graph)


def has_irrational_survivor_binary_int(q, code, max_odd):
    """Exact integer-key Markov SCC check for base b = 2 (odd multipliers <= max_odd).

    Every endpoint is a reduced fraction p/d with d <= max_odd * q. Distinct
    fractions differ by at least 1 / (max_odd * q)^2, so key(p, d) = (p << S) // d
    with 2^S > (max_odd * q)^2 is strictly order-preserving and injective.
    """
    bound = (max_odd * q) * (max_odd * q) + 1
    s_bits = bound.bit_length()
    check((1 << s_bits) > (max_odd * q) * (max_odd * q), "injective shift scale")
    ends = {}

    def add_pt(p, d):
        g = gcd(p, d)
        p //= g
        d //= g
        k = (p << s_bits) // d
        if k in ends:
            return k
        ends[k] = (p, d)
        cp, cd = p, d
        while True:
            if cd % 2 == 0:
                cd //= 2
                cp %= cd
            else:
                cp = (2 * cp) % cd
            if cp == 0:
                break
            ck = (cp << s_bits) // cd
            if ck in ends:
                break
            ends[ck] = (cp, cd)
        return k

    add_pt(0, 1)
    add_pt(1, 2)
    add_pt(1, 1)
    forb_spans = []
    for m in range(1, max_odd + 1, 2):
        mq = m * q
        for j in range(m):
            ka = add_pt(j * q + code, mq)
            kb = add_pt(j * q + code + 1, mq)
            forb_spans.append((ka, kb))

    keys = sorted(ends.keys())
    idx = {k: i for i, k in enumerate(keys)}
    n = len(keys) - 1
    diff = [0] * (n + 1)
    for ka, kb in forb_spans:
        diff[idx[ka]] += 1
        diff[idx[kb]] -= 1
    alive = [False] * n
    cur = 0
    for i in range(n):
        cur += diff[i]
        if cur == 0:
            alive[i] = True
    half_idx = idx[1 << (s_bits - 1)]
    img_idx = [0] * (n + 1)
    for i, k in enumerate(keys):
        p, d = ends[k]
        if i < half_idx:
            np, nd = 2 * p, d
        elif i == half_idx:
            img_idx[i] = -1
            continue
        else:
            np, nd = 2 * p - d, d
        g = gcd(np, nd)
        np //= g
        nd //= g
        img_idx[i] = idx[(np << s_bits) // nd]

    graph = {}
    for i in range(n):
        if not alive[i]:
            continue
        if i < half_idx:
            t0 = img_idx[i]
            t1 = n if (i + 1 == half_idx) else img_idx[i + 1]
        else:
            t0 = 0 if (i == half_idx) else img_idx[i]
            t1 = img_idx[i + 1]
        graph[i] = [v for v in range(t0, t1) if alive[v]]
    return _has_branching_scc(graph)


def _has_branching_scc(graph):
    rev = {i: [] for i in graph}
    for u, targets in graph.items():
        for v in targets:
            rev[v].append(u)
    seen = set()
    order = []
    for first in graph:
        if first in seen:
            continue
        stack = [(first, False)]
        while stack:
            u, closing = stack.pop()
            if closing:
                order.append(u)
            elif u not in seen:
                seen.add(u)
                stack.append((u, True))
                for v in graph[u]:
                    stack.append((v, False))
    seen.clear()
    for first in reversed(order):
        if first in seen:
            continue
        comp = set()
        stack = [first]
        while stack:
            u = stack.pop()
            if u not in seen:
                seen.add(u)
                comp.add(u)
                for v in rev[u]:
                    stack.append(v)
        if any(sum(1 for v in graph[u] if v in comp) > 1 for u in comp):
            return True
    return False


def run_audit_3():
    # Exact per-word tables for L = 1..5 (first half by complement symmetry;
    # we verify ALL 2^L words directly for L = 1..4 and complement symmetry on L = 5)
    expected = {
        1: [1, 1],
        2: [3, 1, 1, 3],
        3: [7, 3, 7, 3, 3, 7, 3, 7],
        4: [17, 7, 15, 15, 13, 13, 13, 7, 7, 13, 13, 13, 15, 15, 7, 17],
        5: [
            41, 17, 31, 27, 31, 35, 31, 33, 29, 29, 31, 23, 35, 33, 31, 17,
            17, 31, 33, 35, 23, 31, 29, 29, 33, 31, 35, 31, 27, 31, 17, 41,
        ],
    }
    words_verified = 0
    for L in (1, 2, 3, 4):
        q = 1 << L
        for a in range(q):
            m = expected[L][a]
            check(m % 2 == 1 and m == expected[L][q - 1 - a], "odd & symmetric")
            # Cross-check integer-key engine against direct Fraction engine
            s_ok_int = has_irrational_survivor_binary_int(q, a, m)
            s_ok_frc = has_irrational_survivor_fraction(2, q, a, m)
            check((not s_ok_int) and (not s_ok_frc), "exact M succeeds")
            if m > 1:
                s_fl_int = has_irrational_survivor_binary_int(q, a, m - 2)
                s_fl_frc = has_irrational_survivor_fraction(2, q, a, m - 2)
                check(s_fl_int and s_fl_frc, "M-2 fails")
            words_verified += 1
        # Boundary-flip reduction check against L - 1
        if L >= 2:
            prev0 = expected[L - 1][0]
            for a in (1, q // 2 - 1, q // 2, q - 2):
                check(expected[L][a] == prev0, "boundary-flip exact equality")

    # L = 5: verify ALL 32 words (both halves directly)
    q5 = 32
    for a in range(q5):
        m = expected[5][a]
        check(m % 2 == 1 and m == expected[5][q5 - 1 - a], "L=5 odd & symmetric")
        check(not has_irrational_survivor_binary_int(q5, a, m), "L=5 exact M succeeds")
        check(has_irrational_survivor_binary_int(q5, a, m - 2), "L=5 M-2 fails")
        words_verified += 1
    for a in (1, 15, 16, 30):
        check(expected[5][a] == expected[4][0], "L=5 boundary-flip equality")

    # L = 6: directly verify ALL 64 codes at both M = 89 and M = 87 (no symmetry shortcut)
    q6 = 64
    tie_set = {0, 19, 44, 63}
    for a in range(q6):
        check(not has_irrational_survivor_binary_int(q6, a, 89), "L=6 M=89 succeeds")
        surv_87 = has_irrational_survivor_binary_int(q6, a, 87)
        check(surv_87 == (a in tie_set), "L=6 exact M=87 tie set")

    # L = 7 (Q = 128) and L = 8 (Q = 256): exact code-0 optima 195 and 419
    check(has_irrational_survivor_binary_int(128, 0, 193), "L=7 code=0 fails at 193")
    check(not has_irrational_survivor_binary_int(128, 0, 195), "L=7 code=0 succeeds at 195")
    check((139 * 195) % 224 == 1 and 18 * 224 - 139 * 29 == 1, "139/224 bridge witness")

    check(has_irrational_survivor_binary_int(256, 0, 417), "L=8 code=0 fails at 417")
    check(not has_irrational_survivor_binary_int(256, 0, 419), "L=8 code=0 succeeds at 419")

    # Exact Farey-bridge plateau identities
    for L, val in ((4, 17), (5, 41), (6, 89)):
        check(val == 3 * (1 << (L - 1)) - 7, "3/2*2^L - 7 plateau")
    for L, val in ((7, 195), (8, 419)):
        check(val == 7 * (1 << (L - 2)) - 29, "7/4*2^L - 29 plateau")

    return words_verified


# ---------------------------------------------------------------------------
# Audit 4: Theorem 4 (Campaign F.3 Option C) — Discrete T-Point LeVeque-Jensen
#          & Exact 1-Block Convexity Refutation at p = 23
# ---------------------------------------------------------------------------

def exact_disc_pts(pts):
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


def exact_12E_pts(pts):
    """Exact 12 * E(sigma) = 1/T^2 + (12/T) * sum (y_i - y_bar)^2."""
    s = sorted(pts)
    T = len(s)
    ys = [s[i] - F(2 * i + 1, 2 * T) for i in range(T)]
    ybar = sum(ys, F(0, 1)) * F(1, T)
    ss = sum((y - ybar) * (y - ybar) for y in ys)
    return F(1, T * T) + F(12, T) * ss


def exact_12E_bernoulli(pts):
    """Independent cross-check of 12 * E(sigma) via Bernoulli B2 double sum."""
    T = len(pts)
    tot = F(0, 1)
    for x in pts:
        for y in pts:
            u = (x - y) % 1
            # 6 * B2(u) = 6*u^2 - 6*u + 1; 12 * E = (1/T^2) sum 6*B2({x_i - x_j})
            tot += 6 * u * u - 6 * u + 1
    return tot * F(1, T * T)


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


def run_audit_4():
    # 1. Exact sharpness, Bernoulli cross-check, and exact algebraic identity
    #    T^3 * (psi_T(d) - d^3) = T - z - 4*r*(1 - r)*(1 - 2*r)
    sharp_checks = 0
    for T in (3, 4, 5, 11, 16, 18, 28):
        for num in (1, 2, 3, 5, 7, 10, 11, 12):
            d = F(num, 12)
            if d < F(1, T) or d > 1:
                continue
            S = d - F(1, T)
            # Symmetric double-clump extremal configuration
            m = floor_frac(T * S * F(1, 2))
            if F(2 * m, T) < S:
                m += 1  # m = ceil(T*S/2) <= floor(T/2)
            check(2 * m <= T, "double-clump fits in T points")
            ys = []
            for j in range(m):
                ys.append(S * F(1, 2) - F(j, T))
            for _ in range(T - 2 * m):
                ys.append(F(0, 1))
            for j in range(m - 1, -1, -1):
                ys.append(F(j, T) - S * F(1, 2))
            pts = [ys[i] + F(2 * i + 1, 2 * T) for i in range(T)]
            check(all(0 <= pts[i] <= 1 for i in range(T)), "pts in [0, 1]")
            check(all(pts[i] <= pts[i + 1] for i in range(T - 1)), "pts sorted")
            d_actual = exact_disc_pts(pts)
            e1 = exact_12E_pts(pts)
            e2 = exact_12E_bernoulli(pts)
            p_val = psi_T(T, d)
            check(d_actual == d, "exact D attainment")
            check(e1 == e2 and e1 == p_val, "exact 12*E == psi_T(d)")
            # Exact algebraic identity T^3*(psi_T(d) - d^3) = T - z - 4*r*(1-r)*(1-2r)
            z = T * d
            v = (z - 1) * F(1, 2)
            r = v - floor_frac(v)
            lhs_id = (T * T * T) * (p_val - d * d * d)
            rhs_id = T - z - 4 * r * (1 - r) * (1 - 2 * r)
            check(lhs_id == rhs_id, "exact psi_T(d) - d^3 identity")
            if d == 1:
                check(lhs_id == 0 and (r == 0 or r == F(1, 2)), "equality at d = 1")
            else:
                check(lhs_id > 0, "strictly exceeds continuous LeVeque d^3")
            sharp_checks += 1

    # 2. Exact base-3 p = 29 (T = 28) tightening: Phi_3(29) = 31/841 < psi_28(331/1000)
    phi_29 = F(31, 841)
    check(phi_29 == F(1, 28) * (1 - F(1, 841)) + F(1, 841), "Phi_3(29) identity")
    psi_28_331 = psi_T(28, F(331, 1000))
    psi_28_third = psi_T(28, F(1, 3))
    check(phi_29 < psi_28_331 < psi_28_third, "p=29 tightened strictly below 331/1000")
    check(psi_T(16, F(1, 3)) == F(81, 2048) < F(19, 289), "p=17 discrete L2 gap")
    check(psi_T(18, F(1, 3)) == F(19, 486) < F(21, 361), "p=19 discrete L2 gap")
    check(psi_T(11, F(1, 3)) == F(169, 3993) < F(539, 5819), "p=23 discrete L2 gap")
    check(psi_28_third == F(1247, 32928), "p=29 psi_28(1/3) exact")

    # 3. Exact refutation of the uniform 1-block average criterion at p = 23 (T = 11)
    #    via u0 = 9/1150: avg_D = 10437/29095 > 1/3, while min_D = 1432/6325 < 1/3
    u0 = F(9, 1150)
    check(0 < u0 < F(1, 23), "u0 in (0, 1/23)")
    block_discs = []
    for k in range(23):
        pts = [((int_pow(3, r) * u0 + F((mod_pow(3, r, 23) * k) % 23, 23)) % 1)
               for r in range(11)]
        block_discs.append(exact_disc_pts(pts))
    avg_23 = sum(block_discs, F(0, 1)) * F(1, 23)
    min_23 = min(block_discs)
    check(avg_23 == F(10437, 29095) and avg_23 > F(1, 3), "p=23 1-block avg > 1/3")
    check(min_23 == F(1432, 6325) and min_23 < F(1, 3), "p=23 1-block min < 1/3")

    # 4. Complete rational enumeration over all 604 reduced a/q in [0, 1), q <= 44
    #    discarding preperiod (powers of 3 in denominator) to compute exact D^-
    def pure_cycle_disc(num, den):
        g = gcd(num, den)
        num //= g
        den //= g
        while den % 3 == 0:
            den //= 3
        num %= den
        cur = num
        pts_int = []
        while True:
            pts_int.append(cur)
            cur = (3 * cur) % den
            if cur == num:
                break
        pts_int.sort()
        L = len(pts_int)
        mx = 0
        mn = 0
        for i, s_i in enumerate(pts_int):
            hi = (i + 1) * den - L * s_i
            lo = i * den - L * s_i
            if hi > mx:
                mx = hi
            if lo < mn:
                mn = lo
        return F(mx - mn, L * den)

    reduced_rats = [F(0, 1)]
    for q in range(2, 45):
        for a in range(1, q):
            if gcd(a, q) == 1:
                reduced_rats.append(F(a, q))
    check(len(reduced_rats) == 604, "604 reduced rationals q <= 44")
    rat_max = {}
    for p in (17, 19, 23):
        best_val = F(0, 1)
        best_x = None
        for r_x in reduced_rats:
            rn, rd = r_x.numerator, r_x.denominator
            m_val = min(pure_cycle_disc(rn * p + k * rd, rd * p) for k in range(p))
            if m_val > best_val:
                best_val = m_val
                best_x = r_x
        rat_max[p] = (best_val, best_x)
    check(rat_max[17] == (F(19, 68), F(1, 4)), "p=17 rational q<=44 max 19/68 at 1/4")
    check(rat_max[19] == (F(25, 114), F(1, 4)), "p=19 rational q<=44 max 25/114 at 1/4")
    check(rat_max[23] == (F(75, 253), F(0, 1)), "p=23 rational q<=44 max 75/253 at 0")
    return sharp_checks, psi_28_331, avg_23, min_23, len(reduced_rats)


def main():
    ast_nodes, neg_cnt = run_audit_0()
    bij_cnt, sharp_q, pair_cnt, gen_b_cnt, exact_caps_cnt = run_audit_1()
    fermat_cnt, pp_res, pp_steps = run_audit_2()
    words_cnt = run_audit_3()
    psi_cnt, psi_28_331, avg_23, min_23, rat_cnt = run_audit_4()

    lines = [
        "PHASE 56 W1-W NEON ZERO-FLOAT VERIFIER: ALL AUDITS PASSED",
        f"Audit 0 (AST): nodes={ast_nodes} negatives_rejected={neg_cnt} violations=0",
        f"Audit 1 (Farey Irr M=bQ-b): bijections={bij_cnt} sharp_Q3_64={sharp_q} b2_cancel={pair_cnt} b_ge_3_pairs={gen_b_cnt} exact_b_ge_3={exact_caps_cnt}",
        f"Audit 2 (Ping-Pong): fermat_bases={fermat_cnt} horseshoes={len(pp_res)} replayed_steps={pp_steps} b2_L4_M={pp_res[0][4]} b4_L4_M={pp_res[9][4]} align_M41=6>3",
        f"Audit 3 (Binary Catalog): words_L1_5={words_cnt} L6_all64_opt=89_ties=0,19,44,63 code0_L1_8=1,3,7,17,41,89,195,419",
        f"Audit 4 (F.3 Option C): psi_T_sharp={psi_cnt} p29_psi28_331={psi_28_331} p23_avg={avg_23} p23_min={min_23} rats_q44={rat_cnt}",
        f"TOTAL_EXACT_CHECKS={CHECKS} FAILURES=0",
    ]
    out = ("\n".join(lines) + "\n").encode("ascii")
    sys.stdout.buffer.write(out)


if __name__ == "__main__":
    main()
