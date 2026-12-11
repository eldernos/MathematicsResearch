"""Phase 60 Wave I — Lane W1-W (Protected Independent Wildcard · Neon) Zero-Float Verifier.

Pure stdlib {ast, fractions, math, pathlib, sys}; exact int/Fraction arithmetic only.
Zero float, zero complex, zero float/complex literals, zero ast.Div, zero ast.Pow,
zero built-in pow, zero assert.
"""

import ast
from fractions import Fraction
import math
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


def mod_ipow(base, exp, mod):
    check(isinstance(exp, int) and exp >= 0 and mod > 0, "mod_ipow domain")
    res = 1 % mod
    b = base % mod
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = (res * b) % mod
        b = (b * b) % mod
        e >>= 1
    return res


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


def ceil_log_int(b, num, den):
    """Smallest integer k >= 0 such that b^k >= num / den (for num > 0, den > 0, b >= 2)."""
    k = 0
    pk = 1
    while pk * den < num:
        k += 1
        pk = pk * b
    return k


# ---------------------------------------------------------------------------
# Audit 0: Embedded Zero-Float / Pure-Exact AST Audit
# ---------------------------------------------------------------------------

ALLOWED_IMPORTS = frozenset({"ast", "fractions", "math", "pathlib", "sys"})
FORBIDDEN_NAMES = frozenset({"float", "complex", "pow", "eval", "exec", "compile"})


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
        "x = 2 ** 3",
        "assert True",
        "x = float(1)",
        "x = complex(1, 2)",
        "x = pow(2, 3)",
        "import decimal",
        "from random import random",
    ]
    rejected = 0
    for snippet in negatives:
        _, v = scan_ast_source(snippet)
        check(len(v) > 0, "Negative control failed to reject: " + snippet)
        rejected += 1
    check(rejected == 10, "Expected 10 negative controls rejected")
    return nodes, rejected, len(violations)


# ---------------------------------------------------------------------------
# Audit 1: Theorem 1 — Multiplier Contraction, Sharp 1/(b+1) Phase Transition,
#          K_b-Equivalence Dichotomy, Fixed-Point Separation Floor, &
#          Shifted-Decomposition Match-Density Transfers (2*b^-L vs b^-L)
# ---------------------------------------------------------------------------

def exact_discrepancy(pts):
    """Exact circle/interval discrepancy D(mu) for uniform atomic measure on pts in [0, 1)."""
    s = sorted(pts)
    n = len(s)
    check(n > 0, "empty point set")
    mx = Fraction(1, n) - s[0]
    mn = Fraction(0, 1) - s[0]
    for i, x in enumerate(s):
        v1 = Fraction(i + 1, n) - x
        v2 = Fraction(i, n) - x
        if v1 > mx:
            mx = v1
        if v2 < mn:
            mn = v2
    return mx - mn


def exact_discrepancy_weighted(atoms):
    """Exact discrepancy D(mu) for discrete probability measure [(pos, weight), ...]."""
    merged = {}
    for pos, w in atoms:
        p = f_fract(pos)
        merged[p] = merged.get(p, Fraction(0, 1)) + w
    pts = sorted(merged.keys())
    tot = Fraction(0, 1)
    for p in pts:
        tot += merged[p]
    check(tot == Fraction(1, 1), "weights must sum to 1")
    mx = None
    mn = None
    cum = Fraction(0, 1)
    for p in pts:
        w = merged[p]
        v_low = cum - p
        cum += w
        v_high = cum - p
        if mx is None or v_high > mx:
            mx = v_high
        if mn is None or v_low < mn:
            mn = v_low
    return mx - mn


def lambda_b(b, m):
    """Exact logarithmic contraction factor Lambda_b(m_0) = min_{k>=0} max(m_0/b^k, k+1)."""
    m0 = m
    while m0 % b == 0:
        m0 //= b
    best = Fraction(m0, 1)
    k = 0
    pk = 1
    while k + 1 < best:
        val = Fraction(m0, pk)
        cand = val if val > Fraction(k + 1, 1) else Fraction(k + 1, 1)
        if cand < best:
            best = cand
        k += 1
        pk = pk * b
    return best, m0


def circle_dist(x, y):
    d = f_abs(f_fract(x) - f_fract(y))
    return d if d <= Fraction(1, 2) else Fraction(1, 1) - d


def build_eulerian_lnormal_cycle(b, L):
    """Construct exact cyclic word U of length b^L with count(0^L)=2, count((b-1)^L)=0,
    and count(w)=1 for all other w in {0..b-1}^L (using Hierholzer on de Bruijn graph G(b, L-1))."""
    if L == 1:
        return [0, 0] + list(range(1, b - 1))
    num_v = ipow(b, L - 1)
    # Build adjacency list of directed edges u -> (u*b + d) % num_v with label d
    adj = [[] for _ in range(num_v)]
    zero_v = 0
    max_v = num_v - 1
    for u in range(num_v):
        for d in range(b):
            if u == max_v and d == b - 1:
                # delete self-loop (b-1)^L
                continue
            nxt = (u * b + d) % num_v
            adj[u].append((nxt, d))
    # add one extra self-loop 0^L at vertex 0
    adj[zero_v].append((zero_v, 0))
    # Verify balanced degrees at every vertex
    indeg = [0] * num_v
    for u in range(num_v):
        for nxt, _ in adj[u]:
            indeg[nxt] += 1
    for u in range(num_v):
        check(len(adj[u]) == indeg[u], "unbalanced Eulerian graph")
    # Hierholzer's algorithm starting from vertex 0
    stack_v = [0]
    stack_d = [-1]
    circuit_digits = []
    while stack_v:
        v = stack_v[-1]
        if adj[v]:
            nxt, d = adj[v].pop()
            stack_v.append(nxt)
            stack_d.append(d)
        else:
            stack_v.pop()
            d_in = stack_d.pop()
            if d_in != -1:
                circuit_digits.append(d_in)
    circuit_digits.reverse()
    check(len(circuit_digits) == ipow(b, L), "Eulerian cycle wrong length")
    return circuit_digits


