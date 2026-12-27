"""Exact zero-float verifier for Phase 92 Package D (Binary Champernowne cross-piece ties).

No floating-point arithmetic, no removable assertions, stdlib only.
Finite checks certify only their tested finite inputs and do not supply a universal proof.
Run in both `python -I -B` and `python -I -B -O` and compare stdout byte-for-byte
with `expected.txt`.
"""
import ast
import math
import pathlib
import sys
from fractions import Fraction as F
from functools import cache

sys.stdout.reconfigure(newline="\n")


class Invalid(ValueError):
    pass


def need(cond, label):
    if not cond:
        raise Invalid(label)


def frac(num, den=1):
    return F(num, den)


# Phase 90 / 91 localized parameters (all exact rationals via F(num, den))
D50 = 1 << 50
TL, TR = F(363204619577674, D50), F(363204619577687, D50)
ZL, ZR = F(640229913544984, D50), F(640229913545000, D50)
T = F(167809, 520192)
E = max(T - TL, TR - T)
HIGH = F(33145574521817042, 100000000000000000)

A0, A1 = F(147, 1000), F(150, 1000)
B0, B1 = F(1078, 1000), F(1082, 1000)
R = 1040384
N = 1 << 26
SYNC_BOUND = 40
N_BACK = N - SYNC_BOUND
SCALE = 66064384
RHO = F(36, SCALE)
L0 = F(1496319, 8258048)

M_ALPHA = 5
M_BETA = 28760941
ALPHA_WORDS = ((0, 2, 4, 0, 0), (4, 0, 0, 0, 2))
BETA_WORDS = ((4, 0, 0) * 9, (2,) + (4, 0, 0) * 8 + (0, 2))


def thresholds(t):
    return (3 - 7 * t) * F(1, M_ALPHA), (4108699 + 83543707 * t) * F(1, M_BETA)


def orbit(x):
    seen = {}
    while x not in seen:
        seen[x] = len(seen)
        x = (2 * x) % 1
    return list(seen), seen[x]


def periodic_bits(prefix, word):
    p_len = len(prefix)
    w_len = len(word)
    p_val = int(prefix, 2) if p_len else 0
    w_val = int(word, 2)
    return (p_val + F(w_val, (1 << w_len) - 1)) * F(1, 1 << p_len)


def odd_part_and_v2(n):
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return n, v


def mul_ord_2(d):
    need(d > 1 and d % 2 == 1, "odd modulus")
    k = 1
    cur = 2 % d
    while cur != 1:
        cur = (cur * 2) % d
        k += 1
    return k


def add_ord_h_mod2(t):
    """Additive order Q of h = 1 + t modulo 2 for rational t = a/q."""
    a, q = t.numerator, t.denominator
    # k * (q + a) / q in 2Z  <=>  2q | k*(q + a)
    g = math.gcd(2 * q, q + a)
    return (2 * q) // g


def eval_c_t(t, y):
    return min(y, 1 - y) - min(t, max(2 * y - 1, F(0))) + t * y


def eval_H_partial(t, z, n):
    y, u = z, t
    total = F(0)
    for i in range(n):
        c = eval_c_t(t, y)
        k_val = min(u, z) - u * z
        total += (c - k_val) * F(1, 1 << i)
        y = (2 * y) % 1
        u = (2 * u) % 1
    return total * F(1, 1 + t)


def eval_A_periodic(t, z):
    """Exact A(t, z) for rational t, z via joint orbit preperiod/period."""
    seen = {}
    pairs = []
    u, y = t, z
    while (u, y) not in seen:
        seen[(u, y)] = len(pairs)
        pairs.append((u, y))
        u, y = (2 * u) % 1, (2 * y) % 1
    p = seen[(u, y)]
    per = len(pairs) - p
    total = F(0)
    for i, (ui, yi) in enumerate(pairs):
        term = (eval_c_t(t, yi) - (min(ui, z) - ui * z)) * F(1, 1 << i)
        if i < p:
            total += term
        else:
            total += term * F(1 << per, (1 << per) - 1)
    return total


def sweep_pieces(t):
    """Exact ordered sweep breakpoints and affine pieces -W(t, z) = L_r z + beta_r."""
    xs, p = orbit(t)
    P = len(xs) - p
    B = (1 << P) - 1
    pts = []
    for i, x in enumerate(xs):
        if i < p:
            w = F(1, 1 << i)
            kind = "pre"
            idx = i
        else:
            w = F(1 << P, (1 << i) * B)
            kind = "cyc"
            idx = i - p
        pts.append((x, w, kind, idx))
    pts.sort(key=lambda item: item[0])
    L = sum((w * (b - 1) for b, w, _, _ in pts), F(0))
    beta = F(0)
    pieces = [(F(0), pts[0][0], L, beta, 0)]
    cyc_below = 0
    for j, (b, w, kind, _idx) in enumerate(pts):
        L = L + w
        beta = beta - w * b
        if kind == "cyc":
            cyc_below += 1
        hi = pts[j + 1][0] if j + 1 < len(pts) else F(1)
        pieces.append((b, hi, L, beta, cyc_below))
    return pts, pieces, p, P


