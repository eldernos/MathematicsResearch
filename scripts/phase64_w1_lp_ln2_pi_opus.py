#!/usr/bin/env python3
"""Phase 64 Wave I, Team L & P-pi (Appendix C1-C2; literal ln 2 and pi).

Exact verifier.  All mathematical arithmetic uses Python integers and
fractions.Fraction; the AST self-audit below rejects floating literals, true
division, complex literals, assertions and dynamic execution.  Run as

    python -I -B scripts/phase64_w1_lp_ln2_pi_opus.py
    python -I -B -O scripts/phase64_w1_lp_ln2_pi_opus.py

Sections
  A  AST self-audit and active failure path
  B  C1 finite inequalities on exact rational orbits (even bases), including
     the group-shift bound, the exact-rounding upper bound (U), the reverse
     bound (R) and fixed-point clearance
  C  odd-base necessity: base-3 counterexample to C1 with |h| < (b-1)/2
  D  sparse witnesses: W_N / F_N trend in the o(N) regime
  E  C2 finite checks: ceiling partition, superadditivity, tail-span converse
  F  literal ln 2 (base 4) and pi (base 16): two independent anchors each,
     nearest and head-rounded increments, true-lookahead run costs, W_N
     enclosures and the unconditional comparison F_N >= (W_N - 1)/2
"""

import ast
import hashlib
import sys
from collections import deque
from fractions import Fraction as Fr

LINES = []


def emit(s):
    LINES.append(s)
    sys.stdout.write(s + "\n")


def require(cond, msg):
    if not cond:
        raise RuntimeError("check failed: " + msg)


# ---------------------------------------------------------------- A. audit
FORBIDDEN_NAMES = {"eval", "exec", "compile", "__import__", "float", "complex"}
ALLOWED_IMPORTS = {"ast", "hashlib", "sys", "fractions", "collections"}


def audit_source(src):
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            return "true division"
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            return "augmented true division"
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            return "float or complex literal"
        if isinstance(node, ast.Assert):
            return "assert"
        if isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
            return "forbidden name " + node.id
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name not in ALLOWED_IMPORTS or a.asname is not None:
                    return "import " + a.name
        if isinstance(node, ast.ImportFrom):
            if node.module not in ALLOWED_IMPORTS:
                return "import from " + str(node.module)
    return None


def section_a():
    with open(__file__, encoding="utf-8") as fh:
        src = fh.read()
    require(audit_source(src) is None, "own source audit: " + str(audit_source(src)))
    fixtures = [
        "x = 1 / 2", "x = 1.5", "x = 2j", "x = 4\nx /= 2", "assert True",
        "eval('1')", "exec('1')", "float(1)", "import os", "from math import log",
        "complex(1, 2)", "__import__('os')", "import fractions as fr",
    ]
    rejected = sum(1 for f in fixtures if audit_source(f) is not None)
    require(rejected == len(fixtures), "all negative fixtures rejected")
    active = False
    try:
        require(False, "deliberate")
    except RuntimeError:
        active = True
    require(active, "failure path active")
    emit("A audit: source clean; %d/%d negative fixtures rejected; failure path active"
         % (rejected, len(fixtures)))


# ------------------------------------------------------------ shared tools
def closed_arc_min(vals, scale):
    """Exact N(1-D) for points vals[i]/scale on the circle (vals in [0,scale)).

    Returns (C, a, length): N(1-D) = C/scale, attained by the closed arc
    starting at a/scale of length length/scale (Lean identity
    exists_minimizingClosedArc / windowDeficit_le_closedArcCost)."""
    n = len(vals)
    srt = sorted(vals)
    lifted = srt + [v + scale for v in srt]
    g = [n * lifted[t] - t * scale for t in range(2 * n)]
    best = (n * scale, 0, 0)
    dq = deque()
    for t in range(2 * n - 1):
        while dq and g[dq[-1]] >= g[t]:
            dq.pop()
        dq.append(t)
        s = t - (n - 1)
        if s >= 0:
            while dq[0] < s:
                dq.popleft()
            u = dq[0]
            c = (n - 1 + s) * scale - n * lifted[s] + g[u]
            if c < best[0]:
                best = (c, lifted[s] % scale, lifted[u] - lifted[s])
    return best


def closed_arc_brute(vals, scale):
    n = len(vals)
    best = n * scale
    for a in vals:
        for t in vals:
            ln = (t - a) % scale
            hits = sum(1 for v in vals if (v - a) % scale <= ln)
            c = (n - hits) * scale + n * ln
            if c < best:
                best = c
    return best