def run_audit_1():
    # 1A. Exact equality at the sharp 1/(b+1) threshold on universal minimum-span period-2 orbit
    # {1/(b^2-1), b/(b^2-1)} across bases b in {2,3,4,5,6,8,10,12} and all 1 <= m <= (b+1)//2.
    phase_eq_count = 0
    for b in (2, 3, 4, 5, 6, 8, 10, 12):
        q = b * b - 1
        orb = [Fraction(1, q), Fraction(b, q)]
        gap1 = Fraction(1, 1) - exact_discrepancy(orb)
        check(gap1 == Fraction(1, b + 1), "period-2 orbit gap must equal 1/(b+1)")
        for m in range(1, (b + 1) // 2 + 1):
            morb = [f_fract(m * y) for y in orb]
            gapm = Fraction(1, 1) - exact_discrepancy(morb)
            check(gapm == Fraction(m, b + 1), "exact linear equality at 1/(b+1)")
            phase_eq_count += 1
        # Two-fixed-point measure 1/2 delta_0 + 1/2 delta_{1/(b-1)} (b >= 3):
        # exact equality for m <= (b-1)//2 and K_b collapse at m = b - 1!
        if b >= 3:
            mu = [(Fraction(0, 1), Fraction(1, 2)), (Fraction(1, b - 1), Fraction(1, 2))]
            g_mu = Fraction(1, 1) - exact_discrepancy_weighted(mu)
            check(g_mu == Fraction(1, b - 1), "two-fixed-point gap must equal 1/(b-1)")
            for m in range(1, (b - 1) // 2 + 1):
                mmu = [(f_fract(m * p), w) for p, w in mu]
                check(Fraction(1, 1) - exact_discrepancy_weighted(mmu) == Fraction(m, b - 1),
                      "two-fixed-point exact equality")
            # Collapse at m = b - 1: D(m_* mu) = 1 while D(mu) < 1
            mmu_col = [(f_fract((b - 1) * p), w) for p, w in mu]
            check(exact_discrepancy_weighted(mmu_col) == Fraction(1, 1), "collapse to K_b at m=b-1")

    # 1B. Exact Lambda_b(m_0) values and verification below 1/(b+1) across periodic orbits
    expected_lambdas = [
        (2, 3, Fraction(2, 1)),
        (2, 5, Fraction(5, 2)),
        (2, 31, Fraction(4, 1)),
        (3, 8, Fraction(8, 3)),
        (3, 16, Fraction(3, 1)),
        (4, 5, Fraction(2, 1)),
        (4, 9, Fraction(9, 4)),
        (10, 7, Fraction(2, 1)),
        (10, 11, Fraction(2, 1)),
        (10, 27, Fraction(27, 10)),
    ]
    for b, m, exp_lam in expected_lambdas:
        lam, _ = lambda_b(b, m)
        check(lam == exp_lam, "Lambda_b(m) mismatch for b=" + str(b) + " m=" + str(m))

    below_comparisons = 0
    best_b4_m9_ratio = Fraction(0, 1)
    for b, ms, k_max in [
        (2, (3, 5, 7, 9, 15, 31), 12),
        (3, (2, 4, 5, 7, 8, 16), 9),
        (4, (3, 5, 7, 9), 9),
        (5, (2, 3, 4, 6, 7), 6),
        (10, (3, 7, 9, 11, 13), 5),
    ]:
        thresh = Fraction(1, b + 1)
        for K in range(2, k_max + 1):
            q = ipow(b, K) - 1
            max_a = 15 if q > 15 else q - 1
            for a in range(1, max_a + 1):
                if a % b == 0:
                    continue
                orb = []
                x = a
                seen = set()
                while x not in seen:
                    seen.add(x)
                    orb.append(Fraction(x, q))
                    x = (x * b) % q
                g1 = Fraction(1, 1) - exact_discrepancy(orb)
                for m in ms:
                    morb = [Fraction((y.numerator * m) % y.denominator, y.denominator) for y in orb]
                    gm = Fraction(1, 1) - exact_discrepancy(morb)
                    # Global bound always holds
                    check(gm <= m * g1, "global multiplier bound failed")
                    if g1 < thresh:
                        lam, _ = lambda_b(b, m)
                        check(gm <= lam * g1, "logarithmic contraction bound failed")
                        below_comparisons += 1
                        if b == 4 and m == 9 and g1 > 0:
                            # Self-applied k=1 tightening: gm <= (15/7)*g1 < (9/4)*g1
                            check(gm <= Fraction(15, 7) * g1, "b=4 m=9 tightened 15/7 bound failed")
                            rat = fdiv(gm, g1)
                            if rat > best_b4_m9_ratio:
                                best_b4_m9_ratio = rat
    # Directly certify the specific witness 1/(4^9-1) at b=4, m=9 (not just a running max):
    # g1 = 15170/87381 < 1/5, gm = 31552/87381, exact ratio = 15776/7585 <= 15/7 < 9/4 = Lambda_4(9)
    q_w = ipow(4, 9) - 1
    orb_w = []
    xw = 1
    seen_w = set()
    while xw not in seen_w:
        seen_w.add(xw)
        orb_w.append(Fraction(xw, q_w))
        xw = (xw * 4) % q_w
    g1_w = Fraction(1, 1) - exact_discrepancy(orb_w)
    morb_w = [Fraction((y.numerator * 9) % y.denominator, y.denominator) for y in orb_w]
    gm_w = Fraction(1, 1) - exact_discrepancy(morb_w)
    rat_w = fdiv(gm_w, g1_w)
    check(g1_w == Fraction(15170, 87381) and gm_w == Fraction(31552, 87381),
          "direct 1/(4^9-1) gaps mismatch")
    check(rat_w == Fraction(15776, 7585) and best_b4_m9_ratio == rat_w,
          "b=4 m=9 exact witness ratio mismatch")
    check(rat_w <= Fraction(15, 7) and Fraction(15, 7) < Fraction(9, 4),
          "b=4 m=9 ratio <= 15/7 < 9/4 = Lambda_4(9)")

    # Verify finite-N logarithmic contraction directly on rational depth-64 sparse truncations sum_{r=1..6} b^{-2^r}
    for b, m, N in [(2, 3, 80), (2, 7, 80), (3, 8, 80), (4, 9, 80)]:
        # Build rational depth-64 sparse truncation sum_{r=1..6} b^{-2^r}
        den_s = ipow(b, 64)
        num_s = 0
        for r in (2, 4, 8, 16, 32, 64):
            num_s += ipow(b, 64 - r)
        x_sp = Fraction(num_s, den_s)
        pts_x = []
        pts_mx = []
        yx = x_sp
        ymx = f_fract(m * x_sp)
        for _ in range(N):
            pts_x.append(yx)
            pts_mx.append(ymx)
            yx = f_fract(b * yx)
            ymx = f_fract(b * ymx)
        g1 = Fraction(1, 1) - exact_discrepancy(pts_x)
        gm = Fraction(1, 1) - exact_discrepancy(pts_mx)
        check(g1 < Fraction(1, b + 1), "sparse prefix below 1/(b+1)")
        for k in range(5):
            factor = max(Fraction(m, ipow(b, k)), Fraction(k + 1, 1))
            err_k = Fraction(k * (k + 1), 2 * N)
            check(gm <= factor * g1 + err_k, "finite-N sparse contraction failed")

    # Verify explicit growing-block alternating 0/1 prefix in base 4 (m=3 | b-1):
    # x = 0^1 1^1 0^2 1^2 ... 0^25 1^25 (N = 650): 1 - D_N(x; 4) > 33/100 while 1 - D_N(3x; 4) < 1/5
    digs_alt = []
    for L_blk in range(1, 26):
        digs_alt.extend([0] * L_blk)
        digs_alt.extend([1] * L_blk)
    N_alt = len(digs_alt)
    den_alt = ipow(4, N_alt)
    num_alt = 0
    for d in digs_alt:
        num_alt = num_alt * 4 + d
    x_alt = Fraction(num_alt, den_alt)
    pts_a = []
    pts_3a = []
    ya = x_alt
    y3a = f_fract(3 * x_alt)
    for _ in range(N_alt):
        pts_a.append(ya)
        pts_3a.append(y3a)
        ya = f_fract(4 * ya)
        y3a = f_fract(4 * y3a)
    gap_a = Fraction(1, 1) - exact_discrepancy(pts_a)
    gap_3a = Fraction(1, 1) - exact_discrepancy(pts_3a)
    check(gap_a > Fraction(33, 100) and gap_3a < Fraction(1, 5), "b=4 m=3 growing-block separation")

    # 1C. Exact K_b-equivalence dichotomy witnesses (both p | b-1 and p nmid b(b-1), plus m | b^r)
    # Example m | b^r: b=10, m=2 (5*2=10), b=10, m=5, b=4, m=2 (2*2=4)
    for b, m, c, r in [(10, 2, 5, 1), (10, 5, 2, 1), (10, 4, 25, 2), (4, 2, 2, 1), (6, 3, 2, 1)]:
        check(m * c == ipow(b, r), "b-power divisor identity")
    # Counterexample p nmid b(b-1): 1/p periodic orbit has D < 1, m*(1/p) = 0 mod 1 has D = 1
    for b, p in [(2, 3), (2, 5), (3, 5), (4, 5), (4, 7), (10, 7), (10, 11)]:
        orb = []
        x = 1
        seen = set()
        while x not in seen:
            seen.add(x)
            orb.append(Fraction(x, p))
            x = (x * b) % p
        check(exact_discrepancy(orb) < Fraction(1, 1), "1/p not in K_b")
        morb = [Fraction(0, 1) for _ in orb]
        check(exact_discrepancy(morb) == Fraction(1, 1), "p*(1/p) collapses to K_b")

    # 1D. Exact fixed-point separation distance rho_b(L) = 1/((b-1)*b^L) & finite-N floor verification
    rho_checks = 0
    for b, L in [(2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (4, 2), (4, 3), (5, 2), (10, 2)]:
        fix_pts = [Fraction(r, b - 1) for r in range(b - 1)]
        den = ipow(b, L)
        const_vals = set()
        for d in range(b):
            val = 0
            for _ in range(L):
                val = val * b + d
            const_vals.add(val)
        min_d = Fraction(1, 1)
        for c in range(den):
            if c in const_vals:
                continue
            lo = Fraction(c, den)
            hi = Fraction(c + 1, den)
            for fp in fix_pts:
                # Distance from fp to closed interval [lo, hi] on T (fp never inside [lo, hi])
                d1 = circle_dist(fp, lo)
                d2 = circle_dist(fp, hi)
                dc = d1 if d1 < d2 else d2
                if dc < min_d:
                    min_d = dc
                rho_checks += 1
        check(min_d == Fraction(1, (b - 1) * den), "rho_b(L) formula mismatch")

    # Check tightened finite-N fixed-point separation floor (error 1/N) + asymptotic sharpness witnesses
    # Branch 1 / Branch 2 tie at b=2: {1/3, 2/3} has rho = 1/3 = 1/(b+1), mu(E) = 1, 1 - D = 1/3
    orb2 = [Fraction(1, 3), Fraction(2, 3)]
    check(Fraction(1, 1) - exact_discrepancy(orb2) == Fraction(1, 3), "Branch 1/2 tie sharpness")
    # Branch 3 (mu(E)) strict sharpness for b in {2, 3, 4, 5}:
    # mu_alpha = (1 - alpha) delta_0 + (alpha/2) delta_{1/(b^2-1)} + (alpha/2) delta_{b/(b^2-1)}
    # with alpha = 1/(2*(b^2-1)) < rho = 1/(b^2-1) <= 1/(b+1) attains 1 - D = alpha = mu_alpha(S_b)
    for b_sh in (2, 3, 4, 5):
        q_sh = b_sh * b_sh - 1
        alpha_sh = Fraction(1, 2 * q_sh)
        mu_sh = [
            (Fraction(0, 1), Fraction(1, 1) - alpha_sh),
            (Fraction(1, q_sh), alpha_sh * Fraction(1, 2)),
            (Fraction(b_sh, q_sh), alpha_sh * Fraction(1, 2)),
        ]
        check(Fraction(1, 1) - exact_discrepancy_weighted(mu_sh) == alpha_sh,
              "Branch 3 strict sharpness failed for b=" + str(b_sh))
    # Finite-N inequality check with tightened 1/N error on periodic floor examples
    for b, x_frac, N, c_lo, c_hi in [
        (2, Fraction(1, 11), 30, Fraction(1, 4), Fraction(1, 2)),
        (3, Fraction(1, 17), 40, Fraction(1, 9), Fraction(2, 9)),
        (4, Fraction(1, 19), 36, Fraction(1, 16), Fraction(2, 16)),
    ]:
        fix_pts = [Fraction(r, b - 1) for r in range(b - 1)]
        rho = min(min(circle_dist(fp, c_lo), circle_dist(fp, c_hi)) for fp in fix_pts)
        pts = []
        y = x_frac
        hits = 0
        for _ in range(N):
            pts.append(y)
            if c_lo <= y < c_hi:
                hits += 1
            y = f_fract(b * y)
        gap = Fraction(1, 1) - exact_discrepancy(pts)
        err = Fraction(1, N)
        rhs = min(Fraction(1, b + 1), rho, Fraction(hits, N)) - err
        check(gap >= rhs, "finite-N fixed-point separation floor (1/N error) failed")

    # 1E. Shifted-Decomposition Match-Density Transfer:
    # (i) Sharp L-normal 2*b^-L Eulerian cycle construction U, V = complement(U)
    euler_cases = 0
    for b, L in [(2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (4, 2)]:
        U = build_eulerian_lnormal_cycle(b, L)
        V = [(b - 1) - d for d in U]
        M = ipow(b, L)
        cntU = {}
        cntV = {}
        for i in range(M):
            wU = tuple(U[(i + j) % M] for j in range(L))
            wV = tuple(V[(i + j) % M] for j in range(L))
            cntU[wU] = cntU.get(wU, 0) + 1
            cntV[wV] = cntV.get(wV, 0) + 1
        zero_w = tuple([0] * L)
        max_w = tuple([b - 1] * L)
        check(cntU.get(zero_w, 0) == 2 and cntU.get(max_w, 0) == 0, "U biased counts")
        check(cntV.get(max_w, 0) == 2 and cntV.get(zero_w, 0) == 0, "V biased counts")
        # Average over U and V is EXACTLY 1 copy of every length-L word (exact L-normality!)
        check(len(cntU) == M - 1 and len(cntV) == M - 1, "support size M-1")
        for idx in range(M):
            w = []
            tmp = idx
            for _ in range(L):
                w.append(tmp % b)
                tmp //= b
            wt = tuple(reversed(w))
            check(cntU.get(wt, 0) + cntV.get(wt, 0) == 2, "exact L-normality average=1")
        # Exact match density against x (all 0 on U, all b-1 on V) is (2 + 2)/(2M) = 2/b^L!
        match_density = Fraction(cntU[zero_w] + cntV[max_w], 2 * M)
        check(match_density == Fraction(2, M), "exact 2*b^-L match density")
        euler_cases += 1

    # (ii) Exact finite-M variance & expectation check for Full-Normality Halving (2*b^-L -> b^-L)
    var_cases = 0
    for b, L, M in [(2, 2, 8), (2, 2, 10), (2, 3, 8), (3, 2, 6)]:
        tot_words = ipow(b, M)
        sum_c0 = 0
        sum_c0_sq = 0
        sum_max = 0
        for code in range(tot_words):
            digs = []
            tmp = code
            for _ in range(M):
                digs.append(tmp % b)
                tmp //= b
            counts = [0] * b
            for j in range(M - L + 1):
                d0 = digs[j]
                same = True
                for t in range(1, L):
                    if digs[j + t] != d0:
                        same = False
                        break
                if same:
                    counts[d0] += 1
            sum_c0 += counts[0]
            sum_c0_sq += counts[0] * counts[0]
            sum_max += max(counts)
        mean_c0 = Fraction(sum_c0, tot_words)
        exp_mean = Fraction(M - L + 1, ipow(b, L))
        check(mean_c0 == exp_mean, "exact mean of c_{0^L}")
        var_c0 = Fraction(sum_c0_sq, tot_words) - mean_c0 * mean_c0
        var_bound = Fraction((2 * L - 1) * (M - L + 1), ipow(b, L))
        check(var_c0 <= var_bound, "exact Chebyshev variance bound failed")
        # Check exact E[max_d c_{d^L}] / M <= b^-L + b * sqrt(...) -> squared form without floats:
        excess = Fraction(sum_max, tot_words) - exp_mean
        check(excess >= 0, "excess non-negative")
        check(excess * excess <= b * b * var_bound, "exact Cauchy-Schwarz expectation bound")
        var_cases += 1

    # (iii) Explicit finite-N unrestricted shifted-decomposition transfer check (c=2 and one-sided c=1)
    # Test on explicit rational shifted decompositions S_j = S + j/m, x = S_j + R_j
    transfer_checks = 0
    for b, N, S, j_shift, m, R_delta, L in [
        (4, 24, Fraction(1, 17), 2, 9, Fraction(1, 10000), 2),
        (3, 24, Fraction(1, 19), 3, 5, Fraction(1, 10000), 2),
        (2, 28, Fraction(1, 29), 1, 3, Fraction(1, 10000), 3),
    ]:
        S_j = f_fract(S + Fraction(j_shift, m))
        x = f_fract(S_j + R_delta)
        eps = Fraction(1, ipow(b, L))
        pts_x = []
        pts_S = []
        yx = x
        yS = S_j
        e_two = 0
        e_one = 0
        for _ in range(N):
            pts_x.append(yx)
            pts_S.append(yS)
            if circle_dist(yx, yS) <= eps:
                e_two += 1
            diff = yx - yS
            if Fraction(0, 1) <= diff <= eps:
                e_one += 1
            yx = f_fract(b * yx)
            yS = f_fract(b * yS)
        Dx = exact_discrepancy(pts_x)
        DS = exact_discrepancy(pts_S)
        check(Fraction(1, 1) - Dx >= Fraction(e_two, N) - DS - 2 * eps, "two-sided shifted transfer")
        check(Fraction(1, 1) - Dx >= Fraction(e_one, N) - DS - eps, "one-sided shifted transfer")
        transfer_checks += 1

    return phase_eq_count, below_comparisons, euler_cases, var_cases, transfer_checks


# ---------------------------------------------------------------------------
# Audit 2: Theorem 2 — Complete Universal All-Prime All-Base Cyclotomic
#          Carry-Proof Law (Arbitrary Order q, Wieferich e>=2, Sub-Base p<b, p=2)
# ---------------------------------------------------------------------------

def ord_mod(b, m):
    check(math.gcd(b, m) == 1, "gcd(b, m) must be 1")
    x = b % m
    k = 1
    while x != 1:
        x = (x * b) % m
        k += 1
    return k


def v_p(n, p):
    e = 0
    while n % p == 0:
        e += 1
        n //= p
    return e


def coset_gap_mod(b, pe, r):
    s = set()
    x = r % pe
    while x not in s:
        s.add(x)
        x = (x * b) % pe
    arr = sorted(s)
    gaps = [arr[i + 1] - arr[i] for i in range(len(arr) - 1)] + [pe + arr[0] - arr[-1]]
    return max(gaps), s


def digits_of_rational(num, den, b, L):
    out = []
    r = num % den
    for _ in range(L):
        r = r * b
        out.append(r // den)
        r = r % den
    return out


def certify_common_prefix_all_digits(b, m, r, pe, L, exp_H):
    """Certify that the open cylinder I_{w_L} around r/pe in base b forces all b digits
    within horizon exp_H across ALL m carries 0 <= j < m by exact common integer prefix."""
    w = digits_of_rational(r, pe, b, L)
    c = 0
    for d in w:
        c = c * b + d
    bL = ipow(b, L)
    den = m * bL
    max_h = 0
    for j in range(m):
        nL = j * bL + c
        nR = nL + 1
        seen = set()
        h_j = 0
        for t in range(1, exp_H + 1):
            nL = nL * b
            nR = nR * b
            dL = nL // den
            dR = (nR - 1) // den
            if dL == dR:
                seen.add(dL % b)
                if len(seen) == b:
                    h_j = t
                    break
            else:
                break
        check(len(seen) == b, "common prefix failed at carry j=" + str(j))
        if h_j > max_h:
            max_h = h_j
    check(max_h == exp_H, "horizon mismatch: got " + str(max_h) + " expected " + str(exp_H))
    return w


def run_audit_2():
    # 2A. Verify LTE order, exact coset equality, sufficient coset-gap bound p^{e+k} > b*Delta,
    # and aligned-bin full-alphabet coverage across 21 odd-prime towers
    towers = [
        # (b, p, r, k_min)
        (2, 3, 1, 1),
        (2, 5, 1, 1),
        (2, 7, 1, 1),
        (3, 5, 1, 1),
        (3, 7, 1, 1),
        (3, 11, 8, 1),   # Base-3 Wieferich prime e=2
        (4, 5, 1, 1),
        (4, 7, 1, 1),
        (4, 17, 2, 1),
        (5, 7, 1, 1),
        (6, 7, 1, 1),
        (8, 5, 1, 1),    # Sub-base 5 < 8
        (10, 3, 1, 3),   # Decimal Wieferich e=2, m=27
        (10, 7, 1, 1),   # Decimal minimal canonical sub-base m=7 < 10
        (10, 11, 2, 1),  # Decimal period-2 m=11
        (10, 13, 2, 1),  # Decimal period-6 m=13
        (10, 17, 1, 1),  # Decimal primitive-root m=17
        (12, 7, 1, 1),   # Duodecimal sub-base m=7 < 12
        (16, 11, 2, 1),  # Hexadecimal minimal canonical sub-base m=11 < 16
        (16, 13, 2, 1),  # Hexadecimal sub-base m=13 < 16 (coset {2,5,6}, Delta=9, 169 > 144)
        (16, 17, 4, 1),  # Hexadecimal period-2 m=17
    ]
    sub_base_count = 0
    wieferich_count = 0
    for b, p, r, k_min in towers:
        check(p % 2 == 1 and b % p != 0, "odd prime p nmid b")
        q = ord_mod(b, p)
        e = v_p(ipow(b, q) - 1, p)
        pe = ipow(p, e)
        if e >= 2:
            wieferich_count += 1
        delta, base_coset = coset_gap_mod(b, pe, r)
        check(len(base_coset) == q, "coset mod p^e has size q even for e>=2")
        if b == 16 and p == 13 and r == 2:
            check(base_coset == {2, 5, 6} and delta == 9, "hex 13x seed 2/13 coset {2,5,6} Delta=9")
        # Verify sufficient coset-gap criterion holds at k_min (and fails at k_min-1 when k_min>=2)
        check(ipow(p, e + k_min) > b * delta, "sufficient coset-gap bound holds at k_min")
        if k_min >= 2:
            check(ipow(p, e + k_min - 1) <= b * delta, "sufficient bound fails at k_min - 1")
        if ipow(p, k_min) < b:
            sub_base_count += 1
        # Verify LTE order and exact coset lift equality at k = k_min
        M = ipow(p, e + k_min)
        P = q * ipow(p, k_min)
        check(ord_mod(b, M) == P, "LTE order mismatch")
        actual_coset = set()
        x = r % M
        for _ in range(P):
            actual_coset.add(x)
            x = (x * b) % M
        check(len(actual_coset) == P, "coset size P")
        expected_coset = set(a for a in range(1, M) if (a % pe) in base_coset)
        check(actual_coset == expected_coset, "exact coset lift equality")
        # Verify exact aligned-bin condition: every (d*M/b, (d+1)*M/b) contains an element of actual_coset
        for d in range(b):
            hit = any(d * M < a * b < (d + 1) * M for a in actual_coset)
            check(hit, "digit interval missed")
        # Verify boundary cancellation formula L = P + ceil(log_b(p^e - 1))
        extra = ceil_log_int(b, pe - 1, 1)
        check(ipow(b, extra) >= pe - 1, "boundary cancellation inequality")
        if pe <= b + 1:
            check(extra == 1, "universal boundary cancellation extra=1")

    # 2A-bis. Explicit odd-prime counterexample to necessity of p^{e+k} > b*Delta:
    # b=5, p=3, q=2, e=k=1, r=1: M=9 < 10 = b*Delta (Delta=2), yet orbit 1,5,7,8,4,2 mod 9
    # yields digits 023421 hitting all 5 aligned bins, and L=7 prefix 1313131 forces all 5 digits at H=6!
    delta_5_3, cs_5_3 = coset_gap_mod(5, 3, 1)
    check(cs_5_3 == {1, 2} and delta_5_3 == 2 and 9 < 5 * delta_5_3, "b=5 p=3 fails sufficient gap bound")
    orb_5_3 = []
    x_53 = 1
    for _ in range(6):
        orb_5_3.append(x_53)
        x_53 = (x_53 * 5) % 9
    check(orb_5_3 == [1, 5, 7, 8, 4, 2], "b=5 p=3 lifted orbit mod 9")
    for d in range(5):
        check(any(d * 9 < a * 5 < (d + 1) * 9 for a in orb_5_3), "b=5 p=3 hits all 5 aligned bins")
    w_5_3 = certify_common_prefix_all_digits(5, 3, 1, 3, 7, 6)
    check(w_5_3 == [1, 3, 1, 3, 1, 3, 1], "b=5 p=3 L=7 trigger 1313131")

    # 2B. Complete p = 2 odd-base unification across b in {3, 5, 7, 9} and ALL odd seeds 1 <= r < 2^e
    p2_seed_checks = 0
    for b in (3, 5, 7, 9):
        if b % 4 == 1:
            e = v_p(b - 1, 2)
            check(e >= 2, "b=1 mod 4 has e>=2")
            pe = ipow(2, e)
            for r in range(1, pe, 2):
                delta, base_coset = coset_gap_mod(b, pe, r)
                check(base_coset == {r} and delta == pe, "b=1 mod 4 base coset {r}")
                k = 1
                while ipow(2, e + k) <= b * delta:
                    k += 1
                M = ipow(2, e + k)
                P = ipow(2, k)
                check(ord_mod(b, M) == P, "p=2 b=1 mod 4 LTE order")
                act = set()
                x = r % M
                for _ in range(P):
                    act.add(x)
                    x = (x * b) % M
                exp = set(a for a in range(1, M) if (a % pe) == r)
                check(act == exp, "p=2 b=1 mod 4 exact coset lift")
                for d in range(b):
                    check(any(d * M < a * b < (d + 1) * M for a in act), "p=2 b=1 mod 4 aligned bin")
                p2_seed_checks += 1
        else:
            e = v_p(b * b - 1, 2)
            check(e >= 3, "b=3 mod 4 has e>=3")
            pe = ipow(2, e)
            for r in range(1, pe, 2):
                delta, base_coset = coset_gap_mod(b, pe, r)
                check(base_coset == {r, (b * r) % pe}, "b=3 mod 4 base coset {r, b*r}")
                k = 1
                while ipow(2, e + k) <= b * delta:
                    k += 1
                M = ipow(2, e + k)
                P = ipow(2, k + 1)
                check(ord_mod(b, M) == P, "p=2 b=3 mod 4 LTE order")
                act = set()
                x = r % M
                for _ in range(P):
                    act.add(x)
                    x = (x * b) % M
                exp = set(a for a in range(1, M) if (a % pe) in base_coset)
                check(act == exp, "p=2 b=3 mod 4 exact coset lift")
                for d in range(b):
                    check(any(d * M < a * b < (d + 1) * M for a in act), "p=2 b=3 mod 4 aligned bin")
                p2_seed_checks += 1
    # Verify base-3 p=2 explicitly:
    # (i) m=2 (k=1) fails strict coset-gap (16 <= 18 = 3*6), yet 0101 at 1/8 STILL forces all 3 trits in H=4
    #     via preimage 4-trit cylinders index 5 (0012) and index 45 (1200)!
    # (ii) m=4 (k=2) satisfies strict coset-gap 32 > 3*6 = 18 on both odd cosets (r=1 and r=5)!
    d_3_8_1, cs_3_8_1 = coset_gap_mod(3, 8, 1)
    check(cs_3_8_1 == {1, 3} and d_3_8_1 == 6 and 16 <= 3 * 6 and 32 > 3 * 6, "b=3 p=2 m=2,4 gap checks")
    # Explicit preimage cylinders of I_{0101} = (10/81, 11/81) under y -> 2y mod 1:
    # (5/81, 11/162) subset (5/81, 6/81) = I_{0012} (idx 5), (91/162, 46/81) subset (45/81, 46/81) = I_{1200} (idx 45)
    lo_0101, hi_0101 = Fraction(10, 81), Fraction(11, 81)
    b0_lo, b0_hi = fdiv(lo_0101, 2), fdiv(hi_0101, 2)
    b1_lo, b1_hi = fdiv(Fraction(1, 1) + lo_0101, 2), fdiv(Fraction(1, 1) + hi_0101, 2)
    check(b0_lo == Fraction(5, 81) and b0_hi == Fraction(11, 162) and b0_hi < Fraction(6, 81), "m=2 branch 0 in 0012")
    check(b1_lo == Fraction(91, 162) and b1_hi == Fraction(46, 81) and Fraction(45, 81) < b1_lo, "m=2 branch 1 in 1200")
    w_b3_m2 = certify_common_prefix_all_digits(3, 2, 1, 8, 4, 4)
    check(w_b3_m2 == [0, 1, 0, 1], "b=3 m=2 trigger 0101 at 1/8")
    # Arbitrary odd-seed p=2 common-prefix certificates (both b=3 mod 4 and b=1 mod 4):
    certify_common_prefix_all_digits(3, 4, 1, 8, 10, 5)
    certify_common_prefix_all_digits(3, 4, 5, 8, 10, 6)
    certify_common_prefix_all_digits(5, 8, 1, 4, 9, 8)
    certify_common_prefix_all_digits(5, 8, 3, 4, 9, 8)

    # 2C. Exact common-prefix full-alphabet word certificates for headline triggers
    headline_words = [
        # (b, m, r, pe, L, exp_H)
        (10, 7, 3, 7, 27, 27),     # Decimal sub-base 7x: (428571)^4 428
        (10, 7, 4, 7, 27, 27),     # Decimal sub-base 7x: (571428)^4 571
        (10, 13, 2, 13, 25, 26),   # Decimal 13x: (153846)^4 1
        (16, 13, 2, 13, 38, 38),   # Hexadecimal sub-base 13x: (276)^12 27 (3 digits -> 16)
        (16, 11, 2, 11, 47, 47),   # Hexadecimal sub-base 11x: (2E8BA)^9 2E (5 digits -> 16)
        (3, 5, 2, 5, 5, 5),        # Base-3 minimal odd-prime 5x: 10121
        (3, 11, 8, 121, 10, 11),   # Base-3 Wieferich 11x: 0012100121
        (2, 5, 1, 5, 4, 5),        # Binary 5x: 0011
        (2, 7, 1, 7, 4, 6),        # Binary 7x: 0010
        (4, 7, 1, 7, 7, 7),        # Base-4 7x: 0210210
    ]
    for b, m, r, pe, L, exp_H in headline_words:
        certify_common_prefix_all_digits(b, m, r, pe, L, exp_H)

    # 2D. Omitted-digit rational controls and complete canonical-seed minimality exclusions
    # for decimal (m=3,9 excluded -> m=7 minimal) and hex (m=3,5,7,9 excluded -> m=11 minimal),
    # plus corrected base-25 (p=7, Delta=4, 49 < 100) and hex 13x k=0 at matching seed r=2!
    d_25_7, cs_25_7 = coset_gap_mod(25, 7, 1)
    check(cs_25_7 == {1, 2, 4} and d_25_7 == 4 and 49 < 25 * d_25_7, "b=25 p=7 r=1 Delta=4, 49<100")
    omitted_digit_controls = [
        # (b, num, den, m, expected_omitted_digits)
        (16, 1, 9, 3, [0, 2, 3, 4, 5, 6, 8, 9, 10, 11, 13, 14, 15]),    # hex m=3 (period 3 < 16)
        (16, 1, 25, 5, [1, 2, 4, 5, 6, 8, 9, 11, 12, 14, 15]),          # hex m=5 (period 5 < 16)
        (16, 1, 49, 7, [6, 13]),                                         # hex m=7 coset r=1 ({1,2,4})
        (16, 3, 49, 7, [2, 9]),                                          # hex m=7 coset r=3 ({3,5,6})
        (16, 1, 27, 9, [1, 3, 6, 8, 10, 12, 15]),                        # hex m=9 (period 9 < 16)
        (16, 2, 13, 1, [0, 1, 3, 4, 5, 8, 9, 10, 11, 12, 13, 14, 15]),   # hex p=13 k=0 matching seed r=2
        (25, 1, 49, 7, [3, 6, 10, 13, 17, 20, 24]),                      # base-25 p=7 k=1 (Delta=4, 49 < 100)
        (10, 1, 7, 1, [0, 3, 6, 9]),                                     # dec p=7 k=0
        (10, 1, 27, 3, [1, 2, 4, 5, 6, 8, 9]),                           # dec m=3 (period 3 < 10)
        (10, 1, 81, 9, [8]),                                             # dec m=9 (period 9 < 10)
    ]
    for b, num, den, m, exp_omit in omitted_digit_controls:
        per = ord_mod(b, den)
        digs = digits_of_rational(num, den, b, per)
        omitted = sorted(set(range(b)) - set(digs))
        check(omitted == exp_omit, "omitted-digit control mismatch for " + str((b, num, den)))
        check(den % m == 0, "m divides den")
    # Exhaustive canonical-seed exclusions:
    # Decimal m=3 (den 27) and m=9 (den 81) have period 3 < 10 and 9 < 10 for every coprime seed.
    check(ord_mod(10, 27) == 3 and ord_mod(10, 81) == 9, "decimal m=3,9 period < 10")
    # Hex m=3 (den 9), m=5 (den 25), m=9 (den 27) have period 3, 5, 9 < 16 for every coprime seed;
    # and hex m=7 (den 49) has only 2 canonical seed cosets mod 7 ({1,2,4} and {3,5,6}), both checked above!
    check(ord_mod(16, 9) == 3 and ord_mod(16, 25) == 5 and ord_mod(16, 27) == 9, "hex m=3,5,9 period < 16")
    _, cs_16_7_1 = coset_gap_mod(16, 7, 1)
    _, cs_16_7_3 = coset_gap_mod(16, 7, 3)
    check((cs_16_7_1 | cs_16_7_3) == {1, 2, 3, 4, 5, 6}, "hex m=7 cosets exhaust (Z/7Z)*")

    return len(towers), sub_base_count, wieferich_count, len(headline_words), len(omitted_digit_controls), p2_seed_checks


# ---------------------------------------------------------------------------
# Audit 3: Theorem 3 — Complete Base-3 Companion Atlas, Exact Base-3 Doubling
#          Identity, Super-Unmultiplied Gap Anomaly (5/81 > 1/18), Zero-Gap
#          Word Trichotomy, & Classical Constant Finite Certificates
# ---------------------------------------------------------------------------

def rational_in_cantor_b3(d, num, den):
    """Exact verification that num/den in [0, 1] belongs to K_3(d), checking both
    standard and terminating-as-2 expansions."""
    if num == 0:
        return d != 0
    if num == den:
        return d != 2
    g = math.gcd(num, den)
    n = num // g
    q = den // g
    # Standard expansion
    seen = set()
    r = n
    std_ok = True
    while r != 0 and r not in seen:
        seen.add(r)
        r = r * 3
        if (r // q) == d:
            std_ok = False
            break
        r = r % q
    if std_ok and r == 0 and d == 0:
        std_ok = False
    if std_ok:
        return True
    # Terminating-as-2 expansion (exists iff q is a power of 3)
    if d == 2:
        return False
    tmp = q
    s = 0
    while tmp % 3 == 0:
        tmp //= 3
        s += 1
    if tmp != 1:
        return False
    val = n - 1
    for _ in range(s):
        if (val % 3) == d:
            return False
        val //= 3
    return True


def b3_hull_intervals(d, depth):
    ivs = [0]
    for _ in range(depth):
        ivs = [a * 3 + dig for a in ivs for dig in (0, 1, 2) if dig != d]
    den = ipow(3, depth)
    if d == 0:
        return [(Fraction(2 * a + 1, 2 * den), Fraction(a + 1, den)) for a in ivs]
    elif d == 2:
        return [(Fraction(a, den), Fraction(2 * a + 1, 2 * den)) for a in ivs]
    else:
        return [(Fraction(a, den), Fraction(a + 1, den)) for a in ivs]


def merge_mod1_intervals(ivs, m):
    segs = []
    for l, r in ivs:
        ml = m * l
        mr = m * r
        if mr - ml >= Fraction(1, 1):
            return [(Fraction(0, 1), Fraction(1, 1))]
        k = f_floor(ml)
        ml = ml - Fraction(k, 1)
        mr = mr - Fraction(k, 1)
        if mr <= Fraction(1, 1):
            segs.append((ml, mr))
        else:
            segs.append((ml, Fraction(1, 1)))
            segs.append((Fraction(0, 1), mr - Fraction(1, 1)))
    segs.sort()
    merged = []
    for l, r in segs:
        if not merged or l > merged[-1][1]:
            merged.append([l, r])
        elif r > merged[-1][1]:
            merged[-1][1] = r
    return [(a, b) for a, b in merged]


def exact_gaps_from_merged(merged):
    gaps = []
    if merged[0][0] > Fraction(0, 1):
        gaps.append((Fraction(0, 1), merged[0][0]))
    for i in range(len(merged) - 1):
        gaps.append((merged[i][1], merged[i + 1][0]))
    if merged[-1][1] < Fraction(1, 1):
        gaps.append((merged[-1][1], Fraction(1, 1)))
    return gaps


def exact_b3_horizon(m, d, alpha, beta, max_H):
    ivs = [0]
    for H in range(1, max_H + 1):
        ivs = [a * 3 + dig for a in ivs for dig in (0, 1, 2) if dig != d]
        den = ipow(3, H)
        hit = False
        for j in range(m):
            L = fdiv(Fraction(j, 1) + alpha, m)
            R = fdiv(Fraction(j, 1) + beta, m)
            # Binary search on sorted ivs: we need a/den < R and (a+1)/den > L
            # i.e. a*R.den < R.num*den and (a+1)*L.den > L.num*den
            lo_idx = 0
            hi_idx = len(ivs)
            while lo_idx < hi_idx:
                mid = (lo_idx + hi_idx) // 2
                if (ivs[mid] + 1) * L.denominator <= L.numerator * den:
                    lo_idx = mid + 1
                else:
                    hi_idx = mid
            if lo_idx < len(ivs):
                a = ivs[lo_idx]
                if a * R.denominator < R.numerator * den:
                    hit = True
                    break
        if not hit:
            return H
    return None


def verify_global_gap_b3(m, d_set, exp_len, exp_arc, hull_depth, pt_depth):
    """Globally certify exact maximal gap of union_{d in d_set} m K_3(d) mod 1:
    (1) Lower bound: exp_arc is disjoint from depth-hull union;
    (2) Upper bound: verified genuine Cantor points in K_3(d) have max cyclic gap <= exp_len."""
    all_segs = []
    verified_pts = {Fraction(0, 1)}
    for d in d_set:
        hull = b3_hull_intervals(d, hull_depth)
        all_segs.extend(merge_mod1_intervals(hull, m))
        pts_hull = b3_hull_intervals(d, pt_depth)
        for l, r in pts_hull:
            check(rational_in_cantor_b3(d, l.numerator, l.denominator), "hull left not in K_3(d)")
            check(rational_in_cantor_b3(d, r.numerator, r.denominator), "hull right not in K_3(d)")
            verified_pts.add(f_fract(m * l))
            verified_pts.add(f_fract(m * r))
    # Lower bound check
    all_segs.sort()
    u = []
    for l, r in all_segs:
        if not u or l > u[-1][1]:
            u.append([l, r])
        elif r > u[-1][1]:
            u[-1][1] = r
    a_exp, b_exp = exp_arc
    check(b_exp - a_exp == exp_len, "exp_arc length mismatch")
    for l, r in u:
        check(r <= a_exp or l >= b_exp, "exp_arc intersects hull!")
    # Global upper bound check via cyclic scan of verified_pts
    sp = sorted(verified_pts)
    max_cyc = Fraction(1, 1) + sp[0] - sp[-1]
    for i in range(len(sp) - 1):
        g = sp[i + 1] - sp[i]
        if g > max_cyc:
            max_cyc = g
    check(max_cyc == exp_len, "global upper bound mismatch: got " + str(max_cyc) + " exp " + str(exp_len))


def integer_isqrt_bracket(D, scale):
    """Exact integer floor of scale * sqrt(D), so lo/scale < sqrt(D) < (lo+1)/scale."""
    n = D * scale * scale
    lo = math.isqrt(n)
    check(lo * lo < n and (lo + 1) * (lo + 1) > n, "non-square D bracket")
    return lo


def classical_b3_trits(name, N_trits):
    """Compute certified exact first N_trits base-3 digits and exact scaled integer bracket
    lo <= scale * x <= hi (at scale = 3^{N_trits + guard}, guard = 14) using pure integer
    arithmetic. Soundness relies on exact floor agreement (int_lo == int_hi and
    frac_lo == frac_hi) for the N_trits prefix, followed by strict propagated interval
    inclusion inside each hit arc (a < r_lo/scale and r_hi/scale < b when q_lo == q_hi)."""
    guard = 14
    scale = ipow(3, N_trits + guard)
    if name == "sqrt2":
        lo = integer_isqrt_bracket(2, scale)
        hi = lo + 1
    elif name == "sqrt5":
        lo = integer_isqrt_bracket(5, scale)
        hi = lo + 1
    elif name == "phi":
        # (1 + sqrt(5))/2: bracket 2*scale * phi = scale + scale*sqrt(5)
        s5 = integer_isqrt_bracket(5, scale)
        lo = (scale + s5) // 2
        hi = (scale + s5 + 2) // 2
    elif name == "ln2":
        # ln 2 = 2 * atanh(1/3) = 2 * sum_{k>=0} 1 / ((2k+1) * 3^{2k+1})
        # Tail after k=K is < 2 / ((2K+3) * 3^{2K+3}) * 9/8 < 1 / 3^{2K+2}
        K = (N_trits + guard) // 2 + 4
        lo = 0
        hi = 0
        p3 = 3
        for k in range(K + 1):
            denom = (2 * k + 1) * p3
            q_term = (2 * scale) // denom
            lo += q_term
            hi += q_term + 1
            p3 = p3 * 9
        # Add exact tail bound < 3 * scale / ((2K+3) * p3) + 1
        hi += (3 * scale) // ((2 * K + 3) * p3) + 2
    elif name == "e":
        # e = sum_{k>=0} 1/k!; tail after K is < 2 / (K+1)!
        lo = 0
        hi = 0
        fact = 1
        k = 0
        while fact <= 4 * scale:
            q_term = scale // fact
            lo += q_term
            hi += q_term + 1
            k += 1
            fact = fact * k
        hi += 2
    elif name == "pi":
        # Machin: pi = 16*atan(1/5) - 4*atan(1/239), alternating series!
        def atan_bracket(inv_x):
            # returns (lo_s, hi_s) for scale * atan(1/inv_x)
            lo_a = 0
            hi_a = 0
            px = inv_x
            k = 0
            while True:
                denom = (2 * k + 1) * px
                if denom > 4 * scale:
                    # Alternating remainder: next term has sign (-1)^k
                    rem = scale // denom + 1
                    if (k & 1) == 0:
                        hi_a += rem
                    else:
                        lo_a -= rem
                    break
                q_t = scale // denom
                if (k & 1) == 0:
                    lo_a += q_t
                    hi_a += q_t + 1
                else:
                    lo_a -= (q_t + 1)
                    hi_a -= q_t
                px = px * inv_x * inv_x
                k += 1
            return lo_a, hi_a
        lo5, hi5 = atan_bracket(5)
        lo239, hi239 = atan_bracket(239)
        lo = 16 * lo5 - 4 * hi239
        hi = 16 * hi5 - 4 * lo239
    else:
        raise RuntimeError("unknown constant")
    # Extract fractional part scaled by 3^N_trits and verify lo and hi agree on all N_trits!
    # Also return exact scaled bracket (lo, hi, scale) for m*x exact evaluation!
    div_g = ipow(3, guard)
    int_lo = lo // scale
    int_hi = hi // scale
    check(int_lo == int_hi, "integer part mismatch for " + name)
    frac_lo = (lo - int_lo * scale) // div_g
    frac_hi = (hi - int_hi * scale) // div_g
    check(frac_lo == frac_hi, "trit bracket boundary ambiguity for " + name)
    trits = []
    tmp = frac_lo
    for _ in range(N_trits):
        trits.append(tmp % 3)
        tmp //= 3
    trits.reverse()
    return trits, lo, hi, scale


def run_audit_3():
    # 3A. Exact Base-3 Doubling Identity: 2m K_3(0) mod 1 == 2m K_3(2) mod 1 == m K_3(1) mod 1
    doubling_checks = 0
    for m in (1, 2, 4, 5, 7, 8):
        h0 = merge_mod1_intervals(b3_hull_intervals(0, 6), 2 * m)
        h2 = merge_mod1_intervals(b3_hull_intervals(2, 6), 2 * m)
        h1 = merge_mod1_intervals(b3_hull_intervals(1, 6), m)
        check(h0 == h1 and h2 == h1, "Base-3 doubling identity failed at m=" + str(m))
        doubling_checks += 1

    # 3B. Globally certify all 28 exact maximal gaps across m in {1, 2, 4, 5, 7, 8, 16}
    # Format: (m, d_set, exp_len, exp_arc, hull_depth, pt_depth)
    global_specs = [
        # m = 1
        (1, (0,), Fraction(1, 2), (Fraction(0, 1), Fraction(1, 2)), 4, 4),
        (1, (1,), Fraction(1, 3), (Fraction(1, 3), Fraction(2, 3)), 4, 4),
        (1, (2,), Fraction(1, 2), (Fraction(1, 2), Fraction(1, 1)), 4, 4),
        (1, (0, 1, 2), Fraction(1, 18), (Fraction(1, 6), Fraction(2, 9)), 5, 5),
        # m = 2
        (2, (0,), Fraction(1, 3), (Fraction(1, 3), Fraction(2, 3)), 4, 4),
        (2, (1,), Fraction(1, 9), (Fraction(2, 9), Fraction(1, 3)), 5, 5),
        (2, (2,), Fraction(1, 3), (Fraction(1, 3), Fraction(2, 3)), 4, 4),
        (2, (0, 1, 2), Fraction(1, 27), (Fraction(1, 9), Fraction(4, 27)), 5, 5),
        # m = 4
        (4, (0,), Fraction(1, 9), (Fraction(2, 9), Fraction(1, 3)), 5, 5),
        (4, (1,), Fraction(1, 9), (Fraction(4, 9), Fraction(5, 9)), 5, 5),
        (4, (2,), Fraction(1, 9), (Fraction(2, 9), Fraction(1, 3)), 5, 5),
        (4, (0, 1, 2), Fraction(4, 81), (Fraction(19, 81), Fraction(23, 81)), 6, 6),
        # m = 5
        (5, (0,), Fraction(5, 54), (Fraction(16, 27), Fraction(37, 54)), 6, 6),
        (5, (1,), Fraction(4, 81), (Fraction(5, 81), Fraction(1, 9)), 6, 6),
        (5, (2,), Fraction(5, 54), (Fraction(17, 54), Fraction(11, 27)), 6, 6),
        (5, (0, 1, 2), Fraction(1, 54), (Fraction(5, 54), Fraction(1, 9)), 6, 6),
        # m = 7
        (7, (0,), Fraction(5, 54), (Fraction(0, 1), Fraction(5, 54)), 6, 6),
        (7, (1,), Fraction(1, 27), (Fraction(13, 27), Fraction(14, 27)), 6, 6),
        (7, (2,), Fraction(5, 54), (Fraction(49, 54), Fraction(1, 1)), 6, 6),
        (7, (0, 1, 2), Fraction(1, 162), (Fraction(25, 486), Fraction(14, 243)), 7, 7),
        # m = 8 (SUPER-UNMULTIPLIED FULL-ALPHABET ANOMALY: 5/81 > 1/18!)
        (8, (0,), Fraction(1, 9), (Fraction(4, 9), Fraction(5, 9)), 5, 5),
        (8, (1,), Fraction(5, 81), (Fraction(38, 81), Fraction(43, 81)), 6, 6),
        (8, (2,), Fraction(1, 9), (Fraction(4, 9), Fraction(5, 9)), 5, 5),
        (8, (0, 1, 2), Fraction(5, 81), (Fraction(38, 81), Fraction(43, 81)), 6, 6),
        # m = 16
        (16, (0,), Fraction(5, 81), (Fraction(38, 81), Fraction(43, 81)), 6, 6),
        (16, (1,), Fraction(13, 243), (Fraction(115, 243), Fraction(128, 243)), 7, 7),
        (16, (2,), Fraction(5, 81), (Fraction(38, 81), Fraction(43, 81)), 6, 6),
        (16, (0, 1, 2), Fraction(13, 243), (Fraction(115, 243), Fraction(128, 243)), 7, 7),
    ]
    for m, d_set, exp_len, exp_arc, h_d, p_d in global_specs:
        verify_global_gap_b3(m, d_set, exp_len, exp_arc, h_d, p_d)

    # Verify Super-Unmultiplied Full-Alphabet Anomaly & Exact Unshrunk Horizons
    check(Fraction(5, 81) > Fraction(1, 18), "gamma_{3,all}(8) > gamma_{3,all}(1)")
    h_m8_arc = [exact_b3_horizon(8, d, Fraction(38, 81), Fraction(43, 81), 8) for d in (0, 1, 2)]
    check(h_m8_arc == [5, 4, 5], "m=8 (38/81, 43/81) exact unshrunk horizons")
    h_m16_arc = [exact_b3_horizon(16, d, Fraction(115, 243), Fraction(128, 243), 9) for d in (0, 1, 2)]
    check(h_m16_arc == [7, 5, 7], "m=16 (115/243, 128/243) exact unshrunk horizons")
    h_m16_111 = [exact_b3_horizon(16, d, Fraction(13, 27), Fraction(14, 27), 8) for d in (0, 1, 2)]
    check(h_m16_111 == [6, 5, 6], "m=16 111 exact horizons")
    h_m4_arc = [exact_b3_horizon(4, d, Fraction(19, 81), Fraction(23, 81), 8) for d in (0, 1, 2)]
    check(h_m4_arc == [4, 4, 5], "m=4 (19/81, 23/81) exact unshrunk horizons")

    # Verify k=5 (m=32) central-gap collapse:
    # (1) In 32*C mod 1 (missing-1 alone): central gap is (9833/19683, 9850/19683) (width 17/19683),
    #     and off-center maximum is (32/729, 13/243) (width 7/729).
    # (2) In the full-alphabet union (16*C mod 1) U (32*C mod 1): 320/6561 = 16*(20/6561)
    #     (with 20/6561 in K_3(1), 10/6561 in K_3(2), 6581/13122 in K_3(0)) lies strictly inside
    #     (32/729, 13/243), so that gap is killed; the central gap (9833/19683, 9850/19683)
    #     survives in both complements, and the full-alphabet maximum is 5/729 on (152/2187, 167/2187)!
    m32_merged = merge_mod1_intervals(b3_hull_intervals(1, 9), 32)
    m32_gaps = exact_gaps_from_merged(m32_merged)
    g_half_32 = [g for g in m32_gaps if g[0] < Fraction(1, 2) < g[1]]
    check(len(g_half_32) == 1 and g_half_32[0] == (Fraction(9833, 19683), Fraction(9850, 19683)),
          "m=32 central gap exact")
    max_g_32 = max(m32_gaps, key=lambda g: g[1] - g[0])
    check(max_g_32 == (Fraction(32, 729), Fraction(13, 243))
          and max_g_32[1] - max_g_32[0] == Fraction(7, 729), "m=32 missing-1 off-center max 7/729")
    check(Fraction(17, 19683) < Fraction(7, 729), "m=32 missing-1 central collapse")
    # Explicit killing point 320/6561 in (32*K_3(0) cap 32*K_3(2) mod 1) = 16*C mod 1:
    check(rational_in_cantor_b3(1, 20, 6561)
          and rational_in_cantor_b3(2, 10, 6561)
          and rational_in_cantor_b3(0, 6581, 13122), "m=32 killing preimages in K_3")
    check(f_fract(16 * Fraction(20, 6561)) == Fraction(320, 6561)
          and f_fract(32 * Fraction(10, 6561)) == Fraction(320, 6561)
          and f_fract(32 * Fraction(6581, 13122)) == Fraction(320, 6561), "m=32 killing image 320/6561")
    check(Fraction(32, 729) < Fraction(320, 6561) < Fraction(13, 243), "320/6561 kills (32/729, 13/243)")
    # Globally certify full-alphabet maximum gamma_{3,all}(32) = 5/729 on (152/2187, 167/2187)
    verify_global_gap_b3(32, (0, 1, 2), Fraction(5, 729),
                         (Fraction(152, 2187), Fraction(167, 2187)), 8, 8)
    check(Fraction(17, 19683) < Fraction(5, 729), "m=32 full-alphabet central collapse")

    # 3C. Zero-gap exhaustive word trichotomy across L_min-1 and L_min for m in {1,2,4,5,7,8,16}
    # Precompute verified Cantor points per digit at depth 6 (and 7 if needed)
    pts_by_d = {}
    for d in (0, 1, 2):
        pts = set()
        for l, r in b3_hull_intervals(d, 6):
            pts.add(l)
            pts.add(r)
        # Also add midpoints from depth 7 for tight rejections
        for l, r in b3_hull_intervals(d, 7):
            pts.add(l)
            pts.add(r)
        pts_by_d[d] = sorted(pts)

    census_specs = [
        # (m, L_min, exp_open_Lmin, exp_fin_Lmin, exp_open_only_Lmin)
        (1, 3, 6, 6, 0),
        (2, 3, 6, 2, 4),
        (4, 4, 16, 8, 8),
        (5, 4, 4, 4, 0),
        (7, 5, 10, 10, 0),
        (8, 3, 1, 1, 0),
        (16, 3, 1, 1, 0),
    ]
    total_rej = 0
    total_open_only = 0
    total_fin = 0
    for m, Lmin, exp_open, exp_fin, exp_oo in census_specs:
        # Build sorted image points per digit for fast rejection lookup
        img_pts_all = []
        img_pts_d0 = set()
        img_pts_d2 = set()
        for d in (0, 1, 2):
            for y in pts_by_d[d]:
                my = f_fract(m * y)
                img_pts_all.append((my, d, y))
                if d == 0:
                    img_pts_d0.add(my)
                elif d == 2:
                    img_pts_d2.add(my)
        img_pts_all.sort(key=lambda t: t[0])
        img_vals = [t[0] for t in img_pts_all]

        # Build merged hull of union_{d=0..2} m K_3(d) mod 1 at depth 7
        all_h = []
        for d in (0, 1, 2):
            all_h.extend(merge_mod1_intervals(b3_hull_intervals(d, 7), m))
        all_h.sort()
        hull_u = []
        for l, r in all_h:
            if not hull_u or l > hull_u[-1][1]:
                hull_u.append([l, r])
            elif r > hull_u[-1][1]:
                hull_u[-1][1] = r

        for L in (Lmin - 1, Lmin):
            den = ipow(3, L)
            n_rej = 0
            n_oo = 0
            n_fin = 0
            for c in range(den):
                a = Fraction(c, den)
                b_end = Fraction(c + 1, den)
                # Check if strictly disjoint from hull_u
                disjoint = True
                for hl, hr in hull_u:
                    if hl < b_end and hr > a:
                        disjoint = False
                        break
                if not disjoint:
                    # Must find an explicit verified genuine Cantor point strictly inside (a, b_end)!
                    # Binary search img_vals for first > a
                    lo_i = 0
                    hi_i = len(img_vals)
                    while lo_i < hi_i:
                        mid = (lo_i + hi_i) // 2
                        if img_vals[mid] <= a:
                            lo_i = mid + 1
                        else:
                            hi_i = mid
                    found_pt = (lo_i < len(img_vals) and img_vals[lo_i] < b_end)
                    check(found_pt, "rejected cell lacked explicit Cantor witness at m=" + str(m) + " L=" + str(L) + " c=" + str(c))
                    my_w, d_w, y_w = img_pts_all[lo_i]
                    check(rational_in_cantor_b3(d_w, y_w.numerator, y_w.denominator), "witness not in K_3")
                    check(a < f_fract(m * y_w) < b_end, "witness not strictly inside cylinder")
                    n_rej += 1
                else:
                    hs = [exact_b3_horizon(m, d, a, b_end, 10) for d in (0, 1, 2)]
                    if all(h is not None for h in hs):
                        n_fin += 1
                    else:
                        # Must have an outer endpoint witness: right endpoint in m K_3(0) mod 1
                        # OR left endpoint in m K_3(2) mod 1!
                        has_outer_wit = (b_end in img_pts_d0) or (a in img_pts_d2)
                        check(has_outer_wit, "open-only cell lacked outer endpoint witness at m=" + str(m) + " L=" + str(L) + " c=" + str(c))
                        n_oo += 1
            if L == Lmin - 1:
                check(n_fin == 0 and n_oo == 0 and n_rej == den, "Lmin-1 must be 100% rejected")
            else:
                check(n_fin + n_oo == exp_open and n_fin == exp_fin and n_oo == exp_oo,
                      "Lmin trichotomy mismatch for m=" + str(m))
            total_rej += n_rej
            total_open_only += n_oo
            total_fin += n_fin

    # 3D. Finite certificate: 300-trit exact prefixes of sqrt2, phi, sqrt5, ln2, pi, e
    # checking genuine hits on Base-3 2x (102/120), 4x ((19/81,23/81)), 5x (0022/1012/1210/2200),
    # 8x ((38/81,43/81)), and 16x ((115/243,128/243))!
    N_trits = 300
    classic_hits = 0
    hits_by_const = {}
    triggers = [
        # (m, list of (alpha, beta, max_H))
        (2, [(Fraction(11, 27), Fraction(12, 27), 3), (Fraction(15, 27), Fraction(16, 27), 3)]),
        (4, [(Fraction(19, 81), Fraction(23, 81), 5)]),
        (5, [(Fraction(8, 81), Fraction(9, 81), 6), (Fraction(32, 81), Fraction(33, 81), 6),
             (Fraction(48, 81), Fraction(49, 81), 6), (Fraction(72, 81), Fraction(73, 81), 6)]),
        (8, [(Fraction(38, 81), Fraction(43, 81), 5)]),
        (16, [(Fraction(115, 243), Fraction(128, 243), 7)]),
    ]
    for name in ("sqrt2", "phi", "sqrt5", "ln2", "pi", "e"):
        trits, lo, hi, scale = classical_b3_trits(name, N_trits)
        c_hits = 0
        for m, arcs in triggers:
            # Compute certified {3^n * m * x} bracket for n = 0 .. N_trits - 8
            mlo = m * lo
            mhi = m * hi
            cur_lo = mlo % scale
            cur_hi = mhi % scale
            # Safe per-step shift using exact modulo: maintain exact (m*lo*3^n mod scale)
            for n in range(N_trits - 8):
                # Check if mlo*3^n and mhi*3^n are in same integer bin
                q_lo = mlo // scale
                q_hi = mhi // scale
                if q_lo == q_hi:
                    r_lo = mlo - q_lo * scale
                    r_hi = mhi - q_hi * scale
                    # Check each trigger arc (a, b_end, max_H) with sound bracket inclusion:
                    # a < r_lo/scale and r_hi/scale < b_end
                    for a_arc, b_arc, max_H in arcs:
                        if a_arc.numerator * scale < r_lo * a_arc.denominator and r_hi * b_arc.denominator < b_arc.numerator * scale:
                            window = trits[n : n + max_H]
                            check(set(window) == {0, 1, 2},
                                  "classical hit failed full-alphabet forcing: " + name + " m=" + str(m) + " n=" + str(n))
                            c_hits += 1
                            classic_hits += 1
                mlo = mlo * 3
                mhi = mhi * 3
                # Reduce by common integer multiple of scale to keep integers bounded
                sub_q = mlo // scale
                mlo -= sub_q * scale
                mhi -= sub_q * scale
        hits_by_const[name] = c_hits
        check(c_hits > 0, "expected at least one certified finite hit on " + name)

    return doubling_checks, len(global_specs), total_rej, total_open_only, total_fin, classic_hits, hits_by_const


def main():
    nodes, neg_rej, viol = run_audit_0()
    p_eq, b_orb, eul, var_c, tr_c = run_audit_1()
    towers, sub_b, wief, head_w, c_ex, p2_c = run_audit_2()
    dbl, g_gaps, t_rej, t_oo, t_fin, cl_hits, cl_map = run_audit_3()
    lines = [
        "PHASE 60 W1-W NEON ZERO-FLOAT VERIFIER: ALL AUDITS PASSED",
        "Audit 0 (AST): nodes=" + str(nodes) + " negatives_rejected=" + str(neg_rej) + " violations=" + str(viol),
        "Audit 1 (Contraction & Shifted Transfer): phase_eq=" + str(p_eq)
        + " below_cmp=" + str(b_orb) + " euler_Lnorm=" + str(eul)
        + " var_halving=" + str(var_c) + " shift_trans=" + str(tr_c),
        "Audit 2 (Universal Cyclotomic Law): towers=" + str(towers)
        + " sub_base=" + str(sub_b) + " wieferich=" + str(wief)
        + " headline_words=" + str(head_w) + " omit_ctrl=" + str(c_ex) + " p2_seeds=" + str(p2_c),
        "Audit 3 (Base-3 Atlas & Classical): doubling_id=" + str(dbl)
        + " global_gaps=" + str(g_gaps) + " cert_rej=" + str(t_rej)
        + " cert_open_only=" + str(t_oo) + " cert_fin=" + str(t_fin)
        + " classical_hits=" + str(cl_hits),
        "TOTAL_EXACT_CHECKS=" + str(CHECK_COUNT) + " FAILURES=" + str(FAILURE_COUNT),
    ]
    out = "\n".join(lines) + "\n"
    sys.stdout.buffer.write(out.encode("ascii"))
    sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()