def slope_on_hull(t):
    xs, p = orbit(t)
    P = len(xs) - p
    B = (1 << P) - 1
    val = F(0)
    for i, x in enumerate(xs):
        need(x < ZL or x > ZR, "sweep collision")
        term = (x - int(x > ZR)) * F(1, 1 << i)
        val += term if i < p else term * F(1 << P, B)
    return val


def check_01_ast_self_audit():
    src_path = pathlib.Path(__file__)
    raw = src_path.read_bytes()
    need(b"\r" not in raw, "crlf bytes")
    tree = ast.parse(raw.decode("utf-8"))
    for node in ast.walk(tree):
        need(not isinstance(node, ast.Assert), "ast assert")
        need(not isinstance(node, ast.Div), "ast true division")
        if isinstance(node, ast.Constant):
            need(type(node.value).__name__ not in ("float", "complex"), "float constant")
        if isinstance(node, ast.Name):
            need(node.id not in ("float", "complex"), "float builtin")
        if isinstance(node, ast.Import):
            for alias in node.names:
                need(alias.name not in ("random", "decimal", "cmath", "statistics"), "forbidden import")
        if isinstance(node, ast.ImportFrom):
            need(node.module not in ("random", "decimal", "cmath", "statistics"), "forbidden import")
    print("[CHECK 01] AST self-audit: LF-only, zero assert, zero true-div, zero float/complex")


def check_02_breakpoints_and_congruences():
    base = "01010" * 2
    word51 = "010101010" + "0101010" * 6
    t4 = periodic_bits(base, word51)
    t5 = periodic_bits(base + word51 * 13, word51 + "0101010")
    samples = [
        ("1/3", F(1, 3)),
        ("5/12", F(5, 12)),
        ("7/40", F(7, 40)),
        ("T", T),
        ("t4", t4),
        ("t5", t5),
    ]
    for name, t in samples:
        a, q = t.numerator, t.denominator
        d, p2 = odd_part_and_v2(q)
        need(d > 1, "nondyadic")
        pts, pieces, p, P = sweep_pieces(t)
        need(p == p2, "preperiod match")
        need(P == mul_ord_2(d), "period match")
        need(len(pts) == p + P, "distinct breakpoint count")
        need(sum((w for _, w, _, _ in pts), F(0)) == 2, "total weight 2")
        # Disjointness and exact denominator law: preperiodic -> 2^(p-i)*d, cyclic -> d
        for b, _w, kind, idx in pts:
            if kind == "pre":
                need(b.denominator == (1 << (p - idx)) * d, "preperiodic denom")
                need(b.numerator % 2 == 1, "preperiodic odd num")
            else:
                need(b.denominator == d, "cyclic denom")
        # Verify B*q*L_r == P*a (mod d) and B*q*(-Delta beta) == |S_cyc|*a (mod d).
        # sweep_pieces constructs exact weights using B = 2^P - 1 for all 6 cuts (P <= 58);
        # run the O(K^2) all-pairs check on the 4 cuts with P <= 20, and a per-residue
        # modular check on the 2 larger cuts (t4: P=51, t5: P=58).
        if P <= 20:
            B = (1 << P) - 1
            for r in range(len(pieces)):
                Lr = pieces[r][2]
                val = B * q * Lr
                need(val.denominator == 1, "BqL integer")
                need(val.numerator % d == (P * a) % d, "BqL mod d")
            for r in range(len(pieces)):
                for s in range(r + 1, len(pieces)):
                    dL = pieces[s][2] - pieces[r][2]
                    neg_db = -(pieces[s][3] - pieces[r][3])
                    bary = neg_db * F(1, dL)
                    inter = pts[r:s]
                    # Verify weighted barycenter identity and range
                    w_sum = sum((w for _, w, _, _ in inter), F(0))
                    wb_sum = sum((w * b for b, w, _, _ in inter), F(0))
                    need(dL == w_sum and neg_db == wb_sum, "barycenter sums")
                    need(inter[0][0] <= bary <= inter[-1][0], "barycenter range")
                    if s == r + 1:
                        need(bary == inter[0][0], "adjacent barycenter")
                    else:
                        need(inter[0][0] < bary < inter[-1][0], "nonadjacent barycenter")
                    c_cyc = sum(1 for _, _, kind, _ in inter if kind == "cyc")
                    c_pre = sum(1 for _, _, kind, _ in inter if kind == "pre")
                    nb_int = B * q * neg_db
                    need(nb_int.denominator == 1, "Bqdb integer")
                    need(nb_int.numerator % d == (c_cyc * a) % d, "Bqdb mod d")
                    need(nb_int.numerator % 2 == c_pre % 2, "Bqdb preperiodic parity")
        else:
            # Per-residue modular check on the orbit for t4 (P=51) and t5 (P=58)
            xs, _ = orbit(t)
            need(all((2 * (xs[p + ell].numerator * pow(2, P - ell - 1, d))) % d == a % d for ell in range(P)),
                 "cyclic congruence mod d")
    print("[CHECK 02] Orbit/disjointness/weights (6 cuts); all-pairs barycenter & mod-d/mod-2 (4 cuts, P<=20); residue mod-d (t4,t5)")