def runs_for(d, h):
    """run[i] = number of consecutive j >= i with d[j] == h; None if the run
    reaches the end of the computed list (unknown length)."""
    L = len(d)
    run = [None] * L
    nxt = None
    for i in range(L - 1, -1, -1):
        if d[i] != h:
            nxt = 0
        elif nxt is not None:
            nxt = nxt + 1
        run[i] = nxt
    return run


def v_count(run, N, K):
    return sum(1 for r in run[:N] if r < K)


def f_value(runs_by_h, N, b):
    """Exact F_N = inf over h and K >= 1 of V_h(N,K) + N b^{-K} (true lookahead).
    Requires every run among the first N starts to be finite and known.
    When the K -> infinity limit (V_h = N, b^{-K} -> 0) wins strictly, returns K = None."""
    best = None
    for h in sorted(runs_by_h):
        rs = runs_by_h[h][:N]
        require(all(r is not None for r in rs), "true lookahead available")
        kstop = max(rs) + 1
        hist = {}
        for r in rs:
            hist[r] = hist.get(r, 0) + 1
        below = 0
        for K in range(1, kstop + 1):
            below += hist.get(K - 1, 0)
            cost = Fr(below) + Fr(N, b ** K)
            if best is None or cost < best[0]:
                best = (cost, h, K)
        # Limiting cost as K -> infinity (since all runs in rs are finite, V_h(N, K) = N for K >= kstop)
        limit_cost = Fr(N)
        if best is None or limit_cost < best[0]:
            best = (limit_cost, h, None)
    return best


def h_range(b):
    """Integers h with |h| < (b-1)/2."""
    return [h for h in range(-b, b + 1) if 2 * abs(h) < b - 1]


