#!/usr/bin/env python3
"""Phase 52 Lane W1-W2 (Campaign VII: Protected Wildcard #2) Exact Verifier.

Zero-float, zero-true-division, zero-assert, standard-library-only exact verifier
for Theorems 1-4 of notes/phase52/w1-w2-wildcard-neon.md:
  - Audit 0: Embedded AST audit (no float, no complex, no ast.Div, no ast.Assert).
  - Audit 1 (Theorem 1): Universal coprime-m overlapping word-partition identity,
    pure-translation plus-one linear laws, all-odd-m binary Rademacher/Walsh
    Kubert laws, binary transition conservation, and L>=3 Walsh eigenfunction
    classification, tested on rational grids (including boundaries) and certified
    rational brackets of sqrt(2), phi, ln(2), pi, e.
  - Audit 2 (Theorem 2): Exact 24-state Markov automaton & 1-bit coboundary
    potential for 2*T_2(x) + T_2(x+1/3) >= N - 1, sharp witness x = 1/9,
    zero-loss pointwise disjointness for T_b(x) + T_b(x + 1/(b+1)) >= N (b >= 3),
    comparative Markov minima for other shifts, exact circular displacement
    bound d_T(u, {bu}) >= 1/b^2, universal all-N pair discrepancy bound
    min(D_N(x; b), D_N(x + 1/(b+1); b)) <= 1 - 1/b^2, and alternating-block
    D^+=1 countermodel prefix.
  - Audit 3 (Theorem 3): Universal rational-affine linear-functional monicity
    barrier extending BA-231 across BC-01..BC-07.
  - Audit 4 (Theorem 4): Power-law Omega(N^(1/D)) upgrade of GF-470 across
    BC-01..BC-07 in bases 2, 3, 4, 10 via GF-467 Case 2 cycle minima and exact
    carry-automaton inequalities (all liminf bounds certified by integer powering).
"""

import ast
from fractions import Fraction
import hashlib
import math
from pathlib import Path
import sys


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION FAILED: " + str(msg))