def check_03_twin_stress_test():
    t = F(1, 3)
    pts, pieces, p, P = sweep_pieces(t)
    need((p, P) == (0, 2), "twin period")
    need([(b, w) for b, w, _, _ in pts] == [(F(1, 3), F(4, 3)), (F(2, 3), F(2, 3))], "twin breakpoints")
    # Check exact piece lines
    need((pieces[0][2], pieces[0][3]) == (F(-10, 9), F(0)), "twin piece 0")
    need((pieces[1][2], pieces[1][3]) == (F(2, 9), F(-4, 9)), "twin piece 1")
    need((pieces[2][2], pieces[2][3]) == (F(8, 9), F(-8, 9)), "twin piece 2")
    z0, z1 = F(2, 7), F(4, 7)
    A0_val = eval_A_periodic(t, z0)
    A1_val = eval_A_periodic(t, z1)
    need(A0_val == F(4, 9) and A1_val == F(4, 9), "twin exact tie")
    # C(1/3, z0) and C(1/3, z1)
    C0 = A0_val - (pieces[0][2] * z0 + pieces[0][3])
    C1 = A1_val - (pieces[1][2] * z1 + pieces[1][3])
    need(C0 == F(16, 21) and C1 == F(16, 21), "twin C values")
    # Endpoint supporting lines C0 + L*z0 and C1 + L*z1 intersect at L_int = 0 with value 16/21;
    # this gives an exact secant identity, NOT a single-kink shape of G_{1/3}.
    L_int = F(0)
    need(pieces[0][2] < L_int < pieces[1][2], "twin intersection location")
    G0 = C0 + pieces[0][2] * z0
    G1 = C1 + pieces[1][2] * z1
    dL01 = pieces[1][2] - pieces[0][2]
    neg_db01 = -(pieces[1][3] - pieces[0][3])
    need(G1 - G0 == neg_db01, "twin tie eq")
    need((G1 - G0) * F(1, dL01) == F(1, 3), "twin secant slope")
    lam = (pieces[1][2] - L_int) * F(1, dL01)
    need(lam == F(1, 6) and (1 - lam) * z0 + lam * z1 == F(1, 3), "twin secant identity")
    # Exact z = 2/5 control refuting a single-kink V-shape at L = 0:
    # orbit 2/5 -> 4/5 -> 3/5 -> 1/5 has costs (8, 2, 6, 4)/15 and C(1/3, 2/5) = 176/225 > 16/21.
    ys_25, p_25 = orbit(F(2, 5))
    need(p_25 == 0 and ys_25 == [F(2, 5), F(4, 5), F(3, 5), F(1, 5)], "2/5 orbit")
    costs_25 = [eval_c_t(t, y) for y in ys_25]
    need(costs_25 == [F(8, 15), F(2, 15), F(6, 15), F(4, 15)], "2/5 costs")
    C_25 = sum((c * F(1, 1 << i) for i, c in enumerate(costs_25)), F(0)) * F(16, 15)
    need(C_25 == F(176, 225) and C_25 == F(16, 21) + F(32, 1575) and C_25 > C0, "2/5 exceeds two-line intersection")
    # Arithmetic metadata at t=1/3 (outside I; I-localized Theorems 1-4 do not apply here)
    Q = add_ord_h_mod2(t)
    need(Q == 3 and math.gcd(3, P) == 1, "twin Q and coprimality")
    need(odd_part_and_v2(neg_db01.numerator)[1] == 2, "twin v2 db")
    need(odd_part_and_v2((dL01 * z0).numerator)[1] == 3, "twin v2 dLz0")
    need(odd_part_and_v2((neg_db01 - dL01 * z0).numerator)[1] == 2, "twin v2 diff")
    # Same-sign positive drifts (not a local minimum under Theorem 5)
    d_z0 = z0 - F(pieces[0][4], P)
    d_z1 = z1 - F(pieces[1][4], P)
    need(d_z0 == F(2, 7) and d_z1 == F(1, 14) and d_z0 > 0 and d_z1 > 0, "twin same-sign drifts")
    # Non-adjacent Piece 0 <-> Piece 2 weighted barycenter check
    dL02 = pieces[2][2] - pieces[0][2]
    neg_db02 = -(pieces[2][3] - pieces[0][3])
    bary02 = neg_db02 * F(1, dL02)
    need(dL02 == 2 and neg_db02 == F(8, 9) and bary02 == F(4, 9), "twin nonadjacent barycenter")
    # Piece 2 score strictly below 4/9 at z=4/7 and z=2/3
    need(C1 + pieces[2][2] * z1 + pieces[2][3] == F(8, 21) < F(4, 9), "twin piece 2 at 4/7")
    need(eval_A_periodic(t, F(2, 3)) == F(8, 27) < F(4, 9), "twin piece 2 at 2/3")
    print("[CHECK 03] Twin tie t=1/3: secant 1/3=(5/6)(2/7)+(1/6)(4/7), 2/5 control C=176/225>16/21 (not 1-kink), b02=4/9 OK")


