"""Phase 63 Wave II Adversarial Exchange (W2-Ex-MultiBaseWildcard-FW, Neon).

Exact zero-float verifier coupling frozen Track F (W1-F-MultiBaseRate) with
frozen Track W (W1-W-Wildcard) on separated vs. clustered multi-base evidence.

Pure stdlib {ast, fractions, pathlib, sys}; exact int / Fraction arithmetic only.
Zero math import, zero float, zero complex, zero float/complex literals,
zero ast.Div, zero ast.Pow, zero built-in pow, zero assert, zero eval/exec.

Audits covered:
  Audit 0: Self-AST zero-float / pure-LF audit + 16 negative fixtures +
           active failure-path control (in-process and --fail CLI mode).
  Audit 1 (Theorem FW-1): Exact F-vs-W indexing bridge (V_K^(F) == V_N^(W)),
           three-way unthinned comparison (Phase 62 E_K collapse & harmonic
           spectrum vs F greedy K-packing factor-2 sharpness vs W V_N and
           backward-alternating thinning), exact spacing phase transition at
           s ~ log N and Theta(log log N) rate-ceiling obstruction, plus
           tightened Evertse-Ferretti profile/exception constants (30.5x
           universal forward and 58x desert-edge reverse upgrades over W1-F).
  Audit 2 (Theorem FW-2): Ultra-deep trough telescoping rigidity (exhaustive
           1024 masks + exact binary & base-6 threshold orbits + unbuffered
           cutoff counterexample), exact ordinary-digit reverse valuation
           ladder on (6,12) equal cuts, quantitative trough-depth exponent-
           band desert & forced left-edge peak checks, explicit deep-trough
           witness x_deep hitting BOTH base-asymmetric right-edge scales
           (log 6 / log 12)*N and N, and explicit simultaneous multi-change
           terminal-burst witness x_term via the wrap-around-safe 5-digit
           circle-avoiding pigeonhole selector (exact R_t spikes at
           N - L + 2 + 2t giving 2*R_t base-12 terminal changes, plus
           in-domain negative fixture at delta = 2.004 * 6^{-5} inside
           (2 * 6^{-5}, 24 * 6^{-5}] failing at the I_5 union I_0 wrap-around).
  Audit 3 (Theorem FW-3): Zero-external-input Diophantine transfer constant
           for |x - u/q| >= exp(-M (log q)^nu) across nu in {1,2,3,5,10}
           (certifying c_elem(6,12;1) > 0.226 with zero external inputs),
           optimized Evertse-Ferretti split comparison (> 40x over W1-F s7),
           and stretched-exponential regime beta in (1/2, 1) verifying positive
           bounds, explicit trough countermodel x_beta, Subcase 1 at j=1
           (4 <= q <= 64), ALL 16,319 genuine Subcase 2 denominators at j=1
           (65 <= q <= 16383), and Subcase 1 transition at j=2.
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


def icomb(n, k):
    check(isinstance(n, int) and isinstance(k, int) and n >= 0, "icomb domain")
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num = num * (n - k + i)
        den = den * i
    return num // den


def vp(n, p):
    check(isinstance(n, int) and n != 0 and p > 1, "vp domain")
    x = -n if n < 0 else n
    e = 0
    while x % p == 0:
        e += 1
        x //= p
    return e


def floor_log_int(x, b):
    check(isinstance(x, int) and x >= 1 and b >= 2, "floor_log_int domain")
    lo = 0
    hi = x.bit_length()
    while hi > lo + 1:
        mid = (lo + hi) // 2
        if ipow(b, mid) <= x:
            lo = mid
        else:
            hi = mid
    return lo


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


def f_min(a, b):
    return a if a <= b else b


def f_max(a, b):
    return a if a >= b else b


def f_dist_int(x):
    r = f_fract(x)
    c = Fraction(1, 1) - r
    return r if r <= c else c


def iv_outward(lo, hi, scale_bits=64):
    check(lo <= hi, "iv_outward order")
    S = 1 << scale_bits
    lo_r = Fraction(f_floor(lo * S), S)
    hi_r = Fraction(f_ceil(hi * S), S)
    check(lo_r <= lo and hi <= hi_r, "iv_outward soundness")
    return lo_r, hi_r


def iv_add(a, b):
    return a[0] + b[0], a[1] + b[1]


def iv_mul_pos(a, b):
    check(a[0] >= 0 and b[0] >= 0, "iv_mul_pos non-negative")
    return a[0] * b[0], a[1] * b[1]


def iv_div_pos(a, b):
    check(a[0] >= 0 and b[0] > 0, "iv_div_pos positive")
    return fdiv(a[0], b[1]), fdiv(a[1], b[0])


def log_ratio_bracket(r, terms=24):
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


def log_frac_bracket(fr):
    check(fr > 1, "log_frac_bracket > 1")
    e = 0
    cur = fr
    while cur >= Fraction(2, 1):
        cur = fdiv(cur, 2)
        e += 1
    lo = Fraction(0, 1)
    hi = Fraction(0, 1)
    if e > 0:
        l2_lo, l2_hi = log_int_bracket(2)
        lo = lo + Fraction(e, 1) * l2_lo
        hi = hi + Fraction(e, 1) * l2_hi
    if cur > Fraction(1, 1):
        ql, qh = log_ratio_bracket(cur, terms=26)
        lo = lo + ql
        hi = hi + qh
    check(lo < hi, "log_frac_bracket width")
    return lo, hi


# ---------------------------------------------------------------------------
# Orbit, Digit, Discrepancy, and Multi-Scale Capacity Primitives
# ---------------------------------------------------------------------------

def digits_fast(x, d, n):
    den = x.denominator
    rem = x.numerator % den
    word = []
    for _ in range(n):
        a, rem = divmod(d * rem, den)
        word.append(a)
    return word


def marks_1idx(word):
    # Track F 1-indexed changes: k in [1, len(word)-1] with a_k != a_{k+1}
    # (here word[k-1] is 1-indexed a_k and word[k] is 1-indexed a_{k+1})
    return [k for k in range(1, len(word)) if word[k - 1] != word[k]]


def orbit_points(b, x, N):
    den = x.denominator
    rem = x.numerator % den
    pts = []
    for _ in range(N):
        pts.append(Fraction(rem, den))
        rem = (rem * b) % den
    return pts


def exact_gap_fast(b, x, N):
    # O(N log N) exact gap G_b(N; x) = N*(1 - D_N(x; b)) using sorted integer numerators
    check(N >= 1, "exact_gap_fast N >= 1")
    den = x.denominator
    u = x.numerator % den
    pts = []
    for _ in range(N):
        pts.append(u)
        u = (u * b) % den
    pts.sort()
    levels = [den * i - N * v for i, v in enumerate(pts)]
    return Fraction(N - 1, 1) - Fraction(max(levels) - min(levels), den)


def exact_gap_arc_scan(pts):
    # Independent O(U^2) closed-arc duality check: G_N = min_I (N*|I| + outside)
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
    best_cost = 2 * D * N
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
    return Fraction(best_cost, D)


def volume_V_0idx(H, K):
    if not H:
        return 0
    sh = sorted(H)
    tot = sh[0] + 1 if sh[0] + 1 < K else K
    for i in range(1, len(sh)):
        g = sh[i] - sh[i - 1]
        tot += g if g < K else K
    return tot


def volume_V_1idx(ks, K):
    if not ks:
        return 0
    sk = sorted(ks)
    prev = 0
    tot = 0
    for k in sk:
        g = k - prev
        tot += g if g < K else K
        prev = k
    return tot


def tail_count_E_0idx(H, j):
    if not H:
        return 0
    sh = sorted(H)
    cnt = 1 if (sh[0] + 1) >= j else 0
    for i in range(1, len(sh)):
        if sh[i] - sh[i - 1] >= j:
            cnt += 1
    return cnt


def greedy_pack_1idx(ks, K):
    # Track F §8 greedy K-separated subset using k >= K
    kept = []
    for k in sorted(ks):
        if k < K:
            continue
        if not kept or k - kept[-1] >= K:
            kept.append(k)
    return kept


def backward_thin_0idx(H):
    sh = sorted(H)
    m = len(sh)
    if m == 0:
        return []
    out = [sh[i] for i in range(m - 1, -1, -2)]
    out.reverse()
    return out


def capacity_Phi(H, N, b, tau):
    best = Fraction(0, 1)
    bp = b
    for K in range(1, N + 1):
        t1 = fdiv(Fraction(N, 1) * tau, bp)
        t2 = Fraction(volume_V_0idx(H, K), 1)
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
        val = fdiv(Fraction(N, 1), bp) + Fraction(volume_V_0idx(H, K), 1)
        if val < best:
            best = val
        if Fraction(volume_V_0idx(H, K), 1) > best:
            break
        bp = bp * b
    return best


def rational_from_0idx_hits(b, H):
    if not H:
        return Fraction(0, 1)
    max_h = max(H)
    den = ipow(b, max_h + 1)
    num = 0
    for h in H:
        num += ipow(b, max_h - h)
    return Fraction(num, den)


def prefix_cut(x, d, m):
    word = digits_fast(x, d, m + 1)
    n = max(marks_1idx(word), default=0)
    r = (d - 1) * f_floor(x * ipow(d, n)) + word[n]
    check(n == 0 or (r % d == (word[n] - word[n - 1]) % d and r % d != 0), "prefix_cut residue")
    cut = Fraction(r, (d - 1) * ipow(d, n))
    check(f_abs(x - cut) * ipow(d, m + 1) <= 1, "prefix_cut error")
    return n, r, cut


# ---------------------------------------------------------------------------
# Audit 0: Embedded Zero-Float / Pure-Exact AST Audit + 16 Negative Fixtures
# ---------------------------------------------------------------------------

ALLOWED_IMPORTS = frozenset(["ast", "fractions", "pathlib", "sys"])
FORBIDDEN_NAMES = frozenset([
    "float", "complex", "pow", "eval", "exec", "compile", "__import__", "math", "cmath"
])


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
                if alias.asname in FORBIDDEN_NAMES:
                    violations.append("forbidden_asname:" + str(alias.asname))
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            root = mod.split(".")[0]
            if root not in ALLOWED_IMPORTS:
                violations.append("forbidden_importfrom:" + mod)
            for alias in node.names:
                if alias.name in FORBIDDEN_NAMES or alias.asname in FORBIDDEN_NAMES:
                    violations.append("forbidden_import_name:" + alias.name)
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
        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_NAMES:
                violations.append("forbidden_attr:" + node.attr)
    return node_count, violations


def run_audit_0():
    src_path = Path(__file__)
    raw_bytes = src_path.read_bytes()
    check(b"\r" not in raw_bytes and raw_bytes.endswith(b"\n"), "script must be pure LF with trailing LF")
    src_text = raw_bytes.decode("utf-8")
    nodes, violations = audit_source_ast(src_text)
    check(len(violations) == 0, "self AST violations: " + str(violations))

    neg_fixtures = [
        "import math\n",
        "from math import sqrt\n",
        "import cmath\n",
        "from builtins import float as f\n",
        "x = 0.0\n",
        "z = 1j\n",
        "y = float(3)\n",
        "w = complex(2, 1)\n",
        "q = 3 / 2\n",
        "q /= 5\n",
        "p = 2 ** 3\n",
        "p **= 2\n",
        "r = pow(2, 3)\n",
        "assert False\n",
        "eval('1+1')\n",
        "exec('x=1')\n",
    ]
    rejected = 0
    for sample in neg_fixtures:
        _, vs = audit_source_ast(sample)
        check(len(vs) > 0, "negative fixture not rejected: " + repr(sample))
        rejected += 1

    # Active failure-path control
    global CHECK_COUNT, FAILURE_COUNT
    saved_c = CHECK_COUNT
    saved_f = FAILURE_COUNT
    caught = False
    try:
        check(False, "intentional active failure-path test")
    except RuntimeError:
        caught = True
    CHECK_COUNT = saved_c
    FAILURE_COUNT = saved_f
    check(caught, "active failure path did not raise RuntimeError")
    return nodes, rejected


# ---------------------------------------------------------------------------
# Audit 1 (Theorem FW-1): Multi-Scale Capacity vs Fixed-Scale Packing,
# Spacing Phase Transition, Rate Ceiling, and Tightened EF Constants
# ---------------------------------------------------------------------------

def run_audit_1():
    bridge_cases = 0
    # 1. Exact F-vs-W indexing bridge on actual rational orbits (2, 3, 6, 12)
    for d in (2, 3, 6, 12):
        for x in (Fraction(7, 29), Fraction(17, 47), Fraction(25, 1031)):
            for N in (32, 64):
                word = digits_fast(x, d, N + 1)
                ks = marks_1idx(word)             # 1-indexed in [1, N]
                H = [k - 1 for k in ks]           # 0-indexed in [0, N-1]
                pts = orbit_points(d, x, N)
                G_fast = exact_gap_fast(d, x, N)
                G_arc = exact_gap_arc_scan(pts)
                check(G_fast == G_arc, "exact_gap_fast matches exact_gap_arc_scan")
                # Check clearance tau = d^{-2} on every h in H
                tau = Fraction(1, d * d)
                for h in H:
                    check(f_dist_int(Fraction(d - 1, 1) * pts[h]) >= tau, "ordinary change clearance d^{-2}")
                # Check exact identity V_K^(F) == V_N^(W) and lower bound for K = 1..6
                for K in range(1, 7):
                    vf = volume_V_1idx(ks, K)
                    vw = volume_V_0idx(H, K)
                    check(vf == vw, "exact F-W clipped-volume identity")
                    pk = len(greedy_pack_1idx(ks, K))
                    check(K * pk <= vf <= (2 * K - 1) * pk + K - 1, "F-W packing bracket")
                phi = capacity_Phi(H, N, d, tau)
                check(G_fast >= f_min(Fraction(N // 2, 1), phi), "Theorem 2A / F(11) multi-scale bound")
                bridge_cases += 1

    # 2. Three-way unthinned comparison on good-window mark structures
    threeway_cases = 0
    # (a) Twin-clustered windows: m well-separated pairs {k, k + K - 1}
    #     Greedy K-packing keeps 1 per pair (K*P_K = m*K), while V_N = m*(2K - 1)!
    for K in (4, 8, 16, 32):
        m_pairs = 6
        ks_twin = []
        for idx in range(m_pairs):
            base_k = (idx + 1) * 4 * K
            ks_twin.append(base_k)
            ks_twin.append(base_k + K - 1)
        H_twin = [k - 1 for k in ks_twin]
        V_twin = volume_V_1idx(ks_twin, K)
        P_twin = len(greedy_pack_1idx(ks_twin, K))
        E_twin = tail_count_E_0idx(H_twin, K)
        check(P_twin == m_pairs and E_twin == m_pairs, "twin pairs: P_K == E_K == m")
        check(V_twin == m_pairs * (2 * K - 1), "twin pairs: V_N == m*(2K-1) attains sharp factor 2 - 1/K")
        # Backward-alternating thinning preserves >= V_N / 2 for ALL K' in [1, 2*K]
        H_thin = backward_thin_0idx(H_twin)
        for Kp in range(1, 2 * K + 1):
            check(2 * volume_V_0idx(H_thin, Kp) >= volume_V_0idx(H_twin, Kp), "backward thinning >= 1/2")
        threeway_cases += 1

    # (b) Adjacent-neighbor collapse of Phase 62 E_K (requires K >= 2):
    #     marks at spacing K - 1 give E_K == 0 while V_N and K*P_K remain large!
    for K in (5, 10, 20):
        ks_col = [t * (K - 1) for t in range(1, 15)]
        H_col = [k - 1 for k in ks_col]
        check(tail_count_E_0idx(H_col, K) == 0, "Phase 62 E_K collapses to 0 at spacing K - 1")
        V_col = volume_V_0idx(H_col, K)
        P_col = len(greedy_pack_1idx(ks_col, K))
        check(V_col == 14 * (K - 1) and K * P_col <= V_col <= (2 * K - 1) * P_col + K - 1, "V_N survives E_K collapse")
        threeway_cases += 1

    # (c) Global Harmonic-Spectrum Witness H_M (M = 120, 360) vs unrestricted max_{r >= 1} r*E_r,
    #     AND window-localized harmonic cluster inside (T, D*T] (D = 5):
    #     inside a single fixed-ratio window (T, D*T], unrestricted max_{r >= 1} r*E_r caps V_N/max <= D,
    #     whereas against the K-restricted comparator max_{1 <= r <= M} r*E_r, gain >= H_M - 1 still holds!
    for M in (120, 360):
        pos = -1
        H_h = []
        for i in range(1, M + 1):
            pos += M // i
            H_h.append(pos)
        V_h = volume_V_0idx(H_h, M)
        # Global unrestricted maximum over all r >= 1 (max gap is M, so r > M has E_r == 0):
        max_single = max(r * tail_count_E_0idx(H_h, r) for r in range(1, M + 1))
        check(tail_count_E_0idx(H_h, M + 1) == 0 and max_single == M, "global harmonic max_{r>=1} r*E_r == M")
        _, lnM_hi = log_int_bracket(M)
        check(Fraction(V_h, max_single) > Fraction(3, 4) * lnM_hi, "global V_N beats unrestricted max r*E_r by > 0.75 ln_hi(M)")
        ks_h = [h + 1 for h in H_h]
        P_h = len(greedy_pack_1idx(ks_h, M))
        check(M * P_h <= V_h <= (2 * M - 1) * P_h + M - 1, "F(11) factor-2 cap vs greedy packing on global harmonic set")
        threeway_cases += 1

    # Window-localized harmonic cluster inside (T, 5*T] with T = 10000, M = 120:
    T_loc = 10000
    D_loc = 5
    M_loc = 120
    pos_loc = T_loc - 1
    H_loc = []
    for i in range(1, M_loc + 1):
        pos_loc += M_loc // i
        H_loc.append(pos_loc)
    check(H_loc[0] >= T_loc and H_loc[-1] < D_loc * T_loc, "localized harmonic cluster fits in (T, D*T]")
    V_loc = volume_V_0idx(H_loc, M_loc)
    max_le_M = max(r * tail_count_E_0idx(H_loc, r) for r in range(1, M_loc + 1))
    _, ln120_hi = log_int_bracket(M_loc)
    check(max_le_M == M_loc and Fraction(V_loc, max_le_M) > Fraction(3, 4) * ln120_hi, "localized harmonic beats K-restricted max_{r<=M} r*E_r")
    # Unrestricted max_{r>=1} r*E_r is >= k_1 = H_loc[0] + 1, capping V_loc <= D * max_{r>=1} r*E_r:
    k1_loc = H_loc[0] + 1
    check(tail_count_E_0idx(H_loc, k1_loc) == 1 and V_loc <= D_loc * k1_loc, "single fixed-ratio window caps unrestricted gain by D")
    threeway_cases += 1

    # 3. Exact spacing phase transition at s ~ log N and rate-ceiling check
    #    Finite surrogate test: L = 8 separated clusters (starts 1000*(w+1)^2, not a geometric ladder)
    #    in base d = 2 at N = 2^36 (log_2 N = 36), J = 4 marks/cluster (M_tot = 32),
    #    K_crit = 24 (exponential cap N * 2^{-26} = 1024 > 768 = M_tot * 24).
    spacing_cases = 0
    d_sp = 2
    N_sp = 1 << 36
    L_win = 8
    J_win = 4
    M_tot = L_win * J_win
    tau_sp = Fraction(1, 4)
    # Test g_s = 1, 6 (1/4), 12 (1/2), 18 (3/4), 24 (critical), 48 (2x)
    phis = {}
    for g_s in (1, 6, 12, 18, 24, 48):
        H_wc = []
        for w in range(L_win):
            # Well-separated cluster start: 1000 * (w + 1) * (w + 1)
            start = 1000 * (w + 1) * (w + 1)
            for j in range(J_win):
                H_wc.append(start + j * g_s)
        check(len(H_wc) == M_tot and H_wc[-1] < N_sp, "worst-case good-window marks in [0, N)")
        phi_val = capacity_Phi(H_wc, N_sp, d_sp, tau_sp)
        phis[g_s] = phi_val
        # Universal rate-ceiling upper bound: Phi <= max(1, M_tot * log_d N) = 32 * 36 = 1152
        check(phi_val <= Fraction(M_tot * 36, 1), "universal rate ceiling Phi <= |H| * log_d N")
        # Exact clipped volume at K = 24: L_win * 24 + L_win * (J_win - 1) * min(24, g_s)
        v24 = L_win * 24 + L_win * (J_win - 1) * (g_s if g_s < 24 else 24)
        check(volume_V_0idx(H_wc, 24) == v24, "exact worst-case volume formula")
        spacing_cases += 1
    # Verify strict drop below critical spacing and saturation at critical spacing:
    check(phis[1] < phis[6] < phis[12] < phis[18] < phis[24], "strict monotonicity below critical spacing")
    # At g_s = 1: J-amplified term is only L_win*(J_win - 1)*1 = 24, tiny compared to L_win*24 = 192!
    check(phis[1] < Fraction(300, 1) and phis[24] >= Fraction(768, 1), "sub-critical spacing loses J-amplification")
    # Per-base occupancy check: sparse base (1 mark/window -> L_d == M_d) stays at ratio 1
    # (independent of spacing g_s; max at K = 26 since 2^{36-2-26} = 256 >= 8*26 = 208 > 128),
    # while well-populated companion base (J - 1 = 3 marks/window) drops strictly with g_s:
    H_sparse = [1000 * (w + 1) * (w + 1) for w in range(L_win)]
    check(volume_V_0idx(H_sparse, 24) == L_win * 24, "sparse occupancy L_d == M_d retains full K per mark")
    check(capacity_Phi(H_sparse, N_sp, d_sp, tau_sp) == Fraction(L_win * 26, 1), "sparse occupancy capacity independent of spacing")
    H_comp_6 = [1000 * (w + 1) * (w + 1) + j * 6 for w in range(L_win) for j in range(J_win - 1)]
    H_comp_24 = [1000 * (w + 1) * (w + 1) + j * 24 for w in range(L_win) for j in range(J_win - 1)]
    check(capacity_Phi(H_comp_6, N_sp, d_sp, tau_sp) < capacity_Phi(H_comp_24, N_sp, d_sp, tau_sp), "companion base drops at sub-critical spacing")
    spacing_cases += 1
    # Rational perturbed orbit check at smaller N = 256 verifying exact Theorem 2B inequality (finite witness):
    H_small = [20, 22, 24, 80, 82, 84, 160, 162, 164]
    H_small_t = backward_thin_0idx(H_small)
    x_sm = rational_from_0idx_hits(2, H_small_t) + Fraction(1, ipow(2, 512) * 5)
    G_sm = exact_gap_fast(2, x_sm, 256)
    phi_sm = capacity_Phi(H_small_t, 256, 2, Fraction(1, 4))
    phib_sm = upper_Phi_bar(H_small, 256, 2)
    check(phi_sm <= G_sm <= phib_sm <= Fraction(1 + len(H_small) * 8, 1), "Theorem 2B ceiling attainment on finite rational orbit")
    spacing_cases += 1

    # 4. Tightened Evertse-Ferretti profile counts & asymptotic constants (FW-1(4))
    ef_cases = 0
    for D in (5, 6, 8):
        b_fwd = 32 * D - 30
        b_rev = 16 * D - 15
        for J in range(2, 35):
            # Forward exact tagged-multiset stars-and-bars bound:
            # 2 * (16*(D-1)*J + 1) + 1 symbols, multiset of size J-1 -> comb((32D-31)J + 1, J - 1)
            c_fwd_exact = icomb((32 * D - 31) * J + 1, J - 1)
            c_fwd_up = icomb(b_fwd * J, J)
            check(c_fwd_exact <= c_fwd_up, "forward tagged-multiset bound")
            # Reverse exact single-base multiset bound: comb((16D-15)J, J - 1) <= comb(b_rev*J, J)
            c_rev_exact = icomb(b_rev * J, J - 1)
            c_rev_up = icomb(b_rev * J, J)
            check(c_rev_exact <= c_rev_up, "reverse single-base multiset bound")
            ef_cases += 1
    # Exact 1-line zero-Stirling Binomial Theorem bounds for D = 5:
    # 130^130 / 129^129 < 354 => 4 * 354 = 1416 < 2^11, and 1416^2 < 2^21 (H_fwd = 21/2)
    # 65^65 / 64^64 < 177 => 4 * 177 = 708 < 2^10, and 708^2 < 2^19 (H_rev = 19/2)
    check(ipow(130, 130) < 354 * ipow(129, 129), "130^130 / 129^129 < 354")
    check(4 * 354 == 1416 and 1416 * 1416 < ipow(2, 21), "forward 4*354 = 1416 < 2^{21/2}")
    check(ipow(65, 65) < 177 * ipow(64, 64), "65^65 / 64^64 < 177")
    check(4 * 177 == 708 and 708 * 708 < ipow(2, 19), "reverse 4*177 = 708 < 2^{19/2}")
    # Also verify exact binomial bound for J = 2..20 against 354^J and 177^J directly
    for J in range(2, 21):
        check(icomb(130 * J, J) < ipow(354, J), "comb(130J, J) < 354^J")
        check(icomb(65 * J, J) < ipow(177, J), "comb(65J, J) < 177^J")
        ef_cases += 1

    # Outward-rounded rational log checks for asymptotic constant ratios:
    ln2_lo, ln2_hi = log_int_bracket(2)
    ln6_lo, ln6_hi = log_int_bracket(6)
    ln12_lo, ln12_hi = log_int_bracket(12)
    ln72_lo, ln72_hi = log_int_bracket(72)
    ln520_lo, ln520_hi = log_int_bracket(520)
    ln260_lo, ln260_hi = log_int_bracket(260)
    # Check 1 + ln(520) < 7.26 and 320 * ln(2) / (1 + ln(520)) > 30.5!
    c_fwd_hi = Fraction(1, 1) + ln520_hi
    c_rev_hi = Fraction(1, 1) + ln260_hi
    check(c_fwd_hi < Fraction(726, 100), "1 + ln(520) < 7.26")
    check(c_rev_hi < Fraction(657, 100), "1 + ln(260) < 6.57")
    ratio_fwd_lo = fdiv(Fraction(320, 1) * ln2_lo, c_fwd_hi)
    check(ratio_fwd_lo > Fraction(305, 10), "universal forward upgrade > 30.5x over W1-F")
    # Desert-edge reverse upgrade on (6, 12): (320 * ln 2 * ln 72) / ((1 + ln 260) * ln 12) > 58!
    ratio_rev_lo = fdiv(Fraction(320, 1) * ln2_lo * ln72_lo, c_rev_hi * ln12_hi)
    check(ratio_rev_lo > Fraction(58, 1), "desert-edge reverse upgrade > 58x over W1-F")
    # Verify merged-width budget T_0 = ell^2 >= 64 * J * 32 * 33^J * ell at H_fwd = 11:
    # With ell = 2^{11 J} * (11 J)^2, check 64 * J * 32 * 33^J <= ell for J >= 3!
    # Notice 33^2 = 1089 < 2048 = 2^11, so 33^J < 2^{5.5 J} << 2^{11 J}!
    check(33 * 33 < ipow(2, 11), "33 < 2^{5.5} << 2^{11}")
    for J in range(3, 65):
        ell_min = ipow(2, 11 * J) * (11 * J) * (11 * J)
        check(64 * J * 32 * ipow(33, J) <= ell_min, "tightened H_fwd=11 width budget holds at s = ell")
        ef_cases += 1
    # Effective exact induction base (J = 400) + step verifying W1-F's EXACT per-profile EF bound
    # 10^5 * 576 * 24^4 * 4^J * J^16 times our exact tagged/single-base multiset count <= 2^{11 J} (fwd)
    # and <= 2^{10 J} (rev) for ALL J >= 400!
    ef_prefactor = 100000 * 576 * ipow(24, 4)
    J0_eff = 400
    lhs_fwd_400 = ef_prefactor * ipow(J0_eff, 16) * ipow(4, J0_eff) * ipow(354, J0_eff)
    rhs_fwd_400 = ipow(2, 11 * J0_eff)
    check(lhs_fwd_400 <= rhs_fwd_400, "effective EF forward bound <= 2^{11 J} at base J = 400")
    lhs_rev_400 = ef_prefactor * ipow(J0_eff, 16) * ipow(4, J0_eff) * ipow(177, J0_eff)
    rhs_rev_400 = ipow(2, 10 * J0_eff)
    check(lhs_rev_400 <= rhs_rev_400, "effective EF reverse bound <= 2^{10 J} at base J = 400")
    # Induction step for all J >= 400: ((J+1)/J)^16 * 1416 <= 2048 and ((J+1)/J)^16 * 708 <= 1024
    check(ipow(J0_eff + 1, 16) * 1416 <= ipow(J0_eff, 16) * 2048, "EF forward induction step J >= 400")
    check(ipow(J0_eff + 1, 16) * 708 <= ipow(J0_eff, 16) * 1024, "EF reverse induction step J >= 400")
    ef_cases += 4

    return bridge_cases, threeway_cases, spacing_cases, ef_cases


# ---------------------------------------------------------------------------
# Audit 2 (Theorem FW-2): Ultra-Deep Rigidity, Reverse Valuation Ladder,
# Deep-Trough Sharpness Witness x_deep, and Simultaneous Terminal-Burst
# Witness x_term (with 5-Digit Circle-Avoiding Pigeonhole Selector)
# ---------------------------------------------------------------------------

def run_audit_2():
    # 1. Ultra-deep trough telescoping rigidity (FW-2B):
    #    (a) Exhaustive 1024 subsets of [1, 10] for K = 1..6
    rigidity_cases = 0
    for mask in range(1 << 10):
        ks = [k for k in range(1, 11) if (mask & (1 << (k - 1))) != 0]
        for K in range(1, 7):
            v = volume_V_1idx(ks, K)
            if v < K:
                check((not ks) or ks[-1] == v, "ultra-deep telescoping: V_K < K => k_r == V_K < K")
        rigidity_cases += 1

    #    (b) Exact binary and base-6 orbits verifying ultra-deep rigidity & threshold sharpness,
    #        plus unbuffered cutoff counterexample showing why FW-2B needs N * d^{-K-2} >= K!
    for N_u, K_u in ((256, 4), (512, 4), (1024, 5)):
        check(N_u >= K_u * ipow(2, K_u + 2) and K_u <= N_u // 2, "ultra-deep cap domain (d=2)")
        # Witness strictly below threshold: x = 2^{-3} (last change at k = 3 < K_u)
        x_below = Fraction(1, 8)
        G_below = exact_gap_fast(2, x_below, N_u)
        ks_below = marks_1idx(digits_fast(x_below, 2, N_u + 1))
        check(G_below < Fraction(K_u, 1), "x = 2^{-3} is ultra-deep (G < K)")
        check(all(Fraction(k, 1) <= G_below for k in ks_below), "ultra-deep forces every change k <= G < K")
        # Threshold sharpness: add a single terminal spike 2^{-(N_u - 1)}!
        # Must immediately break ultra-deep regime: G >= K_u!
        x_spike = Fraction(1, 8) + Fraction(1, ipow(2, N_u - 1))
        G_spike = exact_gap_fast(2, x_spike, N_u)
        check(G_spike >= Fraction(K_u, 1), "single terminal spike breaks ultra-deep G < K")
        rigidity_cases += 2
    # Exact base-6 threshold pair: N_6 = 2592, K_6 = 2 => 2592 * 6^{-4} = 2 >= K_6!
    N_u6, K_u6 = 2592, 2
    check(N_u6 >= K_u6 * ipow(6, K_u6 + 2) and K_u6 <= N_u6 // 2, "ultra-deep cap domain (d=6)")
    x6_below = Fraction(1, 6)
    G6_below = exact_gap_fast(6, x6_below, N_u6)
    ks6_below = marks_1idx(digits_fast(x6_below, 6, N_u6 + 1))
    check(G6_below < Fraction(K_u6, 1) and all(Fraction(k, 1) <= G6_below for k in ks6_below), "base-6 ultra-deep rigidity")
    x6_spike = Fraction(1, 6) + Fraction(1, ipow(6, N_u6 - 1))
    G6_spike = exact_gap_fast(6, x6_spike, N_u6)
    check(G6_spike >= Fraction(K_u6, 1), "base-6 single terminal spike breaks ultra-deep G < K")
    rigidity_cases += 2
    # Unbuffered cutoff counterexample (N = 12^2 = 144, x = 12^{-144}):
    # G_12(144; x) < 2 == log_12(144) despite terminal changes at k = 143, 144!
    N_unbuf = 144
    x_unbuf = Fraction(1, ipow(12, N_unbuf))
    G12_unbuf = exact_gap_fast(12, x_unbuf, N_unbuf)
    ks12_unbuf = marks_1idx(digits_fast(x_unbuf, 12, N_unbuf + 1))
    check(G12_unbuf < Fraction(2, 1) and 143 in ks12_unbuf and 144 in ks12_unbuf, "unbuffered G_12 < log_12 N allows terminal changes")
    rigidity_cases += 1

    # 2. Exact ordinary-digit reverse valuation ladder on (6, 12) equal cuts (FW-2C Step 3)
    ladder_cases = 0
    ln2_l, ln2_h = log_int_bracket(2)
    ln3_l, ln3_h = log_int_bracket(3)
    ln6_l, ln6_h = ln2_l + ln3_l, ln2_h + ln3_h
    ln12_l, ln12_h = 2 * ln2_l + ln3_l, 2 * ln2_h + ln3_h
    w6_3_lo = fdiv(ln3_l, ln6_h)        # > 1/2
    w12_2_lo = fdiv(2 * ln2_l, ln12_h)  # > 1/2
    check(w6_3_lo > Fraction(3, 5) and w12_2_lo > Fraction(5, 9), "sharp prime weights w_6(3) > 3/5, w_12(2) > 5/9")

    # Test three canonical equal-cut families for (6, 12):
    #   (i) x = 12^{-m} -> base 6 wins (n = 2m, v_3(r_6) = m = n/2)
    #  (ii) x = 6^{-n}  -> base 12 wins (m = n, v_2(r_12) = n = e*(n/2))
    # (iii) x = 2^{-h}  -> base 6 wins (n = h, v_3(r_6) = h)
    equal_cut_specs = []
    for m_val in (24, 48, 72):
        equal_cut_specs.append((Fraction(1, ipow(12, m_val)), 6, 3, 2 * m_val, m_val))
        equal_cut_specs.append((Fraction(1, ipow(6, m_val)), 12, 2, m_val, m_val))
        equal_cut_specs.append((Fraction(1, ipow(2, m_val)), 6, 3, m_val, m_val))

    for x_eq, d_win, p_win, n_exp, v_min in equal_cut_specs:
        n_cut, r_cut, cut_val = prefix_cut(x_eq, d_win, n_exp + 4)
        check(n_cut == n_exp and cut_val == x_eq, "true equal-cut depth")
        e_p = vp(d_win, p_win)
        val_p = vp(r_cut, p_win)
        check(val_p >= v_min and r_cut % d_win != 0, "equal-cut valuation & non-divisibility")
        word = digits_fast(x_eq, d_win, n_cut + 1)
        rev = word[:n_cut][::-1]
        coeff = [word[n_cut] - rev[0]] + [rev[j - 1] - rev[j] for j in range(1, n_cut)]
        # Verify signed numerator identity (F (9))
        acc = rev[-1]
        for a in reversed(coeff):
            acc = acc * d_win + a
        check(acc == r_cut, "ordinary-digit signed numerator identity")
        # Check every reverse window (J, H] with p^{e*(H+1)} >= d^{J+1} and e*(H+1) <= val_p!
        w_lo = w6_3_lo if d_win == 6 else w12_2_lo
        for J_w in (1, 2, 4, 8, 12, 16):
            # Pick smallest H such that p^{e*(H+1)} >= d^{J_w + 1}
            H_w = f_ceil(fdiv(Fraction(J_w + 1, 1), w_lo)) - 1
            while ipow(p_win, e_p * (H_w + 1)) < ipow(d_win, J_w + 1):
                H_w += 1
            if e_p * (H_w + 1) > val_p or H_w >= n_cut:
                continue
            # Truncated reverse sum through J_w: |z| < d^{J_w + 1} <= p^{e*(H_w + 1)} and z != 0!
            z_j = sum(coeff[j] * ipow(d_win, j) for j in range(J_w + 1))
            check(z_j != 0 and z_j % d_win != 0 and f_abs(Fraction(z_j, 1)) < ipow(d_win, J_w + 1), "reverse z_J bound")
            # Therefore coeff[j] CANNOT vanish for all j in (J_w, H_w]!
            hits_in_win = [j for j in range(J_w + 1, H_w + 1) if coeff[j] != 0]
            check(len(hits_in_win) >= 1, "ordinary-digit reverse valuation ladder forces change in (J, H]")
            for j_hit in hits_in_win:
                k_orig = n_cut - j_hit
                check(word[k_orig - 1] != word[k_orig], "reflected hit is genuine ordinary digit change")
            ladder_cases += 1

    # 3. Explicit (6, 12) Deep-Trough Sharpness Witness x_deep (FW-2D Construction A)
    #    Two-stage exact witness + simulated Stage 3 tail:
    #    m_1 = 6, N_2 = 160, m_2 = floor((160 - 4) * ln 6 / ln 12) = 112, m_3 = 500
    deep_cases = 0
    m1_d = 6
    N2_d = 160
    # Compute exact integer m2_d = max m with 12^m <= 6^{156}
    m2_d = floor_log_int(ipow(6, N2_d - 4), 12)
    check(m2_d == 112, "exact m_2 = floor(156 * ln 6 / ln 12) = 112")
    check(ipow(12, m2_d) <= ipow(6, N2_d - 4) < ipow(12, m2_d + 1), "m_2 bracket")
    x_deep = Fraction(1, ipow(12, m1_d)) + Fraction(1, ipow(12, m2_d)) + Fraction(1, ipow(12, 500))
    digs6_d = digits_fast(x_deep, 6, N2_d + 1)
    digs12_d = digits_fast(x_deep, 12, N2_d + 1)
    # Base 12: desert of ALL zeros on 1-indexed [m1_d+1 .. m2_d-1] (0-indexed [6..110]), digit 1 at 111 (1-indexed 112), zeros [112..159]
    check(all(digs12_d[i] == 0 for i in range(m1_d, m2_d - 1)), "x_deep base-12 desert [6, 111)")
    check(digs12_d[m2_d - 1] == 1, "x_deep base-12 spike right at m_2 = 112 ~ (ln 6 / ln 12) * N_2")
    check(all(digs12_d[i] == 0 for i in range(m2_d, N2_d)), "x_deep base-12 quiet post-spike")
    # Base 6: desert of ALL zeros on 0-indexed [2*m1_d .. N2_d - 6) = [12..153], terminal change inside [154..159]!
    check(all(digs6_d[i] == 0 for i in range(2 * m1_d, N2_d - 6)), "x_deep base-6 desert [12, 154)")
    term_ch_6 = [k for k in marks_1idx(digs6_d) if k >= N2_d - 6]
    check(len(term_ch_6) >= 1, "x_deep has guaranteed base-6 terminal change at N_2 - O(1)")
    # Exact discrepancy gaps at N_2 = 160 satisfy O(log N) deep-trough bounds
    G6_d = exact_gap_fast(6, x_deep, N2_d)
    G12_d = exact_gap_fast(12, x_deep, N2_d)
    K6_d = floor_log_int(N2_d, 6) + 1   # ceil(log_6 160) = 3
    K12_d = floor_log_int(N2_d, 12) + 1 # ceil(log_12 160) = 3
    check(G6_d <= Fraction(1 + 2 * m1_d + K6_d + 6, 1), "x_deep G_6(160) <= O(log N)")
    check(G12_d <= Fraction(1 + m1_d + 2 * K12_d + 1, 1), "x_deep G_12(160) <= O(log N)")
    # Exact cut equality across the desert at base-6 depth 100 vs base-12 depth 72 -> winning desert left edge n_tilde = 12!
    n6_d, r6_d, cut6_d = prefix_cut(x_deep, 6, 100)
    n12_d, r12_d, cut12_d = prefix_cut(x_deep, 12, 72)
    check(cut6_d == cut12_d == Fraction(1, ipow(12, m1_d)), "x_deep exact desert cut equality")
    check(n6_d == 2 * m1_d and n12_d == m1_d and ipow(6, n6_d) > ipow(12, n12_d), "x_deep base-6 desert left edge wins")
    check(vp(r6_d, 3) == m1_d, "x_deep winning left-edge 3-valuation == m_1")
    deep_cases += 6

    # Concrete FW-2A mid-scale vs trough contrast on (6, 12) at N = 160:
    # Planting a single base-12 spike 12^{-m_mid} at m_mid = 36 (mid-scale < 0.721 * 160) expands linearly
    # in base 6 across [50, 72], forcing much larger G_6(160) than x_deep's terminal spike at m_2 = 112!
    x_mid_160 = Fraction(1, ipow(12, m1_d)) + Fraction(1, ipow(12, 36))
    G6_mid = exact_gap_fast(6, x_mid_160, N2_d)
    G12_mid = exact_gap_fast(12, x_mid_160, N2_d)
    check(G6_mid > G6_d and G6_mid > Fraction(25, 1), "mid-scale spike 12^{-36} breaks (6,12) trough in base 6")
    check(G12_mid < Fraction(20, 1), "mid-scale spike 12^{-36} stays tiny in base 12 alone (two-base synergy!)")
    deep_cases += 2

    # 4. Explicit (6, 12) Simultaneous Multi-Change Terminal-Burst Witness x_term (FW-2D Construction B)
    #    First verify the wrap-around geometry of C_5 = union_{a=0..5} I_a on the circle T,
    #    AND test an IN-DOMAIN negative fixture for the weaker abstract-arc bracket delta in (2*6^{-5}, 24*6^{-5}]!
    term_cases = 0
    eps5 = Fraction(1, ipow(6, 5))  # 1/7776
    I_arcs = [(Fraction(a, 5) * (Fraction(1, 1) - eps5), Fraction(a, 5) * (Fraction(1, 1) - eps5) + eps5) for a in range(6)]
    # Check I_5 right endpoint == 1 (adjacent to I_0 = [0, eps5) on circle!)
    check(I_arcs[0][0] == Fraction(0, 1) and I_arcs[5][1] == Fraction(1, 1), "I_5 and I_0 touch at 0 == 1 on circle")
    # In-domain abstract-arc negative fixture for naive bracket (2*eps5, 24*eps5] with tail = 0.01 * eps5:
    # delta_naive = 2.004 * eps5 lies STRICTLY inside (2*eps5, 24*eps5], yet at y0 = 1 - 1.007 * eps5:
    #   A_0 = [1 - 1.007*eps5, 1 - 0.997*eps5] hits I_5 = [1 - eps5, 1), AND
    #   A_1 = [0.997*eps5, 1.007*eps5] (mod 1) hits I_0 = [0, eps5)!
    y0_neg = Fraction(1, 1) - Fraction(1007, 1000) * eps5
    tail_neg = Fraction(1, 100) * eps5
    delta_naive = Fraction(2004, 1000) * eps5
    check(Fraction(2, 1) * eps5 < delta_naive <= Fraction(24, 1) * eps5, "naive delta_naive strictly inside (2*eps5, 24*eps5]")
    check(y0_neg + tail_neg > I_arcs[5][0] and y0_neg < I_arcs[5][1], "in-domain abstract-arc fixture: c=0 hits I_5")
    z1_neg = f_fract(y0_neg + delta_naive)
    check(I_arcs[0][0] <= z1_neg < I_arcs[0][1], "in-domain abstract-arc fixture: c=1 simultaneously hits I_0!")
    # Exact component gap is (1 - eps5)/5 - eps5 = 1554 * eps5; repaired span 36.01*eps5 << 1554*eps5,
    # and repaired gap > 2.99*eps5 > 2*eps5 = len(I_5 U I_0)!
    min_comp_gap = I_arcs[1][0] - I_arcs[0][1]
    check(min_comp_gap == Fraction(1554, 1) * eps5, "exact inter-component gap == 1554 * 6^{-5}")
    check(Fraction(3601, 100) * eps5 < min_comp_gap, "repaired span < inter-component gap")
    check(Fraction(299, 100) * eps5 > Fraction(2, 1) * eps5, "repaired gap > wrap-around arc length 2*eps5")
    term_cases += 2

    # Concrete finite-horizon surrogate Stage construction at N_t = 480, R_t = 8 blocks of length 6
    # in [432, 480) (L_t = 48), initial cluster 2^{-4}, macroscopic base-12 bursts strictly inside
    # (3*N_t/4, N_t - 2*L_t) = (360, 384), EXACTLY R_t = 8 terminal base-12 spikes at the paper's
    # shifted placement N_t - L_t + 2 + 2*t (434, 436, ..., 448), and Stage j+1 at 12^{-900}!
    N_t = 480
    R_t = 8
    L_t = 6 * R_t  # 48
    S_cur = Fraction(1, 16)  # initial cluster 2^{-4}
    m_list = []
    c_list = []
    p_list = [N_t - L_t + 6 * t for t in range(R_t)]  # 1-indexed: 432, 438, ..., 474
    for p_t in p_list:
        # Unique integer m_t with 3 * 12^{m_t} < 6^{p_t + 4} <= 36 * 12^{m_t}
        lhs_pow = ipow(6, p_t + 4)
        m_t = floor_log_int((lhs_pow - 1) // 3, 12)
        check(3 * ipow(12, m_t) < lhs_pow <= 36 * ipow(12, m_t), "exact unique m_t bracket")
        m_list.append(m_t)
    # Check strict monotonicity with gap >= 4 (zero base-12 carries!) and separation from (3/4)*N_t = 360:
    check(m_list[0] > 4 and m_list[-1] < (3 * N_t) // 4, "Component 1 m_t strictly inside (4, 3*N_t/4)")
    for i in range(1, R_t):
        check(m_list[i] - m_list[i - 1] >= 4, "m_t strictly increasing with gap >= 4")

    # Component 2: macroscopic bursts strictly inside (360, 384) = (3*N_t/4, N_t - 2*L_t)
    # PLUS EXACTLY R_t = 8 terminal base-12 spikes at N_t - L_t + 2 + 2*t (434..448)!
    macro_exps = [364, 366, 368, 376, 378, 380]
    check(all((3 * N_t) // 4 < e < N_t - 2 * L_t for e in macro_exps), "macroscopic bursts strictly inside (3N/4, N - 2L)")
    term_exps = [N_t - L_t + 2 + 2 * t for t in range(R_t)]
    check(len(term_exps) == R_t and term_exps[0] == N_t - L_t + 2 and term_exps[-1] < N_t, "exact R_t shifted terminal spikes")
    comp2_exps = macro_exps + term_exps
    comp2_val = sum((Fraction(1, ipow(12, e)) for e in comp2_exps), Fraction(0, 1))
    stage_next_val = Fraction(1, ipow(12, 900))
    # Verify total future tail bound < (1/100) * eps5 at EVERY block t = 0..R_t-1!
    for t in range(R_t):
        rem_comp1 = sum((Fraction(1, ipow(12, m_list[u])) for u in range(t + 1, R_t)), Fraction(0, 1))
        scaled_tail = ipow(6, p_list[t] - 1) * (rem_comp1 + comp2_val + stage_next_val)
        check(scaled_tail < Fraction(1, 100) * eps5, "exact future tail < (1/100) * 6^{-5}")

    # Run the exact 5-digit circle-avoiding pigeonhole selector for c_t in {0, 1}!
    tail_cap = Fraction(1, 100) * eps5
    def hits_C5(lo_pt, hi_pt):
        # Check if circular arc [lo_pt, hi_pt] (length < 1/10) intersects any I_a = [a_lo, a_hi)
        l0 = f_fract(lo_pt)
        span = hi_pt - lo_pt
        # Split wrap-around if l0 + span >= 1
        segs = [(l0, l0 + span)] if (l0 + span < Fraction(1, 1)) else [(l0, Fraction(1, 1)), (Fraction(0, 1), l0 + span - Fraction(1, 1))]
        for s_lo, s_hi in segs:
            for a_lo, a_hi in I_arcs:
                if s_lo < a_hi and s_hi >= a_lo:
                    return True
        return False

    for t in range(R_t):
        y0 = f_fract(ipow(6, p_list[t] - 1) * S_cur)
        delta_t = Fraction(ipow(6, p_list[t] - 1), ipow(12, m_list[t]))
        check(Fraction(3, 1) * eps5 < delta_t <= Fraction(36, 1) * eps5, "exact delta_t in (3*6^{-5}, 36*6^{-5}]")
        bad0 = hits_C5(y0, y0 + tail_cap)
        bad1 = hits_C5(y0 + delta_t, y0 + delta_t + tail_cap)
        check(not (bad0 and bad1), "pigeonhole selector guarantees at least one safe c_t in {0, 1}")
        c_t = 0 if (not bad0) else 1
        c_list.append(c_t)
        if c_t == 1:
            S_cur = S_cur + Fraction(1, ipow(12, m_list[t]))

    x_term = S_cur + comp2_val + stage_next_val
    digs6_t = digits_fast(x_term, 6, N_t + 1)
    digs12_t = digits_fast(x_term, 12, N_t + 1)
    # Verify base-6 desert [4, N_t - L_t - 2) = [4, 430) is 100% ALL ZEROS (zero leakage from Component 2!)
    check(all(digs6_t[i] == 0 for i in range(4, N_t - L_t - 2)), "x_term base-6 desert [4, 430) is all zeros")
    # Verify EVERY SINGLE ONE of the R_t = 8 disjoint 6-digit blocks in [432, 480) has >= 1 ordinary base-6 digit change
    # inside [p_t, p_t + 4) (1-indexed):
    b6_term_changes = 0
    for p_t in p_list:
        # 1-indexed digits a_{p_t}..a_{p_t+4} are 0-indexed digs6_t[p_t-1 .. p_t+3]; changes are k in [p_t, p_t+4)
        blk = digs6_t[p_t - 1:p_t + 4]
        ch_in_blk = sum(1 for i in range(4) if blk[i] != blk[i + 1])
        check(ch_in_blk >= 1, "every terminal 6-digit block has >= 1 ordinary base-6 digit change in [p_t, p_t+4)")
        b6_term_changes += ch_in_blk
    check(b6_term_changes >= R_t, "total base-6 terminal changes >= R_t = 8 inside [432, 480)")
    # Verify base-12 desert [4, m_list[0]-2) is 100% ALL ZEROS, exact 2*R_t = 16 terminal changes inside [432, 480)
    # in BOTH 1-indexed and 0-indexed coordinates, plus 12 macroscopic changes in (360, 384)!
    check(all(digs12_t[i] == 0 for i in range(4, m_list[0] - 2)), "x_term base-12 desert is all zeros")
    ks12_t = marks_1idx(digs12_t)
    b12_term_1idx = [k for k in ks12_t if N_t - L_t <= k < N_t]
    b12_term_0idx = [k - 1 for k in ks12_t if N_t - L_t <= (k - 1) < N_t]
    b12_macro_1idx = [k for k in ks12_t if (3 * N_t) // 4 < k < N_t - 2 * L_t]
    check(len(b12_term_1idx) == 2 * R_t, "x_term base-12 has exact 2*R_t = 16 1-indexed terminal changes in [432, 480)")
    check(len(b12_term_0idx) == 2 * R_t, "x_term base-12 has exact 2*R_t = 16 0-indexed terminal changes in [432, 480)")
    check(len(b12_macro_1idx) == 12, "x_term base-12 has exact 12 macroscopic burst changes in (360, 384)")
    # Negative control for the unshifted placement N_t - L_t + 2*t (starting at 432):
    # first spike's incoming 1-indexed change sits at 431 < 432, leaving only 2*R_t - 1 = 15 inside [432, 480)!
    unshifted_exps = macro_exps + [N_t - L_t + 2 * t for t in range(R_t)]
    x_unshifted = S_cur + sum((Fraction(1, ipow(12, e)) for e in unshifted_exps), Fraction(0, 1)) + stage_next_val
    ks12_unshifted = marks_1idx(digits_fast(x_unshifted, 12, N_t + 1))
    b12_unshifted_in = [k for k in ks12_unshifted if N_t - L_t <= k < N_t]
    check(len(b12_unshifted_in) == 2 * R_t - 1 and (N_t - L_t - 1) in ks12_unshifted, "unshifted placement misses 1 incoming change (2R-1 inside)")
    # Exact discrepancy gaps at N_t = 480 obey the shallow-trough upper bounds!
    G6_t = exact_gap_fast(6, x_term, N_t)
    G12_t = exact_gap_fast(12, x_term, N_t)
    K6_t = floor_log_int(N_t, 6) + 1   # ceil(log_6 480) = 4
    K12_t = floor_log_int(N_t, 12) + 1 # ceil(log_12 480) = 3
    check(G6_t <= Fraction(1 + 4 + K6_t + L_t + 2, 1), "x_term exact G_6(480) <= 1 + h0 + K_6 + L + 2")
    # Base-12 upper bound via V_{480}(H_12; K12_t) + N_t * 12^{-K12_t}
    H12_nz = [i for i in range(N_t) if digs12_t[i] != 0]
    check(G12_t <= fdiv(Fraction(N_t, 1), ipow(12, K12_t)) + Fraction(volume_V_0idx(H12_nz, K12_t), 1), "x_term exact G_12(480) <= upper_Phi_bar")
    check(G6_t < Fraction(60, 1) and G12_t < Fraction(60, 1), "x_term G_6(480) and G_12(480) both stay small")
    term_cases += 11

    return rigidity_cases, ladder_cases, deep_cases, term_cases


# ---------------------------------------------------------------------------
# Audit 3 (Theorem FW-3): Zero-External-Input Diophantine Transfer,
# Optimized Evertse-Ferretti Split, and Stretched-Exponential Countermodel
# ---------------------------------------------------------------------------

def run_audit_3():
    dioph_cases = 0
    ln2 = log_int_bracket(2)
    ln3 = log_int_bracket(3)
    ln6 = iv_add(ln2, ln3)
    ln12 = iv_add(iv_mul_pos((Fraction(2, 1), Fraction(2, 1)), ln2), ln3)
    ln72 = iv_add(ln6, ln12)
    ln520 = log_int_bracket(520)
    ln260 = log_int_bracket(260)

    # 1. Exact rational brackets for C_fwd(6,12) and C_rev(6,12) in Theorem FW-3A!
    #    C_fwd = (ln 6 + ln 12) * ln 2 = ln 72 * ln 2
    C_fwd = iv_mul_pos(ln72, ln2)
    #    r6  = w_6(3)^{-1}  = ln 6 / ln 3
    #    r12 = w_12(2)^{-1} = ln 12 / (2 ln 2)
    r6_iv = iv_div_pos(ln6, ln3)
    r12_iv = iv_div_pos(ln12, iv_mul_pos((Fraction(2, 1), Fraction(2, 1)), ln2))
    check(Fraction(1, 1) < r6_iv[0] and r6_iv[1] < Fraction(2, 1), "1 < w_6(3)^{-1} < 2")
    check(Fraction(1, 1) < r12_iv[0] and r12_iv[1] < Fraction(2, 1), "1 < w_12(2)^{-1} < 2")
    ln_r6 = (log_frac_bracket(r6_iv[0])[0], log_frac_bracket(r6_iv[1])[1])
    ln_r12 = (log_frac_bracket(r12_iv[0])[0], log_frac_bracket(r12_iv[1])[1])
    term6 = iv_mul_pos(ln6, ln_r6)
    term12 = iv_mul_pos(ln12, ln_r12)
    check(term6[1] < term12[0], "base-12 reverse cost strictly dominates base-6 reverse cost")
    C_rev = term12
    # Certify zero-external-input nu = 1 constant c_elem(6,12; 1) = 1 / (C_fwd + C_rev) in (0.226, 0.227)!
    denom_1 = iv_add(C_fwd, C_rev)
    c_elem_1 = iv_div_pos((Fraction(1, 1), Fraction(1, 1)), denom_1)
    check(Fraction(226, 1000) < c_elem_1[0] and c_elem_1[1] < Fraction(227, 1000), "c_elem(6,12;1) in (0.226, 0.227)")
    # Verify simplified bound 1 / ((ln 72 + nu * ln 12) * ln 2) < 1 / (C_fwd + nu * C_rev) and optimal split balance
    for nu in (1, 2, 3, 5, 10):
        nu_iv = (Fraction(nu, 1), Fraction(nu, 1))
        den_nu = iv_add(C_fwd, iv_mul_pos(nu_iv, C_rev))
        simple_den = iv_mul_pos(iv_add(ln72, iv_mul_pos(nu_iv, ln12)), ln2)
        check(den_nu[1] < simple_den[0], "exact C_rev strictly beats log 2 simplification")
        # Exact optimal alpha* balance identity (symbolic rational check on midpoint proxies)
        cf_p = fdiv(C_fwd[0] + C_fwd[1], 2)
        cr_p = fdiv(C_rev[0] + C_rev[1], 2)
        alpha_star = fdiv(Fraction(nu, 1) * cr_p, cf_p + Fraction(nu, 1) * cr_p)
        check(Fraction(0, 1) < alpha_star < Fraction(1, 1), "alpha* in (0, 1)")
        check(fdiv(Fraction(1, 1) - alpha_star, cf_p) == fdiv(alpha_star, Fraction(nu, 1) * cr_p), "exact Case 1 == Case 2 balance")
        check(fdiv(Fraction(1, 1) - alpha_star, cf_p) == fdiv(Fraction(1, 1), cf_p + Fraction(nu, 1) * cr_p), "exact balanced constant")
        dioph_cases += 1

    # Also verify FW-3A prime-power & mixed-pair universality on (2, 3), (4, 6), and (6, 10):
    # - (2, 3): both prime powers => w^*(2,3) = w^*(3,2) = 1 => C_rev = 0 => 1 / (ln 6 * ln 2) > 0.805!
    c_23 = iv_div_pos((Fraction(1, 1), Fraction(1, 1)), iv_mul_pos(ln6, ln2))
    check(c_23[0] > Fraction(805, 1000), "FW-3A (2,3) prime-power specialization > 0.805")
    # - (4, 6): 4 = 2^2 is prime power (w^*(4,6) = 1 -> term 0), 6 has w^*(6,4) = w_6(3) => C_rev = term6!
    ln4 = iv_mul_pos((Fraction(2, 1), Fraction(2, 1)), ln2)
    ln24 = iv_add(ln4, ln6)
    c_46_1 = iv_div_pos((Fraction(1, 1), Fraction(1, 1)), iv_add(iv_mul_pos(ln24, ln2), term6))
    check(Fraction(324, 1000) < c_46_1[0] and c_46_1[1] < Fraction(326, 1000), "FW-3A (4,6) nu=1 constant in (0.324, 0.326)")
    # - (6, 10): shared prime 2, unequal supports (3 vs 5); w^*(6,10) = w_6(3), w^*(10,6) = w_10(5) = ln 5 / ln 10 > 1/2!
    ln5 = log_int_bracket(5)
    ln10 = iv_add(ln2, ln5)
    r10_iv = iv_div_pos(ln10, ln5)
    check(Fraction(1, 1) < r10_iv[0] and r10_iv[1] < Fraction(2, 1), "1 < w_10(5)^{-1} < 2")
    ln_r10 = (log_frac_bracket(r10_iv[0])[0], log_frac_bracket(r10_iv[1])[1])
    term10 = iv_mul_pos(ln10, ln_r10)
    check(term10[1] < term6[0], "base-6 reverse cost dominates base-10 in (6, 10)")
    c_610_1 = iv_div_pos((Fraction(1, 1), Fraction(1, 1)), iv_add(iv_mul_pos(iv_add(ln6, ln10), ln2), term6))
    check(Fraction(269, 1000) < c_610_1[0] and c_610_1[1] < Fraction(270, 1000), "FW-3A (6,10) nu=1 constant in (0.269, 0.270)")
    dioph_cases += 3

    # 2. Evertse-Ferretti upgraded conditional constant (FW-3B) vs W1-F §7!
    K_fwd = iv_mul_pos(iv_add((Fraction(1, 1), Fraction(1, 1)), ln520), iv_mul_pos(ln6, ln72))
    K_rev = iv_mul_pos(iv_add((Fraction(1, 1), Fraction(1, 1)), ln260), iv_mul_pos(ln6, ln12))
    c_ef_1 = iv_div_pos((Fraction(1, 1), Fraction(1, 1)), iv_add(K_fwd, K_rev))
    check(Fraction(117, 10000) < c_ef_1[0] and c_ef_1[1] < Fraction(119, 10000), "c_EF(6,12;1) in (0.0117, 0.0119)")
    # Compare against W1-F §7's conditional constant at nu = 1: 1 / (640 * ln 2 * ln 6 * ln 72)
    K_old = iv_mul_pos((Fraction(640, 1), Fraction(640, 1)), iv_mul_pos(ln2, iv_mul_pos(ln6, ln72)))
    ratio_ef_1 = iv_div_pos(K_old, iv_add(K_fwd, K_rev))
    check(ratio_ef_1[0] > Fraction(40, 1), "FW-3B conditional nu=1 constant > 40x sharper than W1-F s7")
    # And for large nu = 10: compare K_old_10 = 10 * K_old against K_fwd + 10 * K_rev
    K_old_10 = iv_mul_pos((Fraction(10, 1), Fraction(10, 1)), K_old)
    ratio_ef_10 = iv_div_pos(K_old_10, iv_add(K_fwd, iv_mul_pos((Fraction(10, 1), Fraction(10, 1)), K_rev)))
    check(ratio_ef_10[0] > Fraction(97, 1), "FW-3B conditional nu=10 constant > 97x sharper than W1-F s7")
    dioph_cases += 3

    # 3. Stretched-exponential regime (FW-3C):
    #    (a) Verify 2 * ln 2 > 1 (so (h_j / 2)^beta < (ln q)^beta whenever q >= 2^{h_j})
    check(Fraction(2, 1) * ln2[0] > Fraction(138, 100) and Fraction(138, 100) > Fraction(1, 1), "2 ln 2 > 1.38 > 1")
    #    (b) Concrete 3-stage dyadic model S_3 = 2^{-4} + 2^{-16} + 2^{-256} (h1=4, h2=16, h3=256, N2=32):
    #        Verify BOTH trough bound G_6(32), G_12(32) <= h_2 + 1 = 17 AND ALL THREE denominator domains:
    #        (i) Subcase 1 at j=1: 4 <= q <= 64 (2^{h1} <= 4q and 16 q^2 <= 2^{h2}),
    #       (ii) Genuine Subcase 2 at j=1: ALL 16,319 denominators 65 <= q <= 16383
    #            (2^{h2} < 16 q^2 and 4q < 2^{h2}, verifying |S_3 - u/q| > 1/(32 q^3) for all u in Z),
    #      (iii) Subcase 1 transition at j=2: 2^{h2} <= 4q and 16 q^2 <= 2^{h3}.
    h1, h2, h3 = 4, 16, 256
    pow_h1 = ipow(2, h1)
    pow_h2 = ipow(2, h2)
    pow_h3 = ipow(2, h3)
    S1 = Fraction(1, pow_h1)
    S2 = S1 + Fraction(1, pow_h2)
    S3 = S2 + Fraction(1, pow_h3)
    N_s = h3 // 8  # 32
    G6_s = exact_gap_fast(6, S3, N_s)
    G12_s = exact_gap_fast(12, S3, N_s)
    check(G6_s <= Fraction(h2 + 1, 1) and G12_s <= Fraction(h2 + 1, 1), "dyadic stretched trough G_6, G_12 <= h_2 + 1")

    # (i) Subcase 1 at j=1: all 61 denominators q in [4, 64]
    sub1_j1_checks = 0
    for q_den in range(4, 65):
        check(pow_h1 <= 4 * q_den and 16 * q_den * q_den <= pow_h2, "Subcase 1 (j=1) domain")
        u_near = f_floor(S3 * q_den + Fraction(1, 2))
        for u_try in (u_near - 1, u_near, u_near + 1):
            if u_try < 0 or u_try > q_den:
                continue
            cand = Fraction(u_try, q_den)
            diff = f_abs(S3 - cand)
            if cand == S1:
                check(diff > Fraction(1, pow_h2), "Subcase 1 (j=1) exact hit S1 => diff > 2^{-h2}")
            else:
                check(diff >= Fraction(1, 8 * q_den * q_den), "Subcase 1 (j=1) miss S1 => diff >= 1/(8 q^2)")
            sub1_j1_checks += 1

    # (ii) Genuine Subcase 2 at j=1: EXHAUSTIVE exact nearest-integer check over ALL 16,319 denominators
    #      65 <= q <= 16383 (2^{16} < 16 q^2 and 4 q < 2^{16})!
    #      Because S_3 = A_3 / 2^{256}, min_{u in Z} |S_3 - u/q| = d_int / (q * 2^{256}) > 1/(32 q^3)
    #      iff 32 * q^2 * d_int > 2^{256}. Also q < 2^{16} implies u/q != S_2 for every u in Z!
    A3_num = ipow(2, h3 - h1) + ipow(2, h3 - h2) + 1
    check(S3 == Fraction(A3_num, pow_h3), "S3 exact numerator identity")
    sub2_j1_exhaust = 0
    for q_den in range(65, 16384):
        if not (pow_h2 < 16 * q_den * q_den and 4 * q_den < pow_h2 and q_den < pow_h2):
            check(False, "genuine Subcase 2 (j=1) domain violation at q=" + str(q_den))
        rem = (q_den * A3_num) % pow_h3
        d_int = rem if rem <= pow_h3 - rem else pow_h3 - rem
        if not (32 * q_den * q_den * d_int > pow_h3):
            check(False, "genuine Subcase 2 (j=1) bound failed at q=" + str(q_den))
        sub2_j1_exhaust += 1
    check(sub2_j1_exhaust == 16319, "all 16,319 genuine Subcase 2 denominators in [65, 16383] certified for all u in Z")

    # Explicit Fraction-level neighbor checks on 12 boundary & interior genuine Subcase 2 denominators:
    sub2_j1_frac = 0
    for q_den in (65, 66, 127, 128, 256, 1024, 4096, 8191, 8192, 16381, 16382, 16383):
        check(pow_h2 < 16 * q_den * q_den and 4 * q_den < pow_h2, "Subcase 2 (j=1) explicit Fraction domain")
        u_near = f_floor(S3 * q_den + Fraction(1, 2))
        for u_try in (u_near - 1, u_near, u_near + 1):
            if u_try < 0 or u_try > q_den:
                continue
            cand = Fraction(u_try, q_den)
            check(cand != S2, "Subcase 2 (j=1) equality u/q == S2 is impossible since 4q < 2^{h2}")
            diff = f_abs(S3 - cand)
            check(diff > Fraction(1, 32 * ipow(q_den, 3)), "Subcase 2 (j=1) miss S2 => diff > 1/(32 q^3)")
            sub2_j1_frac += 1

    # (iii) Subcase 1 transition at j=2 (2^{h2} <= 4q and 16 q^2 <= 2^{h3}):
    #       Tests exact hit S_2 at q = 2^{16} (diff == 2^{-h3}) and misses >= 1/(8 q^2)!
    sub1_j2_checks = 0
    for q_den in (ipow(2, 14), ipow(2, 15), ipow(2, 16) - 1, ipow(2, 16), ipow(2, 16) + 1):
        check(pow_h2 <= 4 * q_den and 16 * q_den * q_den <= pow_h3, "Subcase 1 (j=2) domain")
        u_near = f_floor(S3 * q_den + Fraction(1, 2))
        for u_try in (u_near - 1, u_near, u_near + 1):
            if u_try < 0 or u_try > q_den:
                continue
            cand = Fraction(u_try, q_den)
            diff = f_abs(S3 - cand)
            if cand == S2:
                check(diff == Fraction(1, pow_h3), "Subcase 1 (j=2) exact hit S2 => diff == 2^{-h3}")
            else:
                check(diff >= Fraction(1, 8 * q_den * q_den), "Subcase 1 (j=2) miss S2 => diff >= 1/(8 q^2)")
            sub1_j2_checks += 1
    # Verify exponent decay 1/beta - 2 < 0 for beta in {3/5, 2/3, 3/4, 4/5} and positive reverse exponent 1/beta - 1 > 0
    for beta in (Fraction(3, 5), Fraction(2, 3), Fraction(3, 4), Fraction(4, 5)):
        inv_b = fdiv(Fraction(1, 1), beta)
        check(inv_b - Fraction(2, 1) < Fraction(0, 1), "beta > 1/2 gives M_{(6,12)}(N_j) = O((log N_j)^{1/beta - 2}) -> 0")
        check(inv_b - Fraction(1, 1) > Fraction(0, 1), "beta < 1 gives positive G_max >> (log N)(log log N)")
        dioph_cases += 1

    return dioph_cases, sub1_j1_checks, sub2_j1_exhaust, sub2_j1_frac, sub1_j2_checks


def main():
    nodes, neg_rej = run_audit_0()
    if sys.argv[1:] == ["--fail"]:
        check(False, "requested CLI negative control")
    check(len(sys.argv) == 1, "unexpected CLI arguments")

    a1 = run_audit_1()
    a2 = run_audit_2()
    a3 = run_audit_3()

    lines = [
        "PHASE 63 W2-EX-MULTIBASE-FW NEON ZERO-FLOAT VERIFIER: ALL AUDITS PASSED",
        f"Audit 0 (AST): nodes={nodes} negatives_rejected={neg_rej} violations=0",
        f"Audit 1 (FW-1 Capacity/Spacing/EF): bridge={a1[0]} threeway={a1[1]} spacing={a1[2]} ef_bounds={a1[3]}",
        f"Audit 2 (FW-2 Rigidity/Ladder/Terminal): rigidity={a2[0]} ladder={a2[1]} deep={a2[2]} term={a2[3]}",
        f"Audit 3 (FW-3 Diophantine/Stretched): dioph={a3[0]} sub1_j1={a3[1]} sub2_j1_all={a3[2]} sub2_j1_frac={a3[3]} sub1_j2={a3[4]}",
        f"TOTAL_EXACT_CHECKS={CHECK_COUNT} FAILURES={FAILURE_COUNT}",
    ]
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