def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def rational_orbit(P, q, b, L):
    """Exact orbit data of x = P/q: residues r_i, signed nearest errors E_i
    (e_i = E_i/q, |e_i| < 1/2) and increments d_i = R_{i+1} - b R_i."""
    r = P % q
    rs, Es = [], []
    for _ in range(L + 1):
        require(2 * r != q, "no rounding tie")
        rs.append(r)
        Es.append(r if 2 * r < q else r - q)
        r = (r * b) % q
    d = []
    for i in range(L):
        num = b * Es[i] - Es[i + 1]
        require(num % q == 0, "integer increment")
        d.append(num // q)
    return rs, Es, d


# ------------------------------------------------------------- B. C1 checks
def section_b():
    # (a) fixed-point clearance for every even base
    for b in range(2, 201, 2):
        hs = h_range(b)
        require(len(hs) == b - 1, "b-1 fixed-point lifts")
        clr = min(Fr(1, 2) - Fr(abs(h), b - 1) for h in hs)
        require(clr == Fr(1, 2 * (b - 1)) and clr > 0, "clearance 1/(2(b-1))")
        require(Fr(b, 2 * (b - 1)) > Fr(1, 2), "|h| = b/2 lies outside")
    emit("B1 clearance: even b in [2,200]: b-1 lifts, min clearance exactly 1/(2(b-1)) > 0 (b=2: 1/2, b=4: 1/6)")

    cases = []
    for b in (2, 4, 6, 8, 10):
        primes = [p for p in (7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73)
                  if gcd(p, b * (b - 1)) == 1]
        for q in primes[:3]:
            for P in (1, 3):
                cases.append((b, P, q, "generic"))
        # concentrated: x = h0/(b-1) + 1/(b^Lc q')
        hs = h_range(b)
        for h0 in sorted(set([hs[0], 0, hs[-1]])):
            qq = primes[0]
            Lc = 70 if b == 2 else 40
            q = (b - 1) * (b ** Lc) * qq
            P = h0 * (b ** Lc) * qq + (b - 1)
            cases.append((b, P, q, "concentrated"))
    n_ineq = n_shift = n_rev = n_brute = n_rev_tight = 0
    for (b, P, q, kind) in cases:
        Nmax = 40 if kind == "generic" else (150 if b == 2 else 100)
        rs, Es, d = rational_orbit(P, q, b, Nmax + 400)
        runs = {h: runs_for(d, h) for h in h_range(b)}
        for N in range(1, Nmax + 1):
            vals = rs[:N]
            C, a, ln = closed_arc_min(vals, q)
            if N <= 12:
                require(C == closed_arc_brute(vals, q), "fast = brute closed-arc minimum")
                n_brute += 1
            W = Fr(C, q)
            F = f_value(runs, N, b)
            for h in h_range(b):
                rs_h = runs[h][:N]
                kstop = max(rs_h) + 1
                hist = [0] * (kstop + 8)
                for r in rs_h:
                    hist[r] += 1
                below = [0] * (kstop + 8)
                for K in range(1, kstop + 8):
                    below[K] = below[K - 1] + hist[K - 1]
                for K in range(1, kstop + 2):
                    V = below[K]
                    # direct arc bound, every b: W <= V + N b^{-K} (2b-3)/(b-1)
                    require(W <= V + Fr(N * (2 * b - 3), (b ** K) * (b - 1)), "direct run-arc bound")
                    # (U)
                    if b == 2:
                        require(W <= V + Fr(N, 2 ** K), "(U) b=2")
                    else:
                        require(W <= Fr(K + 1, K) * V + 1 + Fr(N, b ** K), "(U) b>=4")
                    n_ineq += 1
                    for c in range(1, 5):
                        V2 = below[K + c] if K + c < len(below) else N
                        require(K * V2 <= (K + c) * V + c * K, "group-shift bound")
                        n_shift += 1
            # unconditional reverse comparison F >= (W-1)/2 (b >= 4), F >= W (b = 2)
            if b == 2:
                require(F[0] >= W, "F >= W, b=2")
            else:
                require(2 * F[0] >= W - 1, "F >= (W-1)/2, b>=4")
            # (R): if W < N/(2 b^2) then F <= (1 + 3/K_l) W + 3
            if N >= 2 and 2 * b * b * C < N * q:
                require(ln > 0, "positive arc length (no fixed-point orbit points)")
                cand = [h for h in h_range(b)
                        if min(((b - 1) * a - h * q) % ((b - 1) * q),
                               (h * q - (b - 1) * a) % ((b - 1) * q)) <= b * ln]
                require(len(cand) == 1, "unique fixed point near arc")
                h = cand[0]
                Kl = 0
                while 2 * (b ** (Kl + 2)) * ln < q:
                    Kl += 1
                require(Kl >= 1, "K_l >= 1")
                n_hits = 0
                for i in range(N):
                    if (rs[i] - a) % q <= ln:
                        n_hits += 1
                        require(abs((b - 1) * Es[i] - h * q) <= b * ln, "hit on the fixed lift")
                        require(runs[h][i] >= Kl, "hit starts a run of length K_l")
                M = N - n_hits
                require(v_count(runs[h], N, Kl) <= M, "V_h(N,K_l) <= M")
                require(Kl * F[0] <= (Kl + 3) * W + 3 * Kl, "(R) F <= (1+3/K_l)W + 3")
                n_rev += 1
                if F[0] <= W + 3:
                    n_rev_tight += 1
    emit("B2 C1 finite: %d rational orbits; %d (h,K) instances of (U) and direct bound; "
         "%d group-shift instances; %d brute closed-arc cross-checks" % (len(cases), n_ineq, n_shift, n_brute))
    emit("B3 C1 reverse (R) applied on %d (orbit,N) with W < N/(2b^2): all hits on one lift, "
         "V_h(N,K_l) <= M, F <= (1+3/K_l)W + 3; F <= W + 3 in %d" % (n_rev, n_rev_tight))
    require(n_rev > 0, "reverse bound exercised")
    # explicit edge cases of the group-shift bound
    d = [0, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1]
    run = runs_for(d, 0)
    for N in range(1, 17):
        for K in range(1, 8):
            for c in range(1, 6):
                if run[N - 1] is None:
                    continue
                require(K * v_count(run, N, K + c) <= (K + c) * v_count(run, N, K) + c * K, "edge shift")
    emit("B4 group-shift edge cases (empty groups, consecutive mismatches, K=1, run across N): passed")


# ------------------------------------------------- C. odd base counterexample
def base_digits_rational(digits, b, tail_q):
    """x = sum digits[k] b^{-(k+1)} + b^{-len} / tail_q, as (P, q)."""
    L = len(digits)
    P = 0
    for dg in digits:
        P = P * b + dg
    q = (b ** L) * tail_q
    P = P * tail_q + 1
    return P, q


def section_c():
    b = 3
    out = []
    for kind in ("one-sided", "alternating"):
        digits = []
        k = 0
        while len(digits) < 420:
            k += 1
            digits += [1] * (10 * 2 ** (k - 1))
            digits.append(0 if (kind == "one-sided" or k % 2) else 2)
        P, q = base_digits_rational(digits, b, 7)
        rs, Es, d = rational_orbit(P, q, b, 900)
        N = 360
        C, a, ln = closed_arc_min(rs[:N], q)
        W = Fr(C, q)
        runs_strict = {h: runs_for(d, h) for h in h_range(b)}      # h = 0 only
        runs_wide = {h: runs_for(d, h) for h in (-1, 0, 1)}
        F_strict = f_value(runs_strict, N, b)[0]
        F_wide = f_value(runs_wide, N, b)[0]
        # combined mode: good start iff the next K increments are all +1 or all -1
        # run length of constant +-1 increments
        runpm = [None] * len(d)
        nxt = None
        for i in range(len(d) - 1, -1, -1):
            if abs(d[i]) != 1:
                nxt = 0
            elif nxt is not None and i + 1 < len(d) and d[i + 1] == d[i]:
                nxt = nxt + 1
            elif nxt is not None:
                nxt = 1
            runpm[i] = nxt
        F_pm = f_value({"pm": runpm}, N, b)[0]
        require(W * 8 < N, "concentrated orbit: W < N/8")
        require(F_strict * 2 > N, "F with |h| < 1 exceeds N/2")
        out.append((kind, W, F_strict, F_wide, F_pm))
    one, alt = out
    require(one[3] * 2 < one[2], "one-sided: widening h to +-1 repairs")
    require(alt[3] * 4 > N_ODD * 1, "alternating: widening h does not repair")
    require(alt[4] <= 2 * alt[1] + 4, "alternating: combined +-1 mode repairs")
    for (kind, W, Fs, Fw, Fp) in out:
        emit("C base 3 %s, N=%d: floor W=%d, floor F(|h|<1)=%d, floor F(|h|<=1)=%d, floor F(+-1 combined)=%d"
             % (kind, N_ODD, W.numerator // W.denominator, Fs.numerator // Fs.denominator,
                Fw.numerator // Fw.denominator, Fp.numerator // Fp.denominator))


N_ODD = 360


# ------------------------------------------------------ D. sparse witnesses
def section_d():
    for (b, h0, tag) in ((2, 0, "b=2 h=0"), (4, 1, "b=4 h=1"), (4, 0, "b=4 h=0"), (16, -7, "b=16 h=-7")):
        # x = h0/(b-1) + sum_j b^{-j^2}  (j>=1), truncated with a generic tail
        J = 22 if b == 2 else 18
        L = J * J + 2
        tq = 7 if gcd(7, b * (b - 1)) == 1 else 11
        q = (b - 1) * (b ** L) * tq
        P = h0 * (b ** L) * tq
        for j in range(1, J + 1):
            P += (b - 1) * (b ** (L - j * j)) * tq
        P += (b - 1)
        rs, Es, d = rational_orbit(P, q, b, L + 300)
        runs = {h: runs_for(d, h) for h in h_range(b)}
        row = []
        for N in (64, 128, 256, (J - 1) * (J - 1)):
            if N > L - 10:
                continue
            C, a, ln = closed_arc_min(rs[:N], q)
            W = Fr(C, q)
            F = f_value(runs, N, b)
            require(F[1] == h0, "optimal mode is the witness fixed point")
            ratio = (1000 * W.numerator * F[0].denominator) // (W.denominator * F[0].numerator)
            row.append("N=%d W~%d F~%d K*=%d 1000W/F=%d" % (
                N, W.numerator // W.denominator, F[0].numerator // F[0].denominator, F[2], ratio))
        emit("D sparse %s: " % tag + "; ".join(row))
    # doubly exponential gaps: x = h0/(b-1) + sum_{j>=1} b^{-2^j}
    for (b, h0, J, Ns) in ((2, 0, 11, (256, 1024, 2040)), (4, 1, 11, (256, 1024, 2040))):
        L = 2 ** J + 2
        tq = 7 if gcd(7, b * (b - 1)) == 1 else 11
        q = (b - 1) * (b ** L) * tq
        P = h0 * (b ** L) * tq + (b - 1)
        for j in range(1, J + 1):
            P += (b - 1) * (b ** (L - 2 ** j)) * tq
        rs, Es, d = rational_orbit(P, q, b, L + 200)
        runs = {h: runs_for(d, h) for h in h_range(b)}
        row = []
        for N in Ns:
            C, a, ln = closed_arc_min(rs[:N], q)
            W = Fr(C, q)
            F = f_value(runs, N, b)
            require(F[1] == h0, "optimal mode is the witness fixed point")
            if b == 2:
                require(F[0] >= W, "F >= W")
            ratio = (1000 * W.numerator * F[0].denominator) // (W.denominator * F[0].numerator)
            row.append("N=%d W~%d F~%d K*=%d 1000W/F=%d" % (
                N, W.numerator // W.denominator, F[0].numerator // F[0].denominator, F[2], ratio))
        emit("D sparse 2^j b=%d h=%d: " % (b, h0) + "; ".join(row))
    # truncated lookahead breaks C1: Liouville-type gap, b = 4
    b = 4
    L = 3000
    q = (b - 1) * (b ** L) * 7
    P = ((b ** (L - 1)) + (b ** (L - 3)) + (b ** (L - 2500))) * (b - 1) * 7 + (b - 1)
    rs, Es, d = rational_orbit(P, q, b, L + 50)
    runs = {h: runs_for(d, h) for h in h_range(b)}
    out = []
    for N in (64, 256, 1024):
        C, a, ln = closed_arc_min(rs[:N], q)
        W = Fr(C, q)
        F = f_value(runs, N, b)[0]
        trunc = {h: [min(r, N - i) for i, r in enumerate(runs[h][:N])] for h in runs}
        Ft = f_value(trunc, N, b)[0]
        lg = 0
        while b ** (lg + 1) <= N:
            lg += 1
        require(Ft >= F + lg - 2, "truncation costs about log_b N")
        require(F <= W + 3, "C1 with true lookahead: F <= W + 3")
        out.append("N=%d W~%d F~%d F_trunc~%d" % (N, W.numerator // W.denominator,
                                                F.numerator // F.denominator, Ft.numerator // Ft.denominator))
    emit("D lookahead b=4 gap to 2500: " + "; ".join(out))


# ------------------------------------------------------------- E. C2 checks
def ceil_fr(x):
    return -((-x.numerator) // x.denominator)


def window_vals(P, q, b, m, N):
    r = (P % q) * pow(b, m, q) % q
    out = []
    for _ in range(N):
        out.append(r)
        r = r * b % q
    return out


def section_e():
    pairs = [(Fr(1), Fr(2)), (Fr(1), Fr(3)), (Fr(1, 2), Fr(5, 2)), (Fr(2), Fr(7)), (Fr(3, 4), Fr(1))]
    xs = []
    for b in (2, 3, 4, 10):
        for (P, q) in ((1, 7), (3, 11), (5, 13), (2, 17), (7, 19)):
            if gcd(q, b * (b - 1)) == 1:
                xs.append((b, P, q))
    n_part = n_sup = 0
    for (b, P, q) in xs:
        for (al, be) in pairs:
            for T in range(1, 31):
                m = ceil_fr(al * T)
                n = ceil_fr(be * T)
                N = n - m
                if N <= 0:
                    continue
                Wfull = Fr(closed_arc_min(window_vals(P, q, b, m, N), q)[0], q)
                for J in (2, 3, 4):
                    cuts = [al + (be - al) * Fr(j, J) for j in range(J + 1)]
                    starts = [ceil_fr(c * T) for c in cuts]
                    require(starts[0] == m and starts[-1] == n, "ceiling partition ends")
                    require(all(starts[j] <= starts[j + 1] for j in range(J)), "monotone cuts")
                    require(sum(starts[j + 1] - starts[j] for j in range(J)) == N, "exact partition")
                    n_part += 1
                    tot = Fr(0)
                    for j in range(J):
                        Nj = starts[j + 1] - starts[j]
                        if Nj > 0:
                            tot += Fr(closed_arc_min(window_vals(P, q, b, starts[j], Nj), q)[0], q)
                    require(Wfull >= tot, "superadditivity over the J-fold split")
                    n_sup += 1
    # converse: x within b^{-g p} of a fixed point, window [p, beta p), tail span
    n_conv = 0
    for b in (2, 3, 4, 10):
        for (bn, bd) in ((3, 2), (2, 1), (5, 2)):
            for p in range(4, 25):
                g_exp = (bn * p) // bd - p + 2          # gamma p > (beta-1) p
                qq = 7 if gcd(7, b * (b - 1)) == 1 else 11
                q = (b - 1) * (b ** (p + g_exp)) * qq
                Pn = 1 * (b ** (p + g_exp)) * qq + (b - 1)   # x = 1/(b-1) + tiny
                m = p
                N = ceil_fr(Fr(bn * p, bd)) - p
                vals = window_vals(Pn, q, b, m, N)
                W = Fr(closed_arc_min(vals, q)[0], q)
                # delta_m = ||(b-1) b^m x|| exactly
                num = ((b - 1) * (b ** m) * Pn) % q
                delta = Fr(min(num, q - num), q)
                S = Fr(b ** (N - 1) - 1, b - 1) * delta
                require(S < 1 and W <= N * S, "tail-span converse W <= N S")
                require(W * (b ** (g_exp - (N - 1))) * qq <= N, "deficit at most N b^-(g-N+1)")
                n_conv += 1
    emit("E C2 finite: %d exact ceiling partitions, %d superadditivity instances (W_full >= sum W_j), "
         "%d converse tail-span windows" % (n_part, n_sup, n_conv))


# -------------------------------------------- F. literal ln 2 and pi heads
def ln2_taylor(G):
    """Integers (lo, hi) with lo < 2^G ln 2 < hi from sum 1/(k 2^k)."""
    K = G + 12
    S = 0
    for k in range(1, K + 1):
        S += (1 << G) // (k << k) if k <= G else 0
    # terms with k > G and the tail: each < 2^{G-k}/k < 1 unit; total tail < 2^{G-G}*... bound
    # sum_{k>G} 2^{G-k}/k < 1, plus K floor losses
    return S, S + K + 2


def ln2_atanh(G):
    """Integers (lo, hi) with lo < 2^G ln 2 < hi from 2 sum_{k odd} 1/(k 3^k)."""
    S = 0
    k = 1
    nterms = 0
    p3 = 3
    while p3 <= (1 << (G + 4)):
        S += (1 << (G + 1)) // (k * p3)
        nterms += 1
        k += 2
        p3 *= 9
    # tail sum_{k' >= k} 2^{G+1}/(k' 3^{k'}) < 2^{G+1}/(k 3^k) * 9/8 < 1
    return S, S + nterms + 2


def atan_inv(m, G):
    """(S, err): |2^G atan(1/m) - S| < err, alternating series with floored terms."""
    S = 0
    k = 0
    p = m
    m2 = m * m
    while p <= (1 << (G + 4)):
        t = (1 << G) // ((2 * k + 1) * p)
        S += t if k % 2 == 0 else -t
        k += 1
        p *= m2
    return S, k + 2


def pi_machin(G):
    s5, e5 = atan_inv(5, G)
    s239, e239 = atan_inv(239, G)
    S = 16 * s5 - 4 * s239
    E = 16 * e5 + 4 * e239
    return S - E, S + E


def bbp_coeff(j):
    return Fr(120 * j * j + 151 * j + 47, (2 * j + 1) * (4 * j + 3) * (8 * j + 1) * (8 * j + 5))


def pi_bbp(G):
    S = 0
    j = 0
    while (1 << (4 * j)) <= (1 << (G + 4)):
        c = bbp_coeff(j)
        S += ((c.numerator << G) >> (4 * j)) // c.denominator
        j += 1
    return S, S + j + 2


def nearest_from(lo, hi, shift, G, Q):
    """Given lo < 2^G x < hi, enclose 2^Q * 2^shift * x in [a, c] and return
    (a, c) with c - a small."""
    a = (lo << shift) >> (G - Q)
    c = ((hi << shift) >> (G - Q)) + 1
    return a, c


def round_cert(a, c, Q):
    half = 1 << (Q - 1)
    r1 = (a + half) >> Q
    r2 = (c + half) >> Q
    if r1 != r2:
        return None
    # clearance of the enclosure from the rounding boundaries, in units 2^-Q
    lo_gap = (a + half) - (r1 << Q)
    hi_gap = ((r1 + 1) << Q) - (c + half)
    return r1, min(lo_gap, hi_gap)


def literal_sequences(name, b, Ntot, anchors, head_tail, head_spec):
    """Return nearest increments d, head-rounded increments dh, positions Y
    (Q-bit fractional parts), Q, eta-numerator, crossing count, min clearance."""
    sb = {4: 2, 16: 4}[b]
    Q = 112
    G = sb * (Ntot + 2) + Q + 64
    encl = [f(G) for f in anchors]
    for (lo, hi) in encl:
        require(lo < hi, "nonempty anchor interval")
    # independent decisions from each anchor separately, then the intersection
    lo = max(e[0] for e in encl)
    hi = min(e[1] for e in encl)
    require(lo < hi, name + ": anchors overlap")
    R = []
    Y = []
    eta = 0
    min_clear = None
    for n in range(Ntot + 1):
        dec = []
        for (alo, ahi) in encl + [(lo, hi)]:
            a, c = nearest_from(alo, ahi, sb * n, G, Q)
            rc = round_cert(a, c, Q)
            require(rc is not None, name + ": certified nearest integer at row %d" % n)
            dec.append(rc[0])
        require(len(set(dec)) == 1, name + ": independent anchors agree at row %d" % n)
        a, c = nearest_from(lo, hi, sb * n, G, Q)
        rc = round_cert(a, c, Q)
        R.append(rc[0])
        min_clear = rc[1] if min_clear is None else min(min_clear, rc[1])
        Y.append(a & ((1 << Q) - 1))
        eta = max(eta, c - a)
    d = [R[i + 1] - b * R[i] for i in range(Ntot)]
    # head-rounded: exact half-up rounding [H_n] of the literal head, via the exact
    # recurrence H_n = b H_{n-1} + c_n; eps_n = H_n - [H_n] in [-1/2, 1/2)
    H0, coeff = head_spec
    eps = []
    v = H0
    k = (v + Fr(1, 2)).numerator // (v + Fr(1, 2)).denominator
    eps.append(v - k)
    dh = []
    for n in range(1, Ntot + 1):
        v = b * eps[-1] + coeff(n)
        t = v + Fr(1, 2)
        k = t.numerator // t.denominator
        dh.append(k)
        eps.append(v - k)
    # restored head: X_n = [H_n] + eps_n + tau_n, so R_n = [H_n] + s_n with
    # s_n = floor(eps_n + tau_n + 1/2) certified from the tail enclosure alone
    sgn = []
    for n in range(Ntot + 1):
        tlo, thi = head_tail(n, Q)
        e = eps[n] + Fr(1, 2)
        z_lo = (e.numerator << Q) // e.denominator + tlo
        z_hi = -((-(e.numerator << Q)) // e.denominator) + thi
        s1 = z_lo >> Q
        require(s1 == (z_hi >> Q), name + ": certified restored-head rounding at row %d" % n)
        require(s1 in (0, 1), "restored correction in {0,1}")
        sgn.append(s1)
    for i in range(Ntot):
        require(dh[i] + sgn[i + 1] - b * sgn[i] == d[i], name + ": restored head = anchors at row %d" % i)
    cross = [n for n in range(Ntot + 1) if sgn[n]]
    ties = [n for n in range(Ntot + 1) if eps[n] == Fr(-1, 2)]
    for i in range(Ntot):
        require(-(b // 2) <= d[i] <= b // 2, "nearest increment range")
    return d, dh, Y, Q, eta, (cross, ties), min_clear


def ln2_head_tail(n, Q):
    """Enclosure of 2^Q tau_n, tau_n = sum_{k>2n} 2^{2n-k}/k (Taylor tail)."""
    S = 0
    cnt = 0
    for j in range(1, Q + 8):
        k = 2 * n + j
        S += (1 << Q) // ((1 << j) * k)
        cnt += 1
    return S, S + cnt + 2


BBP_CACHE = {}


def pi_head_tail(n, Q):
    """Enclosure of 2^Q tau_n, tau_n = sum_{j>n} 16^{n-j} c_j (BBP tail)."""
    S = 0
    cnt = 0
    for t in range(1, Q // 4 + 4):
        j = n + t
        if j not in BBP_CACHE:
            BBP_CACHE[j] = bbp_coeff(j)
        c = BBP_CACHE[j]
        S += (c.numerator << Q) // (c.denominator << (4 * t))
        cnt += 1
    return S, S + cnt + 2


def section_f():
    # literal BBP coefficients equal the combined form
    for j in range(0, 2200):
        lit = Fr(4, 8 * j + 1) - Fr(2, 8 * j + 4) - Fr(1, 8 * j + 5) - Fr(1, 8 * j + 6)
        require(lit == bbp_coeff(j) and lit > 0, "literal BBP coefficient identity")
    for j in range(1, 400):
        c = bbp_coeff(j)
        require(Fr(120, 2457 * j * j) < c < Fr(15, 64 * j * j), "BBP coefficient bounds")
    emit("F0 literal BBP coefficients: 2200 identities 4/(8j+1)-2/(8j+4)-1/(8j+5)-1/(8j+6) = combined form; bounds j<400")

    Ns = (256, 512, 1024, 2048)
    Ntot = max(Ns) + 96
    specs = [
        ("ln2", 4, [ln2_taylor, ln2_atanh], ln2_head_tail,
         (Fr(0), lambda n: Fr(2, 2 * n - 1) + Fr(1, 2 * n))),
        ("pi", 16, [pi_machin, pi_bbp], pi_head_tail, (bbp_coeff(0), bbp_coeff)),
    ]
    for (name, b, anchors, tail, hspec) in specs:
        d, dh, Y, Q, eta, cross, clr = literal_sequences(name, b, Ntot, anchors, tail, hspec)
        require(clr > 0, "positive rounding clearance")
        clr_bits = Q - clr.bit_length() + 1
        emit("F1 %s base %d: rows 0..%d; two independent anchors agree on every nearest integer; "
             "min rounding clearance >= 2^-%d; restored head = anchors on every increment; "
             "head-rounded vs nearest differ at rows %s; exact half-integer heads at rows %s"
             % (name, b, Ntot, clr_bits, cross[0], cross[1]))
        hs = h_range(b)
        for (label, seq) in (("nearest", d), ("head", dh)):
            runs = {h: runs_for(seq, h) for h in hs}
            maxrun = 0
            for h in hs:
                for r in runs[h][:max(Ns)]:
                    require(r is not None, "run ends inside the computed lookahead")
                    maxrun = max(maxrun, r)
            parts = []
            for N in Ns:
                F = f_value(runs, N, b)
                Fc, hstar, Kstar = F
                parts.append("N=%d F=%d/%d (h*=%d,K*=%d)" % (N, Fc.numerator, Fc.denominator, hstar, Kstar))
                if label == "nearest":
                    C, a, ln = closed_arc_min(Y[:N], 1 << Q)
                    W = Fr(C, 1 << Q)
                    slack = Fr(2 * N * eta, 1 << Q)
                    Whi = W + slack
                    Wlo = W - slack
                    # unconditional (U) on literal data: W <= (1+1/K) V + 1 + N b^-K
                    for h in hs:
                        for K in range(1, maxrun + 2):
                            V = v_count(runs[h], N, K)
                            require(Whi <= Fr(K + 1, K) * V + 1 + Fr(N, b ** K), "(U) literal")
                    require(2 * Fc >= Wlo - 1, "F >= (W-1)/2 literal")
                    require(2 * b * b * Wlo >= N, "(R) hypothesis W < N/(2b^2) fails strictly on literal data")
                    emit("F2 %s N=%d: W_N in [%d, %d] (2N eta < 2^-%d); F_N=%d+%d/%d; 1000 F/N=%d; 1000 W/N=%d"
                         % (name, N, Wlo.numerator // Wlo.denominator, Whi.numerator // Whi.denominator + 1,
                            (Q - (2 * N * eta).bit_length()), Fc.numerator // Fc.denominator,
                            Fc.numerator % Fc.denominator, Fc.denominator,
                            (1000 * Fc.numerator) // (Fc.denominator * N),
                            (1000 * W.numerator) // (W.denominator * N)))
            emit("F3 %s %s increments: max run %d; " % (name, label, maxrun) + "; ".join(parts))
        # per-mode K=1 exception counts on the largest prefix (nearest)
        runs = {h: runs_for(d, h) for h in hs}
        N = max(Ns)
        counts = ",".join("%d:%d" % (h, v_count(runs[h], N, 1)) for h in hs)
        emit("F4 %s N=%d V_h(N,1) by mode h: %s" % (name, N, counts))
        hsh = hashlib.sha256((",".join(str(v) for v in d) + "|" + ",".join(str(v) for v in dh)).encode()).hexdigest()
        emit("F5 %s increment streams sha256 %s" % (name, hsh))


def main():
    section_a()
    section_b()
    section_c()
    section_d()
    section_e()
    section_f()
    digest = hashlib.sha256("\n".join(LINES).encode()).hexdigest()
    emit("summary sha256 of preceding lines %s" % digest)


if __name__ == "__main__":
    main()