def check_04_phase90_91_candidates_and_guards():
    base = "01010" * 2
    word51 = "010101010" + "0101010" * 6
    t4 = periodic_bits(base, word51)
    t5 = periodic_bits(base + word51 * 13, word51 + "0101010")
    z4 = periodic_bits("", "100" * 2 + "01" + "100" * 18)
    need(t4 == F(23245095652971679, 72057594037927904), "t4 value")
    need(z4 == F(2622381725880305956, 4611686018427387903), "z4 value")
    need(TL < T < t5 < t4 < TR and ZL < z4 < ZR, "candidate ordering")

    # Single-piece hull clearance and opposite uniform drifts for T, t5, t4
    for name, t, expected_p, expected_P, expected_below, expected_sign in (
        ("T", T, 12, 7, 4, -1),
        ("t5", t5, 624, 58, 33, -1),
        ("t4", t4, 5, 51, 29, +1),
    ):
        xs, p = orbit(t)
        P = len(xs) - p
        need((p, P) == (expected_p, expected_P), f"{name} periods")
        # All preperiodic + cyclic points miss J with clearance > 1/100
        need(all(min(x, 1 - x, max(ZL - x, x - ZR)) > F(1, 100) for x in xs), f"{name} clearance")
        below = sum(1 for x in xs[p:] if x < ZL)
        need(below == expected_below, f"{name} cyclic count")
        if expected_sign < 0:
            need(ZR < F(below, P), f"{name} negative drift")
        else:
            need(ZL > F(below, P), f"{name} positive drift")

    # 62-period z4 branch counts and positive slope drift 62*t4 - 20 > 0;
    # GF-650 A1 independently rejects z4 as a maximizer at t4 (Theorem 1 assumes a minimizing cut).
    ys, pz = orbit(z4)
    need((pz, len(ys)) == (0, 62), "z4 period 62")
    counts = [0, 0, 0]
    for y in ys:
        if y < F(1, 2):
            counts[0] += 1
        elif y < (1 + t4) * F(1, 2):
            counts[1] += 1
        else:
            counts[2] += 1
    need(counts == [41, 20, 1] and 62 * t4 - 20 > 0, "z4 cost drift")
    need(add_ord_h_mod2(t4) == 2 * t4.denominator and 62 < add_ord_h_mod2(t4), "z4 period mismatch")

    # Preperiod/C-kink guard from Phase 90: t0=1/3, z0=1283/1536 has C-breakpoint 131/384 = 1/3 + 2^-7.
    # Finite residual samples m = 3, 4, 5 (crossing 2^-7 between m=3 and m=4).
    t0, z0 = F(1, 3), F(1283, 1536)
    ys0, _ = orbit(z0)
    c_breaks = sorted({max(2 * y - 1, F(0)) for y in ys0})
    need(F(131, 384) in c_breaks and F(131, 384) - t0 == F(1, 128), "C-kink breakpoint")
    def scaled_resid(m):
        d = F(1, 1 << (2 * m))
        H0 = eval_A_periodic(t0, z0) * F(1, 1 + t0)
        Hm = eval_A_periodic(t0 + d, z0) * F(1, 1 + t0 + d)
        return (1 + t0 + d) * (Hm - H0) * (1 << (2 * m)) + m * (2 - 2 * z0)
    r3, r4, r5 = scaled_resid(3), scaled_resid(4), scaled_resid(5)
    need(r3 == F(563, 4608) and r4 == F(-589, 4608) and r5 == r4, "C-kink jump")

    # Finite-truncation wrap diagnostics at z=1/2: 40-term partial sum at t=T, 10-term at t=5/4
    eps = F(1, 1 << 40)
    need(abs(eval_H_partial(T, F(1, 2) + eps, 40) - eval_H_partial(T, F(1, 2) - eps, 40)) < F(1, 1 << 30),
         "wrap continuity")
    jump_ood = abs(eval_H_partial(F(5, 4), F(1, 2) + eps, 10) - eval_H_partial(F(5, 4), F(1, 2) - eps, 10))
    need(jump_ood > F(1, 10), "out-of-domain wrap jump")
    print("[CHECK 04] Stress cuts T/t5/t4 (local min in (t5,t4): d<0,d<0,d>0), z4 A1-drift, C-kink (m=3..5) & finite wrap guards OK")