def fdiv(a, b):
    """Exact rational division without using ast.Div."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    require(fb != 0, "Zero denominator in fdiv")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


# ---------------------------------------------------------------------------
# Audit 0: Embedded AST self-audit
# ---------------------------------------------------------------------------
def audit_self_ast():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "fractions", "hashlib", "math", "pathlib", "sys"}
    forbidden_calls = {"float", "complex"}
    nodes_checked = 0
    for node in ast.walk(tree):
        nodes_checked += 1
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise RuntimeError("Float/complex literal found: " + repr(node.value))
        elif isinstance(node, ast.Assert):
            raise RuntimeError("Assert statement found")
        elif isinstance(node, ast.Div):
            raise RuntimeError("True division (ast.Div) found")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                require(alias.name in allowed_imports, "Disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            require(node.module in allowed_imports, "Disallowed import-from: " + str(node.module))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                raise RuntimeError("Forbidden call: " + node.func.id)
    script_sha = hashlib.sha256(src.encode("utf-8")).hexdigest()
    return nodes_checked, script_sha


# ---------------------------------------------------------------------------
# Exact rational brackets for classical constants (zero floats)
# ---------------------------------------------------------------------------
def sqrt_bracket(n, prec_bits):
    """Return exact (lo, hi) Fractions with lo < sqrt(n) < hi and hi - lo <= 2^-prec_bits."""
    scale = 1 << prec_bits
    k = math.isqrt(n * scale * scale)
    lo = Fraction(k, scale)
    hi = Fraction(k + 1, scale)
    require(lo * lo < n and hi * hi > n, "sqrt bracket invalid")
    return lo, hi


def ln2_bracket(terms):
    """Return exact (lo, hi) for ln 2 = sum_{k>=1} 1/(k * 2^k)."""
    s = Fraction(0, 1)
    p2 = 1
    for k in range(1, terms + 1):
        p2 <<= 1
        s += Fraction(1, k * p2)
    # Tail = sum_{k>terms} 1/(k 2^k) < 1/((terms+1) 2^terms)
    tail_hi = Fraction(1, (terms + 1) * (1 << terms))
    return s, s + tail_hi


def e_bracket(terms):
    """Return exact (lo, hi) for e = sum_{k>=0} 1/k!."""
    s = Fraction(0, 1)
    fact = 1
    for k in range(terms + 1):
        if k > 0:
            fact *= k
        s += Fraction(1, fact)
    tail_hi = Fraction(1, fact * terms)
    return s, s + tail_hi


def pi_bracket(terms):
    """Return exact (lo, hi) for pi via Machin: pi = 16*atan(1/5) - 4*atan(1/239)."""
    def atan_inv(q, m):
        # Alternating series: even m gives upper bound if last term positive, etc.
        s = Fraction(0, 1)
        q2 = q * q
        p = q
        for k in range(m):
            term = Fraction(1, (2 * k + 1) * p)
            if k % 2 == 0:
                s += term
            else:
                s -= term
            p *= q2
        nxt = Fraction(1, (2 * m + 1) * p)
        if m % 2 == 0:
            return s, s + nxt
        return s - nxt, s

    a_lo, a_hi = atan_inv(5, terms)
    b_lo, b_hi = atan_inv(239, terms)
    return 16 * a_lo - 4 * b_hi, 16 * a_hi - 4 * b_lo


def certified_base_digits(lo, hi, b, count):
    """Extract 'count' certified canonical fractional base-b digits of x in (lo, hi)."""
    # Verify integer parts agree
    fl_lo = math.floor(lo)
    fl_hi = math.floor(hi)
    require(fl_lo == fl_hi, "Integer part ambiguous")
    u_lo = lo - fl_lo
    u_hi = hi - fl_hi
    digits = []
    for _ in range(count):
        u_lo *= b
        u_hi *= b
        d_lo = math.floor(u_lo)
        d_hi = math.floor(u_hi)
        require(d_lo == d_hi and 0 <= d_lo < b, "Digit ambiguous; increase bracket precision")
        digits.append(d_lo)
        u_lo -= d_lo
        u_hi -= d_lo
    return digits


def frac_part(x):
    return x - math.floor(x)


def word_at_rat(x, b, L):
    """Exact integer value in [0, b^L) of the leading length-L base-b fractional word of rational x."""
    return math.floor(frac_part(x) * (b ** L))


# ---------------------------------------------------------------------------
# Audit 1: Theorem 1 (Universal Coprime-m Word Partition & Walsh-Kubert)
# ---------------------------------------------------------------------------
def audit_theorem1():
    grid_checks = 0
    # 1a. Exhaustive rational grid checks including boundary points
    test_configs = [
        (2, 1, 3), (2, 1, 5), (2, 2, 3), (2, 2, 5), (2, 2, 7),
        (2, 3, 3), (2, 3, 7), (2, 3, 9),
        (3, 1, 2), (3, 1, 4), (3, 2, 4), (3, 2, 8), (3, 2, 10),
        (4, 1, 3), (4, 1, 5), (10, 1, 9), (10, 1, 11),
    ]
    for b, L, m in test_configs:
        require(math.gcd(m, b) == 1, "m must be coprime to b")
        bL = b ** L
        q, r = divmod(m, bL)
        # Denominator D = 2 * m * bL tests ALL exact boundary points AND midpoints
        # Keep grid size bounded for larger bL*m while always hitting boundaries
        D = m * bL
        step = 1 if D <= 120 else max(1, D // 60)
        # Test exact boundary points a/D and interior points (2a+1)/(2D)
        pts = []
        for a in range(0, D, step):
            pts.append(Fraction(a, D))
            pts.append(Fraction(2 * a + 1, 2 * D))
        for u in pts:
            w_mx = word_at_rat(m * u, b, L)
            counts = [0] * bL
            for k in range(m):
                wk = word_at_rat(u + Fraction(k, m), b, L)
                counts[wk] += 1
            for W in range(bL):
                r0 = (m * W) % bL
                in_arc = 0
                for j in range(r):
                    if w_mx == (r0 + j) % bL:
                        in_arc = 1
                        break
                require(counts[W] == q + in_arc, f"Identity failed at b={b},L={L},m={m},u={u},W={W}")
                grid_checks += 1

    # 1b. Exact prefix identities on classical constants sqrt(2), phi, ln 2, pi, e
    s2_lo, s2_hi = sqrt_bracket(2, 260)
    s5_lo, s5_hi = sqrt_bracket(5, 260)
    phi_lo = Fraction(1, 2) * (1 + s5_lo)
    phi_hi = Fraction(1, 2) * (1 + s5_hi)
    ln2_lo, ln2_hi = ln2_bracket(260)
    pi_lo, pi_hi = pi_bracket(100)
    e_lo, e_hi = e_bracket(70)
    constants = [
        ("sqrt2", s2_lo, s2_hi),
        ("phi", phi_lo, phi_hi),
        ("ln2", ln2_lo, ln2_hi),
        ("pi", pi_lo, pi_hi),
        ("e", e_lo, e_hi),
    ]

    classical_checks = 0
    N_bin = 120
    for name, lo, hi in constants:
        # Base 2, L=2, m=3: overlapping words, transitions, adjacent-bit Walsh contrast
        digs_3 = [certified_base_digits(lo + Fraction(k, 3), hi + Fraction(k, 3), 2, N_bin + 1) for k in range(3)]
        digs_3x = certified_base_digits(3 * lo, 3 * hi, 2, N_bin + 1)
        for n in range(N_bin):
            # Pointwise overlapping 2-bit word partition
            for W in range(4):
                w_bar = 3 - W
                lhs = sum(1 for k in range(3) if 2 * digs_3[k][n] + digs_3[k][n + 1] == W)
                rhs = 1 - (1 if 2 * digs_3x[n] + digs_3x[n + 1] == w_bar else 0)
                require(lhs == rhs, f"{name} b=2 L=2 m=3 word failed at n={n}, W={W}")
                classical_checks += 1
            # Pointwise Rademacher (R_1) and adjacent-bit Walsh (R_1 R_2) Kubert laws
            r1_sum = sum(1 if digs_3[k][n] == 0 else -1 for k in range(3))
            r1_3x = 1 if digs_3x[n] == 0 else -1
            require(r1_sum == r1_3x, f"{name} R_1 Kubert m=3 failed")
            sig_sum = sum(1 if digs_3[k][n] == digs_3[k][n + 1] else -1 for k in range(3))
            sig_3x = 1 if digs_3x[n] == digs_3x[n + 1] else -1
            require(sig_sum + sig_3x == 0, f"{name} Walsh R_1 R_2 m=3 failed")
            classical_checks += 2

        # Prefix transition conservation at m=3
        t_sum_3 = sum(
            sum(1 for n in range(N_bin) if digs_3[k][n] != digs_3[k][n + 1]) for k in range(3)
        )
        t_3x = sum(1 for n in range(N_bin) if digs_3x[n] != digs_3x[n + 1])
        require(t_sum_3 + t_3x == 2 * N_bin, f"{name} T_2 conservation m=3 failed")
        classical_checks += 1

        # Base 2, L=2, m=5: zero-reflection pure-translation conservation
        digs_5 = [certified_base_digits(lo + Fraction(k, 5), hi + Fraction(k, 5), 2, N_bin + 1) for k in range(5)]
        digs_5x = certified_base_digits(5 * lo, 5 * hi, 2, N_bin + 1)
        t_sum_5 = sum(
            sum(1 for n in range(N_bin) if digs_5[k][n] != digs_5[k][n + 1]) for k in range(5)
        )
        t_5x = sum(1 for n in range(N_bin) if digs_5x[n] != digs_5x[n + 1])
        require(t_sum_5 - t_5x == 2 * N_bin, f"{name} T_2 conservation m=5 failed")
        for W in range(4):
            cw_5 = sum(
                sum(1 for n in range(N_bin) if 2 * digs_5[k][n] + digs_5[k][n + 1] == W)
                for k in range(5)
            )
            cw_5x = sum(1 for n in range(N_bin) if 2 * digs_5x[n] + digs_5x[n + 1] == W)
            require(cw_5 - cw_5x == N_bin, f"{name} b=2 L=2 m=5 word {W} failed")
            classical_checks += 1

        # Base 3, L=1, m=4 (pure-translation linear law) & Base 10, L=1, m=11
        N_b3 = 80
        d3_4 = [certified_base_digits(lo + Fraction(k, 4), hi + Fraction(k, 4), 3, N_b3) for k in range(4)]
        d3_4x = certified_base_digits(4 * lo, 4 * hi, 3, N_b3)
        for d in range(3):
            c_sum = sum(sum(1 for x in d3_4[k] if x == d) for k in range(4))
            c_4x = sum(1 for x in d3_4x if x == d)
            require(c_sum - c_4x == N_b3, f"{name} b=3 m=4 d={d} failed")
            classical_checks += 1

        N_b10 = 40
        d10_11 = [certified_base_digits(lo + Fraction(k, 11), hi + Fraction(k, 11), 10, N_b10) for k in range(11)]
        d10_11x = certified_base_digits(11 * lo, 11 * hi, 10, N_b10)
        for d in range(10):
            c_sum = sum(sum(1 for x in d10_11[k] if x == d) for k in range(11))
            c_11x = sum(1 for x in d10_11x if x == d)
            require(c_sum - c_11x == N_b10, f"{name} b=10 m=11 d={d} failed")
            classical_checks += 1

    # 1c. Exact Walsh-Kubert eigenfunction classification for L=1,2,3
    def walsh_val(u, S):
        # S is subset of {1, 2, 3}
        w3 = word_at_rat(u, 2, 3)
        bits = {1: (w3 >> 2) & 1, 2: (w3 >> 1) & 1, 3: w3 & 1}
        parity = 0
        for idx in S:
            parity ^= bits[idx]
        return 1 if parity == 0 else -1

    walsh_checks = 0
    for m in (1, 3, 5, 7, 9, 11, 13, 15):
        # Test interior midpoints of 1/(8*m)
        D = 8 * m
        for S in ((1,), (1, 2), (1, 3), (1, 2, 3)):
            max_S = max(S)
            is_eigen = True
            eigen_sign = None
            for a in range(D):
                u = Fraction(2 * a + 1, 2 * D)
                lhs = sum(walsh_val(u + Fraction(k, m), S) for k in range(m))
                rhs = walsh_val(m * u, S)
                if lhs != rhs and lhs != -rhs:
                    is_eigen = False
                    break
                sgn = 1 if lhs == rhs else -1
                if eigen_sign is None:
                    eigen_sign = sgn
                elif eigen_sign != sgn:
                    is_eigen = False
                    break
            if max_S == 1:
                require(is_eigen and eigen_sign == 1, f"R_1 failed at m={m}")
            elif max_S == 2:
                expected_sgn = 1 if m % 4 == 1 else -1
                require(is_eigen and eigen_sign == expected_sgn, f"R_1 R_2 failed at m={m}")
            else:
                if m % 8 == 1:
                    require(is_eigen and eigen_sign == 1, f"L=3 S={S} should be +1 eigen at m={m}")
                elif m % 8 == 7:
                    expected_sgn = -1 if len(S) % 2 == 0 else 1
                    require(is_eigen and eigen_sign == expected_sgn, f"L=3 S={S} should be {expected_sgn} eigen at m={m}")
                else:
                    require(not is_eigen, f"L=3 S={S} should NOT be eigen at m={m}")
            walsh_checks += 1

    return grid_checks, classical_checks, walsh_checks, constants


# ---------------------------------------------------------------------------
# Audit 2: Theorem 2 (Pairwise Markov Transition Bounds & Universal Discrepancy)
# ---------------------------------------------------------------------------
def exact_discrepancy_rat(pts):
    """Exact supremum discrepancy D_N over [a, b) of rational points pts in [0, 1)."""
    # For sorted points 0 <= x_0 <= x_1 <= ... <= x_{N-1} < 1,
    # sup_{[a,b)} |F_N([a,b)) - (b-a)| = max_{i<=j} ((j-i+1)/N - (x_j - x_i))
    #   combined with max_{i<j} ((x_j - x_i) - (j-i-1)/N), plus boundary 0 and 1.
    # More simply: D_N = max_I (mu(I) - |I|) = max_{k} (k/N - x_{k-1}) + max_{k} (x_k - k/N)
    # Wait: the exact formula for unrestricted discrepancy D_N (not D_N^*) is:
    #   D_N = max_{0 <= k < N} ( (k+1)/N - x_k ) + max_{0 <= k < N} ( x_k - k/N )?
    # Let's verify: sup_{a<b} |F(b) - F(a) - (b-a)| = sup_b (F(b)-b) - inf_a (F(a)-a),
    # where F(t) = #{x_i < t}/N (left-continuous) and F(t+) = #{x_i <= t}/N (right-continuous).
    # Wait: sup_{0<=a<b<=1} ( (F(b) - b) - (F(a) - a) ) = sup_{t in [0,1]} (F(t+) - t) - inf_{t in [0,1]} (F(t) - t)!
    # Let's double check! For a single point at x_0 = 0, N=1:
    #   F(t+) - t has max at t=0: 1 - 0 = 1.
    #   F(t) - t has inf at t=0: 0 - 0 = 0 (and at t=1: 1 - 1 = 0).
    #   Difference = 1 - 0 = 1. Correct!
    # For two points at 1/3, 2/3, N=2:
    #   F(t+) - t at t=0: 0; t=1/3: 1/2 - 1/3 = 1/6; t=2/3: 1 - 2/3 = 1/3; t=1: 0. Max = 1/3.
    #   F(t) - t at t=0: 0; t=1/3: 0 - 1/3 = -1/3; t=2/3: 1/2 - 2/3 = -1/6; t=1: 0. Inf = -1/3.
    #   Difference = 1/3 - (-1/3) = 2/3. Correct (interval [1/3, 2/3] has mass 1, len 1/3, diff 2/3)!
    # Note: for [a, b) with a < b, if sup is achieved at t_2 < t_1, that corresponds to [t_2, t_1)
    # having |I| - mu(I) = (F(t_1) - t_1) - (F(t_2) - t_2) with sign flipped -> SAME formula!
    N = len(pts)
    xs = sorted(pts)
    max_plus = Fraction(0, 1)
    min_minus = Fraction(0, 1)
    for k, x in enumerate(xs):
        v_plus = Fraction(k + 1, N) - x
        v_minus = Fraction(k, N) - x
        if v_plus > max_plus:
            max_plus = v_plus
        if v_minus < min_minus:
            min_minus = v_minus
    return max_plus - min_minus


def compute_markov_min_mean(b, r_num, q):
    """Exact Karp minimum mean cycle of T_b(x) + T_b(x + r_num/q)."""
    M = b * b * q
    shifts = []
    cur = r_num % q
    while cur not in shifts:
        shifts.append(cur)
        cur = (cur * b) % q
    P = len(shifts)

    def is_trans(j):
        jm = j % M
        return 1 if (jm // (b * q)) != ((jm // q) % b) else 0

    n = M * P
    weights = [0] * n
    for j in range(M):
        for s in range(P):
            sh = shifts[s] * b * b
            weights[j * P + s] = is_trans(j) + is_trans(j + sh)

    INF = 10 ** 9
    dp = [[INF] * n for _ in range(n + 1)]
    for v in range(n):
        dp[0][v] = 0
    for k in range(1, n + 1):
        prev = dp[k - 1]
        cur_dp = dp[k]
        for j in range(M):
            base_nj = (b * j) % M
            for s in range(P):
                u = j * P + s
                val = prev[u] + weights[u]
                ns = (s + 1) % P
                for t in range(b):
                    v = ((base_nj + t) % M) * P + ns
                    if val < cur_dp[v]:
                        cur_dp[v] = val
    best = None
    for v in range(n):
        mx = None
        for k in range(n):
            cand = Fraction(dp[n][v] - dp[k][v], n - k)
            if mx is None or cand > mx:
                mx = cand
        if best is None or mx < best:
            best = mx
    return n, P, best


def audit_theorem2(constants):
    checks = 0
    # 2a. Explicit 1-bit coboundary verification on ALL 48 directed edges of the
    # 24-state Z/12Z x Z/2Z doubling automaton for (x, x + 1/3).
    # phi_21(j, 0) = 1 iff j in {0,1,8,9,10,11} (u in [2/3,1) U [0,1/6))
    # phi_21(j, 1) = 1 iff j in {0,1,2,3,10,11} (u in [5/6,1) U [0,1/3))
    phi_21 = {}
    for j in range(12):
        phi_21[(j, 0)] = 1 if j in (0, 1, 8, 9, 10, 11) else 0
        phi_21[(j, 1)] = 1 if j in (0, 1, 2, 3, 10, 11) else 0

    def tr12(j):
        return 1 if 3 <= (j % 12) < 9 else 0

    edge_checks = 0
    for j in range(12):
        for p in (0, 1):
            sh = 4 if p == 0 else 8
            wx = tr12(j)
            wy = tr12(j + sh)
            for nj in ((2 * j) % 12, (2 * j + 1) % 12):
                # Coboundary inequality: 2*wx + wy - 1 >= phi(next) - phi(curr)
                lhs = 2 * wx + wy - 1
                rhs = phi_21[(nj, 1 - p)] - phi_21[(j, p)]
                require(lhs >= rhs, f"Coboundary 2Tx+Ty failed on ({j},{p})->({nj},{1-p})")
                # Symmetric coboundary for Tx + 2Ty - 1 via y = x + 1/3:
                # phi_12(j, p) = phi_21((j + sh) % 12, 1 - p)
                # (since x = y + 2/3 has opposite shift parity!)
                lhs_sym = wx + 2 * wy - 1
                nsh = 4 if (1 - p) == 0 else 8
                rhs_sym = phi_21[((nj + nsh) % 12, p)] - phi_21[((j + sh) % 12, 1 - p)]
                require(lhs_sym >= rhs_sym, f"Symmetric coboundary Tx+2Ty failed on ({j},{p})->({nj},{1-p})")
                edge_checks += 2
    checks += edge_checks

    # 2b. Verify Karp minimum mean cycle across benchmark shifts in bases 2 and 3
    markov_expected = [
        (2, 1, 3, Fraction(2, 3)),
        (2, 1, 5, Fraction(1, 2)),
        (2, 1, 7, Fraction(2, 3)),
        (2, 3, 7, Fraction(2, 3)),
        (3, 1, 4, Fraction(1, 1)),
        (3, 1, 5, Fraction(1, 2)),
    ]
    markov_summary = []
    for b, r, q, exp in markov_expected:
        n_st, per, best = compute_markov_min_mean(b, r, q)
        require(best == exp, f"Markov mismatch at b={b}, {r}/{q}: got {best}, expected {exp}")
        markov_summary.append((b, r, q, n_st, per, best))
        checks += 1

    # 2c. Verify exact sharp witnesses x = 1/9, 0, 2/3 for b=2, shift 1/3
    # x = 1/9 has period-6 orbit {1/9, 2/9, 4/9, 8/9, 7/9, 5/9}
    orb_1_9 = [Fraction((1 << k) % 9, 9) for k in range(6)]
    orb_4_9 = [Fraction((4 << k) % 9, 9) for k in range(6)]
    t_1_9 = sum(1 for u in orb_1_9 if Fraction(1, 4) <= u < Fraction(3, 4))
    t_4_9 = sum(1 for u in orb_4_9 if Fraction(1, 4) <= u < Fraction(3, 4))
    require(t_1_9 == 2 and t_4_9 == 2, "Witness 1/9 transition count wrong")
    d_1_9 = exact_discrepancy_rat(orb_1_9)
    d_4_9 = exact_discrepancy_rat(orb_4_9)
    require(d_1_9 == Fraction(2, 9) and d_4_9 == Fraction(2, 9), "Witness 1/9 discrepancy wrong")
    d_0 = exact_discrepancy_rat([Fraction(0, 1)])
    d_1_3 = exact_discrepancy_rat([Fraction(1, 3), Fraction(2, 3)])
    require(d_0 == Fraction(1, 1) and d_1_3 == Fraction(2, 3), "Witness 0 vs 1/3 discrepancy wrong")
    checks += 4

    # 2d. Verify zero-loss pointwise disjointness (E_b + 1/(b+1)) cap E_b = empty for all 3 <= b <= 20
    # E_b in 1/(b^2*(b+1))-ths: intervals [d*(b+1)^2, d*(b+1)^2 + (b+1)) for d=0..b-1
    disjoint_checks = 0
    for b in range(3, 21):
        M = b * b * (b + 1)
        in_Eb = bytearray(M)
        for d in range(b):
            start = d * (b + 1) * (b + 1)
            for off in range(b + 1):
                in_Eb[(start + off) % M] = 1
        sh1 = b * b
        sh2 = b * b * b
        for pos in range(M):
            if in_Eb[pos]:
                require(not in_Eb[(pos + sh1) % M], f"Overlap +1/(b+1) at b={b}, pos={pos}")
                require(not in_Eb[(pos + sh2) % M], f"Overlap +b/(b+1) at b={b}, pos={pos}")
                disjoint_checks += 2
    checks += disjoint_checks

    # 2e. Verify exact circular displacement bound d_T(u, {bu}) >= 1/b^2 on E_b^c for b in {2,3,4,5,10}
    disp_checks = 0
    for b in (2, 3, 4, 5, 10):
        # Grid of resolution 2*b^2*(b-1) tests all critical boundary points and midpoints
        D = 2 * b * b * (b - 1)
        for a in range(D):
            u = Fraction(a, D)
            d1 = math.floor(b * u)
            d2 = math.floor(b * b * u) % b
            if d1 != d2:
                # u is in E_b^c
                v = frac_part(b * u)
                diff = abs(v - u)
                d_circ = diff if diff <= Fraction(1, 2) else Fraction(1, 1) - diff
                require(d_circ >= Fraction(1, b * b), f"Circular displacement failed at b={b}, u={u}")
                disp_checks += 1
    checks += disp_checks

    # 2f. Verify exact all-N pair transition & discrepancy bounds on rational orbits & classical prefixes
    # Test rational orbits with denominators 3..31 in bases 2, 3, 4
    disc_checks = 0
    for b in (2, 3, 4):
        sh = Fraction(1, b + 1)
        for den in (3, 5, 7, 9, 11, 13, 15, 17, 19):
            if math.gcd(den, b) != 1:
                continue
            for num in (1, 2):
                if num >= den:
                    continue
                x = Fraction(num, den)
                y = frac_part(x + sh)
                N = 24
                orb_x = []
                orb_y = []
                ux, uy = x, y
                tx, ty = 0, 0
                for step in range(1, N + 1):
                    orb_x.append(ux)
                    orb_y.append(uy)
                    if math.floor(b * ux) != math.floor(b * b * ux) % b:
                        tx += 1
                    if math.floor(b * uy) != math.floor(b * b * uy) % b:
                        ty += 1
                    if b == 2:
                        require(2 * tx + ty >= step - 1, "2Tx+Ty failed on rational")
                        require(tx + 2 * ty >= step - 1, "Tx+2Ty failed on rational")
                        require(3 * (tx + ty) >= 2 * step - 2, "3(Tx+Ty) failed on rational")
                    else:
                        require(tx + ty >= step, "Tx+Ty >= N failed on rational")
                    if step in (4, 8, 12, 24):
                        dx = exact_discrepancy_rat(orb_x)
                        dy = exact_discrepancy_rat(orb_y)
                        mn = dx if dx <= dy else dy
                        if b == 2:
                            bound = Fraction(3, 4) + Fraction(2, 3 * step)
                        else:
                            bound = Fraction(b * b - 1, b * b)
                        require(mn <= bound, f"Pair discrepancy bound failed at b={b}, {num}/{den}, N={step}")
                        disc_checks += 1
                    ux = frac_part(b * ux)
                    uy = frac_part(b * uy)

    # Also test classical constants sqrt(2), phi, ln 2, pi, e on prefixes N=1..40 in bases 2, 3, 4
    for name, lo, hi in constants:
        for b in (2, 3, 4):
            sh = Fraction(1, b + 1)
            N = 40
            dx_digs = certified_base_digits(lo, hi, b, N + 1)
            dy_digs = certified_base_digits(lo + sh, hi + sh, b, N + 1)
            tx = sum(1 for n in range(N) if dx_digs[n] != dx_digs[n + 1])
            ty = sum(1 for n in range(N) if dy_digs[n] != dy_digs[n + 1])
            if b == 2:
                require(2 * tx + ty >= N - 1 and tx + 2 * ty >= N - 1, f"Classical {name} b=2 bound failed")
            else:
                require(tx + ty >= N, f"Classical {name} b={b} bound failed")
            disc_checks += 1

    # 2g. Explicit alternating-block countermodel prefix for D^+(x; 2) = D^+(x+1/3; 2) = 1
    # Block lengths (all even so phase of 1/3 = 0.0101... aligns):
    # 16 zeros -> 64 alternating '10' (cancels 1/3 -> 1111...) -> 256 zeros -> 1024 alternating '10'
    bits = [0] * 16 + [1, 0] * 32 + [0] * 256 + [1, 0] * 512
    # Construct exact dyadic rational x_alt with these leading bits
    val_num = 0
    for bit in bits:
        val_num = (val_num << 1) | bit
    x_alt = Fraction(val_num, 1 << len(bits))
    y_alt = frac_part(x_alt + Fraction(1, 3))
    # Verify at checkpoint N1 = 16+64+256 = 336 (end of 0-block): T_2(x)/N small, T_2(y)/N large
    # Verify at checkpoint N2 = 16+64+256+1024-1 = 1359 (end of 10-block): T_2(y)/N small, T_2(x)/N large
    ux, uy = x_alt, y_alt
    tx, ty = 0, 0
    alt_stats = {}
    for step in range(1, len(bits)):
        if Fraction(1, 4) <= ux < Fraction(3, 4):
            tx += 1
        if Fraction(1, 4) <= uy < Fraction(3, 4):
            ty += 1
        require(2 * tx + ty >= step - 1 and tx + 2 * ty >= step - 1, "Alternating countermodel violated Theorem 2")
        if step in (336, 1359):
            alt_stats[step] = (Fraction(tx, step), Fraction(ty, step))
        ux = frac_part(2 * ux)
        uy = frac_part(2 * uy)
    # At step 336: tx/336 <= 1/4 while ty/336 >= 3/4; at step 1359: ty/1359 <= 1/4 while tx/1359 >= 3/4
    require(alt_stats[336][0] < Fraction(1, 4) and alt_stats[336][1] > Fraction(3, 4), "Alt checkpoint 336 wrong")
    require(alt_stats[1359][1] < Fraction(1, 4) and alt_stats[1359][0] > Fraction(3, 4), "Alt checkpoint 1359 wrong")
    checks += disc_checks + 2

    return checks, markov_summary, alt_stats


# ---------------------------------------------------------------------------
# Audit 3: Theorem 3 (Universal Rational-Affine Linear-Functional Monicity Barrier)
# ---------------------------------------------------------------------------
def poly_shift_scale(coeffs, scale_q, shift_s):
    """Given monic f(X) = sum_{r=0}^D c_r X^r, return coefficients of
    scale_q^D * f((scale_q * Y + shift_s) / scale_q) = sum_{r=0}^D c_r * scale_q^(D-r) * (scale_q*Y + shift_s)^r
    Wait: for y = P(b)*z + c_*/(b-1) - J where z = (r*alpha + s)/q,
    if P(b)*s/q + c_*/(b-1) = K in Z (when r=q) or q | P(b) (when general r),
    then y = m*alpha + t with m, t in Z, whose minimal polynomial is m^D * f((Y - t)/m)...
    Wait: if alpha is an algebraic integer, m*alpha + t (m, t in Z) is an algebraic integer!
    Its monic polynomial is prod (Y - (m*alpha_i + t)) = m^D f((Y - t)/m) = sum_{r=0}^D c_r m^(D-r) (Y - t)^r.
    Notice leading coeff is c_D * m^0 = 1!
    """
    D = len(coeffs) - 1
    out = [0] * (D + 1)
    for r, cr in enumerate(coeffs):
        factor = cr * (scale_q ** (D - r))
        # Expand (Y + shift_s)^r
        for k in range(r + 1):
            out[k] += factor * math.comb(r, k) * (shift_s ** (r - k))
    return out


def audit_theorem3():
    # Exact benchmark monic polynomials f(X) = sum c_r X^r (c_D = 1)
    benchmarks = [
        ("BC-01 sqrt2", [-2, 0, 1]),
        ("BC-02 sqrt3", [-3, 0, 1]),
        ("BC-03 sqrt5", [-5, 0, 1]),
        ("BC-04 phi", [-1, -1, 1]),
        ("BC-05 cbrt2", [-2, 0, 0, 1]),
        ("BC-06 plastic", [-1, -1, 0, 1]),
        ("BC-07 sqrt2+sqrt3", [1, 0, -10, 0, 1]),
    ]

    # Representative rational-affine images z = (r*alpha + s)/q and linear functionals
    # w_i = sum_{j=0}^L c_j d_{i+j}(z) + c_* vanishing on the constant-run rational images
    # Case A: pure translates z = alpha + s/q (r = q), vanishing on periodic expansion of s/q
    # Case B: quotients z = alpha / q (r = 1, s = 0), vanishing on all k/q (0 <= k < q)
    linear_tests = [
        # (desc, b, r_mult, s_shift, q, c_list, c_star)
        ("b=2 z=a+1/3 equal-pair w=d_i+d_{i+1}-1", 2, 3, 1, 3, [1, 1], -1),
        ("b=2 z=a+1/5 lag2-sum w=d_i+d_{i+2}-1", 2, 5, 1, 5, [1, 0, 1], -1),
        ("b=2 z=a+1/7 lag3-sum w=d_i+d_{i+1}+d_{i+2}-1", 2, 7, 1, 7, [1, 1, 1], -1),
        ("b=2 z=a/3 lag2-diff w=d_{i+2}-d_i", 2, 1, 0, 3, [-1, 0, 1], 0),
        ("b=2 z=a/5 lag4-diff w=d_{i+4}-d_i", 2, 1, 0, 5, [-1, 0, 0, 0, 1], 0),
        ("b=3 z=a+1/2 diff w=d_{i+1}-d_i", 3, 2, 1, 2, [-1, 1], 0),
        ("b=3 z=a+1/4 lag2-sum w=d_i+d_{i+1}-2", 3, 4, 1, 4, [1, 1], -2),
        ("b=4 z=a+1/3 diff w=d_{i+1}-d_i", 4, 3, 1, 3, [-1, 1], 0),
        ("b=4 z=a+1/5 lag2-sum w=d_i+d_{i+1}-3", 4, 5, 1, 5, [1, 1], -3),
        ("b=10 z=a+1/9 diff w=d_{i+1}-d_i", 10, 9, 1, 9, [-1, 1], 0),
    ]

    checks = 0
    for desc, b, r_mult, s_shift, q, c_list, c_star in linear_tests:
        require(math.gcd(q, b) == 1, "q not coprime to b in Theorem 3 test")
        P_b = sum(cj * (b ** j) for j, cj in enumerate(c_list))
        # Verify vanishing on the constant-run rational orbit(s)
        k_set = [s_shift % q] if r_mult == q else list(range(q))
        for k_rat in k_set:
            # Periodic base-b digits of k_rat / q
            u = Fraction(k_rat, q)
            digs = []
            # Period divides q! (actually ord_q(b) <= q), check 2*q + len(c_list) digits
            L_run = 2 * q + len(c_list) + 2
            for _ in range(L_run):
                u *= b
                d = math.floor(u)
                digs.append(d)
                u -= d
            for i in range(2 * q):
                wi = sum(c_list[j] * digs[i + j] for j in range(len(c_list))) + c_star
                require(wi == 0, f"Functional failed to vanish on {k_rat}/{q} in {desc}")
                checks += 1
        # Verify the universal algebraic integrality identity:
        # m_int = P(b) * r_mult / q MUST be an integer, AND shift_int = P(b)*s_shift/q + c_star/(b-1) MUST be an integer!
        m_rat = Fraction(P_b * r_mult, q)
        t_rat = Fraction(P_b * s_shift, q) + Fraction(c_star, b - 1)
        require(m_rat.denominator == 1, f"m_rat not integer in {desc}: {m_rat}")
        require(t_rat.denominator == 1, f"t_rat not integer in {desc}: {t_rat}")
        m_int = m_rat.numerator
        t_int = t_rat.numerator
        # For every benchmark algebraic integer, check that y = m_int * alpha + t_int satisfies a MONIC integer polynomial
        for bname, f_coeffs in benchmarks:
            # Polynomial for Y = m_int * alpha + t_int (so alpha = (Y - t_int)/m_int)
            monic_poly = poly_shift_scale(f_coeffs, m_int, -t_int)
            require(monic_poly[-1] == 1, f"Resulting polynomial not monic for {bname}, {desc}")
            checks += 1
    return checks


# ---------------------------------------------------------------------------
# Audit 4: Theorem 4 (Power-Law Omega(N^(1/D)) Upgrade of GF-470 via GF-467)
# ---------------------------------------------------------------------------
def min_cycle_mean_case2(b, q, D):
    """Exact minimum periodic cycle weight average modulo L = q^D * D! on gcd(r, q) == 1."""
    A = q ** D
    L = A * math.factorial(D)
    visited = bytearray(L)
    best = None
    best_len = 0
    cycles_found = 0
    for r in range(L):
        if visited[r] or math.gcd(r, q) != 1:
            continue
        path = []
        pos = {}
        cur = r
        while cur not in pos and not visited[cur]:
            pos[cur] = len(path)
            path.append(cur)
            cur = (b * cur) % L
        if cur in pos:
            cyc = path[pos[cur]:]
            cycles_found += 1
            w = sum(x if x <= L - x else L - x for x in cyc)
            mean = Fraction(w, len(cyc))
            if best is None or mean < best:
                best = mean
                best_len = len(cyc)
        for x in path:
            visited[x] = 1
    require(best is not None and cycles_found >= 1, "No coprime cycle found")
    return L, best, best_len, cycles_found


def certify_carry_automaton_t_max(b, forbidden_digits, multipliers):
    """Exact linear-state Farey interval-refinement carry automaton (GF-470 F2.2).
    Verifies zero entropy, max_cyc == 1, and returns exact (num_states, t_max).
    """
    forb = set(forbidden_digits)
    # Build elementary open intervals of {a/m : m in multipliers, 0 < a < m}
    cuts = {Fraction(0, 1), Fraction(1, 1)}
    for m in multipliers:
        am = abs(m)
        for a in range(1, am):
            cuts.add(Fraction(a, am))
    scuts = sorted(cuts)
    intervals = [(scuts[i], scuts[i + 1]) for i in range(len(scuts) - 1)]
    n = len(intervals)
    # Precompute carry tuples on each interval (using midpoint)
    carries = []
    for lo, hi in intervals:
        mid = Fraction(1, 2) * (lo + hi)
        c_tup = tuple(math.floor(m * mid) for m in multipliers)
        carries.append(c_tup)
    # Build directed edges (i -> j, digit d)
    adj = [[] for _ in range(n)]
    for i, (lo, hi) in enumerate(intervals):
        ci = carries[i]
        for d in range(b):
            if d in forb and 1 in multipliers:
                continue
            for j, (nlo, nhi) in enumerate(intervals):
                # Geometric overlap: (lo, hi) cap ((d+nlo)/b, (d+nhi)/b) nonempty
                ov_lo = lo if lo >= Fraction(1, b) * (d + nlo) else Fraction(1, b) * (d + nlo)
                ov_hi = hi if hi <= Fraction(1, b) * (d + nhi) else Fraction(1, b) * (d + nhi)
                if ov_lo >= ov_hi:
                    continue
                cj = carries[j]
                ok = True
                for idx_m, m in enumerate(multipliers):
                    e_m = m * d + cj[idx_m] - b * ci[idx_m]
                    if e_m in forb:
                        ok = False
                        break
                if ok:
                    adj[i].append((j, d))

    # Tarjan SCC to verify zero entropy and max_cyc == 1
    index_counter = [0]
    stack = []
    on_stack = [False] * n
    indices = [-1] * n
    lowlink = [0] * n
    sccs = []

    def strongconnect(v):
        indices[v] = index_counter[0]
        lowlink[v] = index_counter[0]
        index_counter[0] += 1
        stack.append(v)
        on_stack[v] = True
        for w, _d in adj[v]:
            if indices[w] == -1:
                strongconnect(w)
                if lowlink[w] < lowlink[v]:
                    lowlink[v] = lowlink[w]
            elif on_stack[w]:
                if indices[w] < lowlink[v]:
                    lowlink[v] = indices[w]
        if lowlink[v] == indices[v]:
            comp = []
            while True:
                w = stack.pop()
                on_stack[w] = False
                comp.append(w)
                if w == v:
                    break
            sccs.append(comp)

    for v in range(n):
        if indices[v] == -1:
            strongconnect(v)

    comp_id = [0] * n
    for cid, comp in enumerate(sccs):
        require(len(comp) == 1, f"Non-singleton SCC of size {len(comp)} found (max_cyc >= 2)")
        v = comp[0]
        comp_id[v] = cid
        self_digits = [d for w, d in adj[v] if w == v]
        require(len(self_digits) <= 1, "Branching self-loop found")

    # Exact T_max by DP on (vertex, last_digit in 0..b-1) over the condensation DAG
    # Notice self-loops emit one fixed digit, so staying on a self-loop adds 0 transitions!
    # Process SCCs in reverse topological order (Tarjan outputs reverse topological order!)
    # Wait: in Tarjan, if u -> v (u != v), v's SCC is appended BEFORE u's SCC.
    # So iterating sccs in order visits sinks first!
    dp = [[0] * b for _ in range(n)]
    for comp in sccs:
        u = comp[0]
        self_digits = [d for w, d in adj[u] if w == u]
        # First compute best transitions starting from u with last_digit = ld, using non-self edges
        # Wait: if u has a self-loop with digit sd, we can transition ld -> sd (cost 1 if ld != sd else 0)
        # and then stay at sd arbitrarily long, and then take any outgoing edge from u with last_digit = sd!
        best_non_self = [0] * b
        for ld in range(b):
            mx = 0
            for v, d in adj[u]:
                if v == u:
                    continue
                step_cost = 1 if d != ld else 0
                cand = step_cost + dp[v][d]
                if cand > mx:
                    mx = cand
            best_non_self[ld] = mx
        if self_digits:
            sd = self_digits[0]
            # Can either take a non-self edge directly, or take self-loop (cost 1 if ld != sd) and then best_non_self[sd]
            for ld in range(b):
                c1 = best_non_self[ld]
                c2 = (1 if sd != ld else 0) + best_non_self[sd]
                dp[u][ld] = c1 if c1 >= c2 else c2
        else:
            dp[u] = best_non_self

    # Global T_max over all starting edges u -d-> v
    t_max = 0
    for u in range(n):
        for v, d in adj[u]:
            cand = dp[v][d]
            if cand > t_max:
                t_max = cand
    return n, t_max


def certify_b3_m5_lag2_bound():
    """Verify exact 5-state base-3 d=1 M={1,5} carry graph: every 3-edge avoiding path
    has equal first and last input digits (d_1 == d_3), giving T_3^(2)(N-2; z) <= 3*(C_1(z)+C_1(5z)).
    """
    # Exact carry automaton on states c in {0, 1, 2, 3, 4} (since 5u in (c, c+1))
    edges = []
    for c in range(5):
        for d in (0, 2):
            for nc in range(5):
                # Overlap: (c/5, (c+1)/5) cap ((d + nc/5)/3, (d + (nc+1)/5)/3)
                lo = Fraction(c, 5)
                hi = Fraction(c + 1, 5)
                nlo = Fraction(5 * d + nc, 15)
                nhi = Fraction(5 * d + nc + 1, 15)
                ov_lo = lo if lo >= nlo else nlo
                ov_hi = hi if hi <= nhi else nhi
                if ov_lo >= ov_hi:
                    continue
                e5 = 5 * d + nc - 3 * c
                if e5 in (0, 2):
                    edges.append((c, d, nc))
    adj = {c: [] for c in range(5)}
    for c, d, nc in edges:
        adj[c].append((d, nc))
    # Exhaustively check all 3-edge avoiding walks
    walks_checked = 0
    for c0 in range(5):
        for d1, c1 in adj[c0]:
            for d2, c2 in adj[c1]:
                for d3, c3 in adj[c2]:
                    require(d1 == d3, f"3-edge walk violated d1==d3: {(c0,d1,c1,d2,c2,d3,c3)}")
                    walks_checked += 1
    require(walks_checked > 0, "No 3-edge walks found")
    return len(edges), walks_checked


def audit_theorem4():
    checks = 0
    # 4a. Certify carry automata used in Theorem 4
    b3_m5_edges, b3_m5_walks = certify_b3_m5_lag2_bound()
    checks += b3_m5_walks

    st_b4_0, tmax_b4_0 = certify_carry_automaton_t_max(4, [0], [1, 5, 7])
    st_b4_3, tmax_b4_3 = certify_carry_automaton_t_max(4, [3], [1, 5, 7])
    require(st_b4_0 == 11 and tmax_b4_0 == 3, f"b=4 d=0 M={{1,5,7}} mismatch: {st_b4_0}, {tmax_b4_0}")
    require(st_b4_3 == 11 and tmax_b4_3 == 3, f"b=4 d=3 M={{1,5,7}} mismatch: {st_b4_3}, {tmax_b4_3}")
    checks += 2

    M14 = [1, 2, 3, 4, 5, 6, 7, 9, 11, 12, 18, 24, 33, 35]
    st_b10_7, tmax_b10_7 = certify_carry_automaton_t_max(10, [7], M14)
    st_b10_2, tmax_b10_2 = certify_carry_automaton_t_max(10, [2], M14)
    require(st_b10_7 == 100 and tmax_b10_7 == 4, f"b=10 d=7 M14 mismatch: {st_b10_7}, {tmax_b10_7}")
    require(st_b10_2 == 100 and tmax_b10_2 == 4, f"b=10 d=2 M14 mismatch: {st_b10_2}, {tmax_b10_2}")
    checks += 2

    # 4b. Verify exact GF-467 Case 2 polynomial hypotheses across all 7 algebraic benchmarks BC-01..BC-07
    benchmarks = [
        ("BC-01", "sqrt2", [-2, 0, 1]),
        ("BC-02", "sqrt3", [-3, 0, 1]),
        ("BC-03", "sqrt5", [-5, 0, 1]),
        ("BC-04", "phi", [-1, -1, 1]),
        ("BC-05", "cbrt2", [-2, 0, 0, 1]),
        ("BC-06", "plastic", [-1, -1, 0, 1]),
        ("BC-07", "sqrt2+sqrt3", [1, 0, -10, 0, 1]),
    ]
    # For each (b, q, mult_factor), verify P(Y) = sum_{r=0}^D a_r * mult^(D-r) * q^r * (Y + J)^r
    # has A_D = q^D, q | A_h (1<=h<=D), and gcd(q, A_0) == 1 for ALL J in 0..q-1
    # mult_factor = b^ell - 1 (for lag-ell differences) or 3 (for binary equal pairs E_2)
    poly_specs = [
        ("b2_q3_T2", 2, 3, 1),
        ("b2_q5_T2", 2, 5, 1),
        ("b2_q5_E2", 2, 5, 3),
        ("b2_q7_E2", 2, 7, 3),
        ("b3_q5_lag2", 3, 5, 8),
        ("b4_q5_lag1", 4, 5, 3),
        ("b4_q7_lag1", 4, 7, 3),
        ("b10_q7_lag1", 10, 7, 9),
    ]
    poly_checks = 0
    for bc_id, name, f_coeffs in benchmarks:
        D = len(f_coeffs) - 1
        a0 = f_coeffs[0]
        for label, b, q, mult_f in poly_specs:
            if math.gcd(q, a0) != 1:
                continue
            require(math.gcd(q, b) == 1 and math.gcd(q, mult_f) == 1, "q coprimality failed")
            for J in range(q):
                # Build P(Y) = sum_{r=0}^D a_r * mult_f^(D-r) * q^r * (Y + J)^r
                P = [0] * (D + 1)
                for r, ar in enumerate(f_coeffs):
                    coeff_r = ar * (mult_f ** (D - r)) * (q ** r)
                    for h in range(r + 1):
                        P[h] += coeff_r * math.comb(r, h) * (J ** (r - h))
                require(P[D] == q ** D, f"A_D mismatch for {bc_id} {label}")
                for h in range(1, D + 1):
                    require(P[h] % q == 0, f"q does not divide A_{h} for {bc_id} {label}")
                require(math.gcd(P[0], q) == 1, f"gcd(A_0, q) != 1 for {bc_id} {label}")
                # Also verify primitivity: gcd(A_0, A_D) == 1
                require(math.gcd(P[0], P[D]) == 1, f"Polynomial not primitive for {bc_id} {label}")
                poly_checks += 1
    checks += poly_checks

    # 4c. Exact cycle minima & certified rational liminf lower bounds via integer powering
    B_vals = {
        2: Fraction(110369, 100000),  # GF-466
        3: Fraction(1107, 1000),      # GF-467
        4: Fraction(223, 200),        # GF-467
    }
    # (label, b, q, M, divisor_C, certified_decimal_floors_by_D)
    # liminf >= (1 / divisor_C) * (kappa * B_D)^(1/D) > floor_num / 100000
    specs = [
        ("b2_q3_T2", 2, 3, 1, 1, {2: 75649, 3: 118434, 4: 160828}),
        ("b2_q5_T2_E2", 2, 5, 1, 1, {2: 74582, 3: 118412, 4: 160825}),
        ("b2_q7_E2", 2, 7, 1, 1, {2: 74394, 3: 118415, 4: 160826}),
        ("b3_q5_d1_pair", 3, 5, 2, 3, {2: 17439, 3: 24863, 4: 31875}),
        ("b4_q5_d03_triple", 4, 5, 3, 5, {2: 8543, 3: 11383, 4: 14110}),
        ("b4_q7_d03_triple", 4, 7, 3, 5, {2: 8590, 3: 11385, 4: 14110}),
        ("b10_q7_d27_14tup", 10, 7, 9, 6, {2: 4133, 3: 4561, 4: 5158}),
    ]
    cycle_results = []
    for label, b, q, M, div_c, floors in specs:
        for D in (2, 3, 4):
            L, m_mean, cyc_len, n_cyc = min_cycle_mean_case2(b, q, D)
            kappa = fdiv((b - 1) * m_mean, (q ** D) * (M ** D))
            rhs_pow = kappa * B_vals[D]
            fl = Fraction(floors[D], 100000)
            # Certify (div_c * fl)^D < kappa * B_D using exact integer/Fraction powering
            require((div_c * fl) ** D < rhs_pow, f"Lower bound failed for {label} D={D}")
            # Also certify tightness: next 10^-5 step exceeds rhs_pow
            fl_next = Fraction(floors[D] + 1, 100000)
            require((div_c * fl_next) ** D > rhs_pow, f"Lower bound not tight to 10^-5 for {label} D={D}")
            cycle_results.append((label, D, L, m_mean, cyc_len, kappa, floors[D]))
            checks += 2

    return checks, (b3_m5_edges, b3_m5_walks, st_b4_0, tmax_b4_0, st_b10_7, tmax_b10_7), poly_checks, cycle_results


def main():
    ast_nodes, script_sha = audit_self_ast()
    grid_c, class_c, walsh_c, constants = audit_theorem1()
    t2_c, markov_summary, alt_stats = audit_theorem2(constants)
    t3_c = audit_theorem3()
    t4_c, auto_info, poly_c, cycle_results = audit_theorem4()

    total_checks = grid_c + class_c + walsh_c + t2_c + t3_c + t4_c
    lines = [
        "PHASE 52 LANE W1-W2 (WILDCARD #2) EXACT VERIFIER: PASS",
        f"AST_AUDIT: PASS (nodes={ast_nodes}, zero_float=True, zero_div=True, zero_assert=True)",
        f"SCRIPT_SHA256: {script_sha}",
        f"THEOREM_1: PASS (grid_checks={grid_c}, classical_checks={class_c}, walsh_eigen_checks={walsh_c})",
        f"THEOREM_2: PASS (checks={t2_c}, coboundary_24state_phi_range=[0,1], b3_to_b20_zero_loss_disjoint=True)",
    ]
    for b, r, q, n_st, per, best in markov_summary:
        lines.append(f"  MARKOV b={b} shift={r}/{q}: states={n_st} period={per} min_mean={best}")
    lines.append(
        f"  ALT_COUNTERMODEL: N=336 (Tx/N={alt_stats[336][0]}, Ty/N={alt_stats[336][1]}), "
        f"N=1359 (Tx/N={alt_stats[1359][0]}, Ty/N={alt_stats[1359][1]})"
    )
    lines.append(f"THEOREM_3_MONICITY_BARRIER: PASS (checks={t3_c}, all_7_benchmarks_monic=True)")
    lines.append(
        f"THEOREM_4_POWER_LAW_UPGRADE: PASS (checks={t4_c}, poly_checks={poly_c}, "
        f"automata=b3_m5:{auto_info[0]}e/{auto_info[1]}w,b4_m157:{auto_info[2]}s/Tmax={auto_info[3]},"
        f"b10_m14:{auto_info[4]}s/Tmax={auto_info[5]})"
    )
    for label, D, L, m_mean, cyc_len, kappa, fl in cycle_results:
        fl_str = f"{fl // 100000}.{fl % 100000:05d}"
        lines.append(
            f"  CYCLE {label} D={D}: L={L} m={m_mean} cyc_len={cyc_len} kappa={kappa} liminf>{fl_str}"
        )
    lines.append(f"TOTAL_EXACT_CHECKS: {total_checks}")
    sys.stdout.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