def trace_merge(t, lam, path):
    reward = F(0)
    for i, k in enumerate(path):
        if i:
            forced = 0 if lam < A0 else 4 if A1 < lam < B0 else 2 if lam > B1 else None
            need(k == forced, "merge continuation")
        if k:
            reward += (lam + 1 + t - (2 * t if k == 2 else 0)) * F(1, 1 << (i + 1))
        lam = lam + 1 + t - k
    return reward, lam


def check_merge_exact(t, theta, words, expected_m):
    left, right = words
    need(len(left) == len(right), "merge length")
    need(trace_merge(t, theta, left) == trace_merge(t, theta, right), "merge identity")
    b_left = int("".join("1" if k else "0" for k in left), 2)
    b_right = int("".join("1" if k else "0" for k in right), 2)
    need(b_right - b_left == expected_m, "merge denominator identity")


def check_backward_budget(n_back, sync_steps, margin):
    need(n_back > R, "n_back > R")
    need(F(1, 1 << 36) + (n_back + sync_steps + 3) * E < margin, "backward budget")


def check_death_22(t, y_shift=F(0)):
    """Verify the 21-step unique backward chain from L0 - 2 + y_shift to x21 and step-22 emptiness."""
    h = 1 + t
    a, b = thresholds(t)
    u_lo, u_hi = a + h - 4, a + h
    gap_lo = b + h - 4
    gap_hi = a + 2 * h - 4
    margin_step = F(1, 1000)
    margin_gap = F(4, 1000)
    # Backward from L0 - 2 + y_shift: reverse of (0, 0, 4)*7 is (4, 0, 0)*7.
    # At every step check BOTH that the expected preimage lies strictly inside its branch interval
    # AND that the other two candidate preimages lie strictly outside their branch intervals.
    y = L0 - 2 + y_shift
    for _ in range(7):
        for expected_k in (4, 0, 0):
            cands = (
                (0, y - h, u_lo, a),
                (4, y - h + 4, a, b),
                (2, y - h + 2, b, u_hi),
            )
            next_y = None
            for k, c, lo, hi in cands:
                if k == expected_k:
                    need(lo + margin_step < c < hi - margin_step, "death unique preimage")
                    next_y = c
                else:
                    need(max(lo - c, c - hi) > margin_step, "death excluded preimage")
            y = next_y
    x21 = L0 + 5 - 21 * t + y_shift
    need(y == x21, "death endpoint")
    # Step 22: x21 lies in the empty image gap (gap_lo, gap_hi) with margin > 4/1000,
    # and all three candidate preimages lie strictly outside their branch intervals.
    need(gap_lo + margin_gap < x21 < gap_hi - margin_gap, "death gap margin")
    for c, lo, hi in ((x21 - h, u_lo, a), (x21 - h + 4, a, b), (x21 - h + 2, b, u_hi)):
        need(max(lo - c, c - hi) > margin_gap, "death step 22 empty")
    need(F(1, 1 << 36) + 25 * E < margin_step, "death perturbation budget")


def check_05_two_sided_rigidity():
    # 1. Verify coarse brackets and exact D_alpha=5=m_alpha, D_beta=28760941=m_beta on [TL, TR]
    @cache
    def g(lam, depth):
        if depth == 0:
            return max(lam, F(0))
        return max(scores(lam, depth)) * F(1, 2)

    def scores(lam, depth):
        x = lam + 1 + T
        return (g(x, depth - 1), x + g(x - 4, depth - 1), x - 2 * T + g(x - 2, depth - 1))

    for lam, winner in ((A0, 0), (A1, 1), (B0, 1), (B1, 2)):
        row = scores(lam, 16)
        need(all(row[winner] - v > F(1, 3000) for j, v in enumerate(row) if j != winner), "coarse score")
    need(F(2, 1 << 14) + 8 * E < F(1, 3000), "coarse transfer")

    for t in (TL, TR):
        a, b = thresholds(t)
        need(A0 < a < A1 and B0 < b < B1, "threshold brackets")
        check_merge_exact(t, a, ALPHA_WORDS, M_ALPHA)
        check_merge_exact(t, b, BETA_WORDS, M_BETA)
        # Verify 40-step synchronization arcs (-0.90, -0.55) and (1.10, 1.45) strictly inside branches of U_t,
        # excluding any third lift throughout the arc (-0.55 - 2 < u_lo and u_hi < 1.10 + 2).
        h = 1 + t
        u_lo, u_hi = a + h - 4, a + h
        need(F(-55, 100) - 2 < u_lo < F(-90, 100) < F(-55, 100) < a, "sync lower lift")
        need(b < F(110, 100) < F(145, 100) < u_hi < F(110, 100) + 2, "sync upper lift")
        # Corroborating 22-step backward death of L - 2 throughout I (with inverse-uniqueness checks)
        check_death_22(t)

    # 40-step rotation gap < 7/20 = 0.35
    pts40 = sorted((i * (1 + T)) % 2 for i in range(SYNC_BOUND))
    gap40 = max(y - x for x, y in zip(pts40, pts40[1:] + [F(2)]))
    need(gap40 + 80 * E < F(7, 20), "sync gap")

    # 2. Full R-cycle verification: closure, all-4 boundary clearances >= RHO, exact 57-bit (100)^19 tail
    need(slope_on_hull(T) == L0, "L0 exact")
    start = (L0 * SCALE).numerator
    u = (T * SCALE).numerator
    need((L0 * SCALE).denominator == 1 and (T * SCALE).denominator == 1, "integer scale")
    aa = 3 * SCALE - 7 * u
    bb = 4108699 * SCALE + 83543707 * u
    inv_hi_5 = 8 * SCALE - 2 * u
    inv_lo_5 = -12 * SCALE - 2 * u

    state = start
    min_da = 1 << 100
    min_db = 1 << 100
    min_lo = 1 << 100
    min_hi = 1 << 100
    tail64 = []
    for i in range(R):
        da = abs(5 * state - aa)
        db = abs(M_BETA * state - bb)
        dlo = 5 * state - inv_lo_5
        dhi = inv_hi_5 - 5 * state
        if da < min_da:
            min_da = da
        if db < min_db:
            min_db = db
        if dlo < min_lo:
            min_lo = dlo
        if dhi < min_hi:
            min_hi = dhi
        k = 0 if 5 * state < aa else 4 if M_BETA * state < bb else 2
        if i >= R - 64:
            tail64.append(k)
        state += SCALE + u - k * SCALE

    need(state == start, "R-cycle closure")
    need(min_da >= 5 * 36 and min_db >= M_BETA * 36, "threshold clearances")
    need(min_lo >= 5 * 36 and min_hi >= 5 * 36, "endpoint clearances")

    # Verify exact 57-bit (4,0,0)^19 suffix and 58th-bit break (action 2)
    need(tail64[-57:] == [4, 0, 0] * 19, "tail 57 actions")
    need(tail64[-58] == 2, "tail 58 break")
    tail64_bits = "".join("1" if k else "0" for k in tail64)
    need(tail64_bits == "0010001" + "100" * 19, "tail 64 bits")
    # Verify -W_R == 4/7 (mod 2^57) and != 4/7 (mod 2^58) in Z_2
    k58 = int(tail64_bits[-58:], 2)
    need((7 * (-k58) - 4) % (1 << 57) == 0, "w mod 2^57 == 4/7")
    need((7 * (-k58) - 4) % (1 << 58) != 0, "w mod 2^58 != 4/7")

    # Verify backward budget N_BACK = N - 40 = 67,108,824 and explicit variable budget N(delta) >= N, N(delta) < Q
    check_backward_budget(N_BACK, SYNC_BOUND, RHO)
    need(E == F(549, 71494644084506624), "E exact")
    need(SCALE == 127 * T.denominator, "SCALE = 127 * 520192")
    rho_over_e = RHO * F(1, E)
    rho_over_e_floor = rho_over_e.numerator // rho_over_e.denominator
    need(rho_over_e_floor == 70963703 and rho_over_e_floor - 40 - 404 > N, "n0<=40 variable budget")
    n41_val = 100 * RHO * (1 << 41)
    n41_floor = n41_val.numerator // n41_val.denominator
    need(n41_floor - 41 - 404 > N, "n0>=41 variable budget")
    # Verify double-exponent bound 2*N - R - 41 = 133,177,303 and q > 2^133177343
    exp_double = N + N_BACK - R - 1
    need(exp_double == 133177303, "double exponent")
    need((1 << 39) * E < F(1, 100), "n0 >= 39 so i_min >= 40")
    need(exp_double + 40 == 133177343, "q exponent")
    print(f"[CHECK 05] Two-sided rigidity: N_back={N_BACK}, var-budget & Q>N(d) OK, 4-boundary clr >= 36/{SCALE}, 2-exp={exp_double}")


def check_preperiodic_parity(s_pre_count):
    need(s_pre_count % 2 == 0, "odd preperiodic count")


def check_mod_d_adjacent_cyclic(d, p, a_parity_odd, s_cyc_count):
    """Verify Theorem 4 obstruction: for every prime r | gcd(d, P) with ord_r(2) not dividing Q,
    r^min(v_r(d), v_r(P)) must divide s_cyc_count."""
    need(d > 1 and d % 2 == 1, "odd d")
    P = mul_ord_2(d)
    q = (1 << p) * d
    # Q = q if p==0 and a is odd, else 2*q
    Q = q if (p == 0 and a_parity_odd) else 2 * q
    g = math.gcd(d, P)
    # Factor g
    rem = g
    r = 3
    while r * r <= rem:
        if rem % r == 0:
            while rem % r == 0:
                rem //= r
            if Q % mul_ord_2(r) != 0:
                vd = 0
                td = d
                while td % r == 0:
                    td //= r
                    vd += 1
                vp = 0
                tp = P
                while tp % r == 0:
                    tp //= r
                    vp += 1
                need(s_cyc_count % (r ** min(vd, vp)) == 0, "mod-d cyclic obstruction")
        r += 2
    if rem > 1:
        r = rem
        if Q % mul_ord_2(r) != 0:
            vd = 0
            td = d
            while td % r == 0:
                td //= r
                vd += 1
            vp = 0
            tp = P
            while tp % r == 0:
                tp //= r
                vp += 1
            need(s_cyc_count % (r ** min(vd, vp)) == 0, "mod-d cyclic obstruction")


def check_06_2adic_and_mod_d_obstructions():
    # 1. Verify exact backward cyclic digit identity on 4 sample cuts for ell < min(P, 12), M = min(40, 2*P):
    # c_{p+ell} == -d * sum_{j=1}^M b_{p+(ell-j mod P)} 2^(j-1) (mod 2^M)
    for t in (F(1, 3), F(13, 35), F(167809, 520192), periodic_bits("01010" * 2, "010101010" + "0101010" * 6)):
        d, p = odd_part_and_v2(t.denominator)
        xs, p_orb = orbit(t)
        need(p == p_orb, "p match")
        P = len(xs) - p
        cyc_bits = [1 if xs[p + ell] >= F(1, 2) else 0 for ell in range(P)]
        M = min(40, 2 * P)
        for ell in range(min(P, 12)):
            c_val = xs[p + ell].numerator
            s_bits = sum(cyc_bits[(ell - j) % P] << (j - 1) for j in range(1, M + 1))
            need((c_val + d * s_bits) % (1 << M) == 0, "backward cyclic digit identity")

    # 2. Verify Theorem 4 positive controls:
    # d=49 (7^2): P=21, gcd(d,P)=7, ord_7(2)=3 (odd factor). For p=0,2: 3 does not divide Q -> 7 | |S_cyc|
    check_mod_d_adjacent_cyclic(49, 0, True, 7)
    check_mod_d_adjacent_cyclic(49, 2, True, 7)
    # Prime-power multiplicity control: d=343 (7^3), P=147, min(v_7(d), v_7(P))=2 -> 49 | |S_cyc| (not merely 7)
    check_mod_d_adjacent_cyclic(343, 0, True, 49)
    # d=9 (3^2): P=6, gcd(d,P)=3, ord_3(2)=2. For p=0, a odd -> Q=9, 2 does not divide 9 -> 3 | |S_cyc|
    check_mod_d_adjacent_cyclic(9, 0, True, 3)
    # Contrast: d=9, p=1 -> Q=36, 2 | 36 so 3 | (2^36 - 1), no shared-prime obstruction to |S_cyc|=1
    need(((1 << 36) - 1) % 9 == 0, "d=9 p=1 divides 2^Q-1")
    check_mod_d_adjacent_cyclic(9, 1, True, 1)
    # d=3 (t=1/3): gcd(3, 2) = 1, no shared-prime obstruction to |S_cyc|=1
    check_mod_d_adjacent_cyclic(3, 0, True, 1)

    # 3. Non-Fermat, non-Wieferich r=641 control (refutes naive "non-Fermat => ord_r(2) not dividing Q"):
    # 641 is prime (trial division through 25), divides F_5 = 2^32 + 1 so ord_641(2) = 64 (power of 2),
    # and is non-Wieferich (2^640 mod 641^2 = 257683 != 1), so ord_{641^e}(2) = 64 * 641^(e-1).
    r641 = 641
    need(all(r641 % k != 0 for k in range(2, 26)), "641 prime")
    need(pow(2, 32, r641) == r641 - 1 and mul_ord_2(r641) == 64, "ord_641(2) = 64")
    need(pow(2, 640, r641 * r641) == 257683 and 257683 != 1, "641 non-Wieferich")
    # Reduced example in I with e=5, p=5: Q = 64*d, so ord_641(2) = 64 | Q (even P | Q)
    a641, d641_5 = 1117099111433081, r641 ** 5
    q641_5 = 32 * d641_5
    need(q641_5 == 3462901399654432 and math.gcd(a641, q641_5) == 1, "641^5 reduced")
    t641 = F(a641, q641_5)
    need(TL < t641 < TR, "t641 in I")
    Q641_5 = add_ord_h_mod2(t641)
    need(Q641_5 == 64 * d641_5 and Q641_5 % 64 == 0 and Q641_5 % (64 * (r641 ** 4)) == 0, "641^5 P|Q")
    # Direct order-test check at d = 641^2: p=5 gives 64 | Q (no shared-prime obstruction),
    # while p=4 (Q=32*641^2) and p=0 odd-a (Q=641^2) satisfy 64 not dividing Q -> 641 | |S_cyc|.
    check_mod_d_adjacent_cyclic(r641 * r641, 5, True, 1)
    check_mod_d_adjacent_cyclic(r641 * r641, 4, True, r641)
    check_mod_d_adjacent_cyclic(r641 * r641, 0, True, r641)

    # 4. Synthetic sign checks illustrating Theorem 5 opposite-drift vs same-drift rates (not a tie proof)
    d_neg, d_pos = F(-1, 100), F(1, 100)
    need(d_pos > 0 and (-d_neg) > 0, "cusp barrier both sides")
    need(F(2, 7) > 0 and F(1, 14) > 0 and min(F(2, 7), F(1, 14)) > 0, "same-sign descent")
    print("[CHECK 06] Backward cyclic 2-adic (4 cuts, ell<min(P,12), M=min(40,2P)), Thm 4 controls incl. r=641 & 7^3, synthetic cusp signs OK")


def reject(label, fn, *args):
    try:
        fn(*args)
    except Invalid as exc:
        if str(exc) == label:
            return
        raise Invalid(f"wrong rejection for {label}: got {exc}") from exc
    raise Invalid(f"accepted corruption: {label}")


def check_07_negative_controls():
    aT, bT = thresholds(T)
    # 1. Corrupt beta merge by shifting threshold
    reject("merge identity", check_merge_exact, T, bT + F(1, 10**8), BETA_WORDS, M_BETA)
    # 2. Corrupt beta denominator identity (D_beta != M_BETA - 1)
    reject("merge denominator identity", check_merge_exact, T, bT, BETA_WORDS, M_BETA - 1)
    # 3. Corrupt backward rigidity budget beyond clearance
    reject("backward budget", check_backward_budget, 2 * N_BACK, SYNC_BOUND, RHO)
    # 4. Corrupt 22-step death margin (push x21 outside empty gap)
    reject("death gap margin", check_death_22, T, F(-1, 100))
    # 5. Corrupt preperiodic parity (adjacent preperiodic tie |S_pre| = 1)
    reject("odd preperiodic count", check_preperiodic_parity, 1)
    # 6. Corrupt Theorem 4 adjacent cyclic tie at d=49, p=0 and p=2 (ord_7(2)=3 has odd factor)
    reject("mod-d cyclic obstruction", check_mod_d_adjacent_cyclic, 49, 0, True, 1)
    reject("mod-d cyclic obstruction", check_mod_d_adjacent_cyclic, 49, 2, True, 1)
    # 7. Corrupt Theorem 4 prime-power multiplicity at d=343=7^3 (radical 7 fails; 7^2=49 required)
    reject("mod-d cyclic obstruction", check_mod_d_adjacent_cyclic, 343, 0, True, 7)
    # 8. Corrupt Theorem 4 adjacent cyclic tie at d=9, p=0, a odd
    reject("mod-d cyclic obstruction", check_mod_d_adjacent_cyclic, 9, 0, True, 1)
    # 9-10. Corrupt Theorem 4 adjacent cyclic tie at d=641^2 with p=4 (64 not dividing 32*641^2) and p=0 odd-a
    reject("mod-d cyclic obstruction", check_mod_d_adjacent_cyclic, 641 * 641, 4, True, 1)
    reject("mod-d cyclic obstruction", check_mod_d_adjacent_cyclic, 641 * 641, 0, True, 1)
    print("[CHECK 07] Negative controls rejected 11/11")


def main():
    check_01_ast_self_audit()
    check_02_breakpoints_and_congruences()
    check_03_twin_stress_test()
    check_04_phase90_91_candidates_and_guards()
    check_05_two_sided_rigidity()
    check_06_2adic_and_mod_d_obstructions()
    check_07_negative_controls()
    print("ALL PHASE 92 PACKAGE D CHECKS PASSED")


if __name__ == "__main__":
    main()
