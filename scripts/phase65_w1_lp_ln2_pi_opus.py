#!/usr/bin/env python3
"""Phase 65 Wave I, Team L & P: mode criterion for D^-, literal ln 2 and pi, Baker slopes.

Exact verifier for notes/phase65/w1-lp-ln2-pi-neon.md.  Every mathematical
quantity is a Python int or a fractions.Fraction.  Section A audits this file's
syntax tree and rejects float and complex literals, the float() and complex()
constructors, true division (ast.Div), assert statements, dynamic execution
and imports outside a five-module standard-library allow-list.  Run as

    python -I -B scripts/phase65_w1_lp_ln2_pi_opus.py
    python -I -B -O scripts/phase65_w1_lp_ln2_pi_opus.py

Both runs must exit 0 with empty stderr and byte-identical stdout; the explicit
require() checks stay active under -O.

Notation.  R_i = floor(b^i x + 1/2), e_i = b^i x - R_i, Delta_i = R_{i+1} - b R_i,
admissible modes h with |h| < (b-1)/2, V_h(N,K) = #{i < N : fewer than K
consecutive increments h start at i} (true lookahead), a_h(N) = V_h(N,1)/N,
m(N) = min_h a_h(N), W_N = N(1 - D_N) = min over closed arcs of
(misses + N * length), c_b = (2b-3)/(b-1).

Sections
  A  AST self-audit, fixtures, LF-only source, active failure path
  B  prefix stability: exact one-step jump level 1/2 (exhaustive over count
     vectors), finite quantifier-swap inequality (exhaustive), sharp 1/2 cap
  C  Theorem 1 bounds (1.1), (1.2), (1.2'), (1.2'') on exact rational orbits,
     even b in {2,4,6,8,16}, both tie conventions; minimizing-arc mechanism
     (one eta, good pairs, three-hit edges, per-hit 1/(2b^2) law); sharp
     cutoff 1/(b+1) at b/(2(b+1)); N=1 necessity for (1.2''); edge orbits;
     logarithmic-gap family; exhaustive sweep over all x = P/q with small q
  D  D^+ counterexample to the limsup criterion, b = 2, 4, 16
  E  odd bases (strict, unpooled, pooled K=1 failures; pooled K=2 and shifted-
     rounding repairs), lookahead, exhaustive lag identity and lag/mode bounds
  F  literal ln 2 (Taylor, atanh(1/3); b = 4) and pi (BBP, Machin; b = 16),
     simultaneous unrelaxed dual-series rounding, certified unconditional
     irrationality-measure rate constants
  G  BA-294 mode-uniform substitutes; per-position barrier (b = 4, 16)
  H  Baker linear-slope cases for the A2 two-string argument (b = 2, 4, 10, 16)
"""

import ast
import hashlib
import sys
from collections import deque
from fractions import Fraction as Fr

LINES = []


def emit(s):
    LINES.append(s)
    sys.stdout.buffer.write((s + "\n").encode("utf-8"))


def require(cond, msg):
    if not cond:
        raise RuntimeError("check failed: " + msg)


def milli(x):
    """floor(1000 x) for a nonnegative rational x."""
    x = Fr(x)
    return (1000 * x.numerator) // x.denominator


def frdiv(x, y):
    x = Fr(x)
    y = Fr(y)
    require(y != 0, "nonzero divisor")
    return x * Fr(y.denominator, y.numerator)


def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def isqrt(n):
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) >> 1)
    while True:
        y = (x + n // x) >> 1
        if y >= x:
            return x
        x = y


# ------------------------------------------------------------------ A. audit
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
            return "assert statement"
        if isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
            return "forbidden name " + node.id
        if isinstance(node, ast.Attribute) and node.attr in FORBIDDEN_NAMES:
            return "forbidden attribute " + node.attr
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name not in ALLOWED_IMPORTS or a.asname is not None:
                    return "import " + a.name
        if isinstance(node, ast.ImportFrom):
            if node.module not in ALLOWED_IMPORTS:
                return "import from " + str(node.module)
    return None


NEGATIVE_FIXTURES = [
    "x = 1 / 2", "x = 1.5", "x = 2j", "x = 1e-3", "x = 4\nx /= 2", "assert True",
    "eval('1')", "exec('1')", "compile('1', 'f', 'eval')", "float(1)", "complex(1, 2)",
    "__import__('os')", "import os", "import math", "from math import log",
    "from decimal import Decimal", "import fractions as fr",
    "import sys\ny = sys.modules['builtins'].float(2)",
]
POSITIVE_FIXTURES = [
    "x = 7 // 2\ny = x % 3",
    "from fractions import Fraction as Fr\nz = Fr(2, 3) ** 2 - Fr(1, 9)",
]


def section_a():
    with open(__file__, "rb") as fh:
        raw = fh.read()
    require(raw.count(b"\r") == 0, "LF-only source")
    require(not raw.startswith(b"\xef\xbb\xbf"), "no UTF-8 BOM")
    src = raw.decode("utf-8")
    require(audit_source(src) is None, "own source audit: " + str(audit_source(src)))
    rejected = sum(1 for f in NEGATIVE_FIXTURES if audit_source(f) is not None)
    require(rejected == len(NEGATIVE_FIXTURES), "all negative fixtures rejected")
    accepted = sum(1 for f in POSITIVE_FIXTURES if audit_source(f) is None)
    require(accepted == len(POSITIVE_FIXTURES), "positive fixtures accepted")
    active = False
    try:
        require(False, "deliberate")
    except RuntimeError:
        active = True
    require(active, "failure path active")
    emit("A audit: source clean and LF-only; %d/%d negative fixtures rejected; %d/%d positive "
         "fixtures accepted; failure path active" % (rejected, len(NEGATIVE_FIXTURES),
                                                       accepted, len(POSITIVE_FIXTURES)))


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


def capped_runs(d, h):
    """run[i] = min(true run of increments h starting at i, len(d) - i)."""
    L = len(d)
    run = [0] * (L + 1)
    for i in range(L - 1, -1, -1):
        run[i] = run[i + 1] + 1 if d[i] == h else 0
    run.pop()
    return run


def v_counts(run, N, Kmax):
    """[V(N,1), ..., V(N,Kmax)], V(N,K) = #{i < N : run[i] < K} (true lookahead)."""
    require(N + Kmax - 1 <= len(run), "true lookahead available")
    hist = [0] * (Kmax + 1)
    for r in run[:N]:
        hist[r if r < Kmax else Kmax] += 1
    out = []
    acc = 0
    for K in range(1, Kmax + 1):
        acc += hist[K - 1]
        out.append(acc)
    return out


def mismatch_count(d, h, N):
    return sum(1 for v in d[:N] if v != h)


def adm_modes(b, beta=(1, 2)):
    """Integers h with -beta < h/(b-1) < 1 - beta (|h| < (b-1)/2 for beta = 1/2)."""
    bn, bd = beta
    return [h for h in range(-b, b + 1) if -bn * (b - 1) < h * bd < (bd - bn) * (b - 1)]


def cb_value(b, beta=(1, 2)):
    """Twice the largest distance from an admissible fixed point to the error range."""
    bt = Fr(beta[0], beta[1])
    best = Fr(0)
    for h in adm_modes(b, beta):
        f = Fr(h, b - 1)
        best = max(best, 1 - bt - f, f + bt)
    return 2 * best


def orbit(P, q, b, L, beta=(1, 2), ties="up"):
    """Exact orbit data of x = P/q for R_i = floor(b^i x + beta) (ties = "up", so
    e_i in [-beta, 1-beta)) or with exact ties sent to e_i = 1 - beta (ties = "down").
    Returns residues r_i (points r_i/q), error numerators E_i (e_i = E_i/q) for
    0 <= i <= L and increments d_i = R_{i+1} - b R_i for 0 <= i < L."""
    bn, bd = beta
    r = P % q
    rs, Es = [], []
    rhs = (bd - bn) * q
    for _ in range(L + 1):
        rs.append(r)
        lhs = r * bd
        low = lhs < rhs if ties == "up" else lhs <= rhs
        Es.append(r if low else r - q)
        r = (r * b) % q
    d = []
    for i in range(L):
        num = b * Es[i] - Es[i + 1]
        require(num % q == 0, "integer increment")
        d.append(num // q)
    return rs, Es, d


def lag_dis_brute(d, N):
    return [0] + [sum(1 for i in range(N - r) if d[i] != d[i + r]) for r in range(1, N)]


def lag_profile(d, N):
    """dis[r] = #{i < N - r : d_i != d_{i+r}} for 0 <= r < N, by exact big-integer
    autocorrelation of the label indicators (16-bit slots, N < 2^16)."""
    require(N < (1 << 16), "slot width")
    pos = {}
    for i in range(N):
        pos.setdefault(d[i], []).append(i)
    total = 0
    for c in sorted(pos):
        fwd = bytearray(2 * N)
        rev = bytearray(2 * N)
        for i in pos[c]:
            fwd[2 * i] = 1
            rev[2 * (N - 1 - i)] = 1
        total += int.from_bytes(bytes(fwd), "little") * int.from_bytes(bytes(rev), "little")
    raw = total.to_bytes(4 * N, "little")
    dis = [0] * N
    for r in range(1, N):
        k = N - 1 + r
        dis[r] = (N - r) - int.from_bytes(raw[2 * k:2 * k + 2], "little")
    return dis


def label_counts(d, N):
    cnt = {}
    for v in d[:N]:
        cnt[v] = cnt.get(v, 0) + 1
    return cnt


# ------------------------------------------------- B. prefix stability
def compositions(N, S):
    if S == 1:
        yield (N,)
        return
    for first in range(N + 1):
        for rest in compositions(N - first, S - 1):
            yield (first,) + rest


def jump_formula(N, tn, td):
    """Some integer A >= 0 with N - theta(N+1) < A < theta N, theta = tn/td."""
    lo_num = td * N - tn * (N + 1)
    A = 0 if lo_num < 0 else lo_num // td + 1
    return td * A < tn * N


def swap_check(seq, modes, st):
    L = len(seq)
    cnt = {h: 0 for h in modes}
    a = {h: [None] for h in modes}
    for N in range(1, L + 1):
        v = seq[N - 1]
        if v in cnt:
            cnt[v] += 1
        for h in modes:
            a[h].append(Fr(N - cnt[h], N))
    m = [None] + [min(a[h][N] for h in modes) for N in range(1, L + 1)]
    for N in range(1, L + 1):
        for h in modes:
            if N >= 2:
                require(abs(a[h][N] - a[h][N - 1]) <= Fr(1, N), "share step at most 1/N")
    for N0 in range(1, L + 1):
        mx_m = None
        mx_a = {h: None for h in modes}
        for N1 in range(N0, L + 1):
            if mx_m is None or m[N1] > mx_m:
                mx_m = m[N1]
            for h in modes:
                if mx_a[h] is None or a[h][N1] > mx_a[h]:
                    mx_a[h] = a[h][N1]
            rhs = min(Fr(1, 2), min(mx_a.values()))
            require(mx_m >= rhs, "finite quantifier swap")
            st["win"] += 1
            if mx_m == rhs == Fr(1, 2):
                st["tight"] += 1


def section_b():
    n_cases = 0
    for (S, Nmax) in ((2, 60), (3, 24), (4, 12)):
        for N in range(1, Nmax + 1):
            best = None
            for vec in compositions(N, S):
                shares = [Fr(N - vec[c], N) for c in range(S)]
                for s in range(S):
                    for c in range(S):
                        for c2 in range(S):
                            if c2 == c:
                                continue
                            cnt = vec[c2] + (1 if s == c2 else 0)
                            lvl = max(shares[c], Fr(N + 1 - cnt, N + 1))
                            if best is None or lvl < best:
                                best = lvl
                    n_cases += 1
            require(best == Fr(1, 2), "least jump level exactly 1/2 at N=%d, S=%d" % (N, S))
    n_formula = 0
    for N in range(1, 401):
        for k in range(1, 60):
            require(jump_formula(N, k, 60) == (2 * k > 60), "jump iff theta > 1/2")
            n_formula += 1
    for N in (1, 2, 3):
        require(not jump_formula(N, 1, 4), "theta = 1/4 already jump-free for N < 4")
    emit("B1 one-step jump law: over %d (count vector, next label) states (alphabets 2,3,4 with "
         "N <= 60,24,12) the least level theta at which the strict leader can change between N "
         "and N+1 is exactly 1/2 for every N >= 1; integer formula checked on %d (N,theta) with "
         "N <= 400; the brief's theta = 1/4 needs no N >= 4 restriction" % (n_cases, n_formula))
    st = {"win": 0, "tight": 0}
    nseq = 0
    for (alpha, modes, Lmax) in (((0, 1, 2), (0, 1), 7), ((0, 1, 2, 3), (0, 1, 2), 5)):
        frontier = [()]
        for L in range(1, Lmax + 1):
            frontier = [s + (v,) for s in frontier for v in alpha]
            for seq in frontier:
                swap_check(seq, modes, st)
                nseq += 1
    emit("B2 finite quantifier swap max_[N0,N1] m >= min(1/2, min_h max_[N0,N1] a_h): exhaustive "
         "over %d sequences (labels {0,1,2} modes {0,1} length <= 7; labels {0..3} modes {0,1,2} "
         "length <= 5), %d windows, equality at 1/2 in %d windows; |a_h(N)-a_h(N-1)| <= 1/N"
         % (nseq, st["win"], st["tight"]))
    # sharp 1/2 cap: two modes in factorial blocks
    T = [1]
    for k in range(1, 7):
        T.append(T[-1] * (k + 1))
    seq = [0]
    for k in range(1, 7):
        seq += [k % 2] * (T[k] - T[k - 1])
    c = [0, 0]
    mx_m = Fr(0)
    mx_a = [Fr(0), Fr(0)]
    for N in range(1, len(seq) + 1):
        c[seq[N - 1]] += 1
        a0 = Fr(N - c[0], N)
        a1 = Fr(N - c[1], N)
        if N >= T[4]:
            mx_m = max(mx_m, min(a0, a1))
            mx_a = [max(mx_a[0], a0), max(mx_a[1], a1)]
        require(min(a0, a1) <= Fr(1, 2), "two labels: m(N) <= 1/2")
    require(mx_m == Fr(1, 2), "cap attained")
    require(min(mx_a) >= Fr(5, 6), "both limsup shares large")
    emit("B3 sharp cap: two modes in blocks ending at (k+1)!, N in [120,5040]: max m(N) = 1/2 exactly "
         "while min_h max a_h(N) = %d/1000 (floor); so limsup m >= min(1/2, min_h limsup a_h) "
         "cannot be improved" % milli(min(mx_a)))


# ------------------------------------------------- C. Theorem 1 on rational orbits
def lag_mode_check(d, N, modes, st):
    dis = lag_dis_brute(d, N)
    cnt = label_counts(d, N)
    require(2 * sum(dis) == N * N - sum(v * v for v in cnt.values()), "lag identity")
    Vmin = min(N - cnt.get(h, 0) for h in modes)
    mx = max(dis)
    require(mx <= 2 * Vmin, "lag route <= 2 * mode route")
    require(2 * sum(dis) >= N * min(Vmin, N // 2), "averaged lag >= (1/2) N min(Vmin, floor(N/2))")
    require(2 * mx >= min(Vmin, N // 2), "mode route <= lag route (no repeated +-b/2)")
    st["lag"] += 1


def theorem1_orbit(b, P, q, Nmax, beta, ties, Kmax, st, lagNs=()):
    modes = adm_modes(b, beta)
    cb = cb_value(b, beta)
    rs, Es, d = orbit(P, q, b, Nmax + Kmax + 1, beta, ties)
    if beta == (1, 2):
        for i in range(len(d) - 1):
            require(not (2 * abs(d[i]) == b and d[i] == d[i + 1]), "no repeated same-sign +-b/2")
    runs = {h: capped_runs(d, h) for h in modes}
    for N in range(1, Nmax + 1):
        vals = rs[:N]
        C, a0, ln = closed_arc_min(vals, q)
        if N <= 9:
            require(C == closed_arc_brute(vals, q), "fast = brute closed arc")
            st["brute"] += 1
        V1 = {}
        for h in modes:
            Vs = v_counts(runs[h], N, Kmax)
            V1[h] = Vs[0]
            require(Vs[0] == mismatch_count(d, h, N), "K = 1 count needs no lookahead")
            for K in range(1, Kmax + 1):
                VK = Vs[K - 1]
                bK = b ** K
                require(C * cb.denominator * bK <= q * (VK * cb.denominator * bK + N * cb.numerator),
                        "run-arc bound W <= V(N,K) + N c_b b^-K")
                require(VK <= K * Vs[0] + K - 1, "union bound V(N,K) <= K V(N,1) + K - 1")
                require(C * cb.denominator * bK <= q * ((K * Vs[0] + K - 1) * cb.denominator * bK
                                                        + N * cb.numerator), "(1.1)")
                st["ineq"] += 1
        Vmin = min(V1.values())
        require(2 * b * C >= N * q or 2 * C >= (Vmin - 1) * q, "(1.2) 1-D >= min(1/(2b),(m-1/N)/2)")
        require((b + 1) * C >= N * q or 2 * C >= (Vmin - 2) * q, "(1.2') 1-D >= min(1/(b+1),(m-2/N)/2)")
        if N >= 2:
            require(2 * b * b * C >= N * q or C >= Vmin * q, "(1.2'') 1-D >= min(1/(2b^2), m)")
        st["lower"] += 1
        if (b + 1) * C < N * q:
            hits = [((r - a0) % q) <= ln for r in vals]
            M = N - sum(1 for t in hits if t)
            require(M * q + N * ln == C, "minimizing arc attains W")
            etas = set()
            for i in range(N - 1):
                if hits[i] and hits[i + 1]:
                    num = b * (a0 + (vals[i] - a0) % q) - (a0 + (vals[i + 1] - a0) % q)
                    require(num % q == 0, "integer eta on a good pair")
                    etas.add(num // q)
            if etas:
                require(len(etas) == 1, "one eta on all good pairs")
                eta = etas.pop()
                hs = [h for h in modes if (h - eta) % (b - 1) == 0]
                require(len(hs) == 1, "eta names one admissible fixed point")
                hstar = hs[0]
                for i in range(N - 2):
                    if hits[i] and hits[i + 1] and hits[i + 2]:
                        require(d[i] == hstar, "edge with three hits carries the mode")
                if N >= 2 and 2 * b * b * C < N * q:
                    for i in range(N):
                        if hits[i]:
                            require(d[i] == hstar, "every hit carries the mode when W < N/(2b^2)")
                    require(V1[hstar] <= M, "V_h*(N,1) <= M when W < N/(2b^2)")
                    st["hits"] += 1
                if 2 * b * ln < q:
                    for i in range(N - 1):
                        if hits[i] and hits[i + 1]:
                            require(d[i] == hstar, "good pair carries the mode when length < 1/(2b)")
                    require(V1[hstar] <= 2 * M + 1, "V_h*(N,1) <= 2M + 1")
                    st["pairs"] += 1
                else:
                    require(M <= 2 * N * ln // q, "M <= 2 N length when length >= 1/(2b)")
                    st["triples"] += 1
                require(V1[hstar] <= 3 * M + 2, "V_h*(N,1) <= 3M + 2")
                require((V1[hstar] - 2) * q <= 2 * C, "V_h*(N,1) <= 2W + 2")
            else:
                require(N <= 2 * M + 1, "no good pair")
            st["mech"] += 1
        if Vmin == N and N >= 4:
            ratio = Fr(C, q * N)
            key = (b, beta)
            if key not in st["minfull"] or ratio < st["minfull"][key]:
                st["minfull"][key] = ratio
        if N in lagNs:
            lag_mode_check(d, N, modes, st)
    return rs, d


def section_c():
    st = {"brute": 0, "ineq": 0, "lower": 0, "mech": 0, "lag": 0, "minfull": {}, "pairs": 0,
          "triples": 0, "hits": 0}
    n_orb = 0
    for b in (2, 4, 6, 8, 16):
        modes = adm_modes(b)
        require(len(modes) == b - 1, "b-1 admissible modes")
        require(cb_value(b) == Fr(2 * b - 3, b - 1), "c_b = (2b-3)/(b-1)")
        clr = min(Fr(1, 2) - Fr(abs(h), b - 1) for h in modes)
        require(clr == Fr(1, 2 * (b - 1)), "fixed-point clearance 1/(2(b-1))")
        primes = [p for p in (7, 11, 13, 17, 19, 23, 29, 31, 37) if gcd(p, b * (b - 1)) == 1][:2]
        cases = []
        for p in primes:
            for P0 in (1, 3):
                cases.append((P0, p, 36))
        Lc = 48 if b == 2 else 24
        hsel = modes if b <= 8 else [-7, -3, 0, 4, 7]
        for h0 in hsel:
            p1 = primes[0]
            cases.append((h0 * b ** Lc * p1 + (b - 1), (b - 1) * b ** Lc * p1, Lc + 10))
        cases.append((11, 2 * b ** 3, 14))
        t = 24 if b == 2 else 14
        A = b ** t // (b - 1)
        cases.append((2 * A + 1, 2 * b ** t, t + 8))
        cases.append((b, 2 * (b + 1), 30))
        cases.append((0, 1, 12))
        cases.append((1, 2, 12))
        cases.append((1, b + 1, 24))
        cases.append((1, b - 1, 12))
        Kmax = 12 if b == 2 else 8
        for (P, q, Nmax) in cases:
            for ties in ("up", "down"):
                theorem1_orbit(b, P, q, Nmax, (1, 2), ties, Kmax, st, lagNs=(8, 16, 24, 32))
                n_orb += 1
        # sharpness orbit +-b/(2(b+1)): all a_h = 1 and W_N = N/(b+1) for even N; also N=1 edge for (1.2'')
        q = 2 * (b + 1)
        rs, Es, d = orbit(b, q, b, 41)
        require(all(2 * abs(v) == b for v in d), "period-2 orbit increments +-b/2")
        require(closed_arc_min(rs[:1], q)[0] == 0 and min(mismatch_count(d, h, 1) for h in modes) == 1,
                "N=1 edge: W_1 = 0 < 1 = Vmin(1,1) proves N >= 2 needed in (1.2'')")
        for N in range(2, 41, 2):
            require(closed_arc_min(rs[:N], q)[0] * (b + 1) == N * q, "W_N = N/(b+1)")
        mf = st["minfull"][(b, (1, 2))]
        require(mf == Fr(1, b + 1), "tested minimum of W/N with m = 1, N >= 4, is 1/(b+1)")
    emit("C1 Theorem 1 on %d exact rational orbits (b in 2,4,6,8,16; generic, concentrated at every "
         "or selected fixed points, tie at row 3, concentrated-then-tie, period 2, x = 0, 1/2, "
         "1/(b+1), 1/(b-1); half-up and half-down ties): %d run-arc/union/(1.1) instances, %d "
         "(1.2)/(1.2')/(1.2'') instances, %d minimizing-arc mechanisms with W < N/(b+1) (%d with W < "
         "N/(2b^2) via per-hit V_h* <= M, %d with length < 1/(2b) via good pairs, %d with length >= "
         "1/(2b) via three-hit edges), %d brute closed-arc cross-checks, %d lag/mode instances"
         % (n_orb, st["ineq"], st["lower"], st["mech"], st["hits"], st["pairs"], st["triples"],
            st["brute"], st["lag"]))
    parts = []
    for b in (2, 4, 6, 8, 16):
        mf = st["minfull"][(b, (1, 2))]
        parts.append("b=%d: %d/%d" % (b, mf.numerator, mf.denominator))
    emit("C2 sharpness of the (1.2') cutoff: least W_N/N over tested (orbit, N >= 4) with every "
         "a_h(N) = 1: " + "; ".join(parts) + "; attained by the orbit b/(2(b+1)) (increments "
         "+-b/2, W_N/N = 1/(b+1) at every even N), so the cutoff 1/(b+1) in (1.2') cannot be "
         "raised")
    # logarithmic-gap family x = 1/(4^L - 1): m = 1/L, 1 - D ~ log_4(L)/L
    b = 4
    out = []
    prev = None
    for L in (4, 8, 16, 32, 64):
        q = b ** L - 1
        N = 4 * L
        rs, Es, d = orbit(1, q, b, N + 20)
        V = {h: mismatch_count(d, h, N) for h in adm_modes(b)}
        require(V[0] == 4 and min(V.values()) == 4, "m(N) = 1/L")
        C, a0, ln = closed_arc_min(rs[:N], q)
        W = Fr(C, q)
        require(2 * W >= V[0] - 1, "(1.2)")
        for K in range(1, 11):
            require(W <= K * V[0] + K - 1 + N * Fr(5, 3) * Fr(1, b ** K), "(1.1)")
        ratio = frdiv(frdiv(W, N), Fr(1, L))
        if prev is not None:
            require(ratio > prev, "ratio (1-D)/m increases")
        prev = ratio
        out.append("L=%d: 1000(1-D_N)/m(N)=%d" % (L, milli(ratio)))
    emit("C3 logarithmic gap, x = 1/(4^L-1), N = 4L, m(N) = 1/L exactly: " + "; ".join(out)
         + " (lower bound 1/2, upper inf_K (K + c_b L 4^-K))")
    # exhaustive small-denominator sweep: every x = P/q, both tie conventions for even q
    st = {"brute": 0, "ineq": 0, "lower": 0, "mech": 0, "lag": 0, "minfull": {}, "pairs": 0,
          "triples": 0, "hits": 0}
    n_orb = 0
    parts = []
    for (b, Qb, Nb) in ((2, 40, 20), (4, 32, 16), (6, 24, 14), (8, 20, 14)):
        for q in range(2, Qb + 1):
            for P in range(q):
                for ties in (("up", "down") if q % 2 == 0 else ("up",)):
                    theorem1_orbit(b, P, q, Nb, (1, 2), ties, 2, st)
                    n_orb += 1
        mf = st["minfull"][(b, (1, 2))]
        if b >= 4:
            require(mf == Fr(1, b + 1), "sweep: least W/N with m = 1 and N >= 4 is 1/(b+1)")
        else:
            require(mf >= Fr(1, 4), "sweep b = 2: W/N >= 1/4 when m = 1 and N >= 4")
        parts.append("b=%d (q<=%d, N<=%d): %d/%d" % (b, Qb, Nb, mf.numerator, mf.denominator))
    emit("C4 exhaustive sweep over every x = P/q with 0 <= P < q <= bound (both tie conventions "
         "for even q): %d orbits, %d (1.1) instances (K <= 2), %d (1.2)/(1.2')/(1.2'') instances, "
         "%d minimizing-arc mechanisms with W < N/(b+1) (%d per-hit, %d via good pairs, %d via "
         "three-hit edges); least W_N/N with every a_h(N) = 1 and N >= 4: %s"
         % (n_orb, st["ineq"], st["lower"], st["mech"], st["hits"], st["pairs"], st["triples"],
            "; ".join(parts)))


# ------------------------------------------------- D. D^+ counterexample
def factorial_blocks(b, kmax, extra, tailq):
    T = [1]
    for k in range(1, kmax + 1):
        T.append(T[-1] * (k + 1))
    L = T[kmax] + extra
    num = 0
    k = 0
    for pos in range(1, L + 1):
        while k <= kmax and pos > T[k]:
            k += 1
        if k % 2 == 0:
            dg = 0
        elif b == 2:
            dg = 1 if (pos - T[k - 1] - 1) % 2 == 0 else 0
        else:
            dg = (b - 2) // 2
        num = num * b + dg
    return T, L, num * tailq + 1, (b ** L) * tailq


def section_d():
    for b in (2, 4, 16):
        T, L, P, q = factorial_blocks(b, 6, 48, 7)
        rs, Es, d = orbit(P, q, b, L - 8)
        modes = adm_modes(b)
        hB = (b - 2) // 2
        aend, bend, crs = [], [], []
        best_a = {h: Fr(0) for h in modes}
        for k in range(1, 7):
            N = T[k]
            C, a0, ln = closed_arc_min(rs[:N], q)
            V = {h: mismatch_count(d, h, N) for h in modes}
            for h in modes:
                best_a[h] = max(best_a[h], Fr(V[h], N))
            g = 1
            while b ** g < N:
                g += 1
            if k % 2 == 0:
                require(C * b ** g <= q * ((T[k - 1] + g - 1) * b ** g + N), "A-end concentration")
                for h in modes:
                    if h != 0:
                        require(V[h] >= T[k] - T[k - 1] - 1, "other modes missed in A block")
                aend.append("N=%d:%d" % (N, milli(Fr(C, q * N))))
            else:
                if b >= 4:
                    require(C * b ** g <= q * ((T[k - 1] + g - 1) * b ** g + 2 * N), "B-end concentration")
                    for h in modes:
                        if h != hB:
                            require(V[h] >= T[k] - T[k - 1] - 1, "other modes missed in B block")
                else:
                    require(V[0] >= T[k] - T[k - 1] - 1, "mode 0 missed in 01 block")
                bend.append("N=%d:%d" % (N, milli(Fr(C, q * N))))
        for k in range(2, 7):
            N = 2 * T[k - 1]
            C, a0, ln = closed_arc_min(rs[:N], q)
            Vmin = min(mismatch_count(d, h, N) for h in modes)
            require(2 * b * C >= N * q or 2 * C >= (Vmin - 1) * q, "(1.2) at crossover")
            require((b + 1) * C >= N * q or 2 * C >= (Vmin - 2) * q, "(1.2') at crossover")
            require(2 * b * b * C >= N * q or C >= Vmin * q, "(1.2'') at crossover")
            crs.append("N=%d:m=%d,W/N=%d" % (N, milli(Fr(Vmin, N)), milli(Fr(C, q * N))))
        require(min(best_a.values()) >= Fr(4, 5), "every mode has a_h(T_k) >= 4/5 at some block end")
        emit("D b=%d (blocks (k!,(k+1)!], digit 0 / %s alternating, k <= 6): 1000 W/N at A-ends %s -> 0 "
             "(D_N -> 1, so D+ = 1); at B-ends %s; min_h max_k 1000 a_h(T_k) = %d (limsup a_h = 1 "
             "for every mode); crossovers 1000*(m, W/N): %s"
             % (b, "01" if b == 2 else str(hB), ",".join(aend), ",".join(bend),
                milli(min(best_a.values())), ",".join(crs)))


# ------------------------------------------------- E. odd bases, lookahead, lags
def section_e():
    b = 3
    require(adm_modes(b) == [0], "base 3 strict modes |h| < 1")
    rs, Es, d = orbit(1, 2, b, 41)
    require(all(v == -1 for v in d), "x = 1/2 base 3: increments -1 = -(b-1)/2")
    for N in range(1, 41):
        require(closed_arc_min(rs[:N], 2)[0] == 0, "W_N = 0: D_N = 1")
        require(mismatch_count(d, 0, N) == N, "a_0(N) = 1")
    rs, Es, d = orbit(1, 4, b, 41)
    require(all(d[i] == (1 if i % 2 == 0 else -1) for i in range(41)), "x = 1/4 base 3: +1,-1")
    for N in range(2, 41, 2):
        require(closed_arc_min(rs[:N], 4)[0] == 2 * N, "W_N = N/2")
    require(sum(1 for v in d if abs(v) != 1) == 0, "pooled K=1 count zero")
    # Unpooled widened modes |h| <= 1 fail in base 3: alternating blocks around 1/2
    Tk = [0, 10, 40, 90, 160, 250, 360]
    q3 = 2 * (3 ** Tk[-1])
    P3 = 3 ** Tk[-1]
    for k in range(1, len(Tk)):
        sgn = 1 if k % 2 == 0 else -1
        P3 += sgn * 2 * (3 ** (Tk[-1] - Tk[k]))
    rs3, Es3, d3 = orbit(P3, q3, 3, Tk[-1] + 2)
    N3 = Tk[-1]
    C3, _, _ = closed_arc_min(rs3[:N3], q3)
    a_unp = [Fr(mismatch_count(d3, h, N3), N3) for h in (-1, 0, 1)]
    require(min(a_unp) >= Fr(2, 5) and C3 * 5 < N3 * q3, "unpooled |h|<=1 fails: all a_h >= 2/5, W/N < 1/5")
    # General odd-base pooled K=1 failure family x = (b-1)/(2(b+1)) repaired by pooled K=2
    fam_ok = []
    for bo in (3, 5, 7):
        mo = (bo - 1) // 2
        rso, Eso, do = orbit(bo - 1, 2 * (bo + 1), bo, 42)
        require(all(do[i] == (mo if i % 2 == 0 else -mo) for i in range(42)), "alternating +-(b-1)/2")
        for N in range(2, 41, 2):
            require(closed_arc_min(rso[:N], 2 * (bo + 1))[0] * (bo + 1) == 2 * N * (2 * (bo + 1)),
                    "W_N = 2N/(b+1)")
        # Pooled K=1 mismatch is 0, while pooled K=2 mismatch (not two consecutive +m or two -m) is N
        pk1 = sum(1 for i in range(40) if abs(do[i]) != mo)
        pk2 = sum(1 for i in range(40) if not (abs(do[i]) == mo and do[i] == do[i + 1]))
        require(pk1 == 0 and pk2 == 40, "pooled K=1 gives 0 while pooled K=2 gives N")
        fam_ok.append("b=%d:W/N=2/%d" % (bo, bo + 1))
    emit("E1 odd base, half-up rounding: x = 1/2 (b=3) has Delta = -1, a_0 = 1, D_N = 1 (strict-mode "
         "criterion false); alternating 1/2 +- 3^(-10k^2) witness (b=3, N=%d) has min_{|h|<=1} 1000 a_h = "
         "%d while 1000 W/N = %d (unpooled |h|<=(b-1)/2 false); x = (b-1)/(2(b+1)) (%s) has pooled K=1 "
         "share 0 yet D^- = (b-1)/(b+1) < 1 (pooled K=1 false, repaired by pooled K=2 with share 1)"
         % (N3, milli(min(a_unp)), milli(Fr(C3, N3 * q3)), ",".join(fam_ok)))
    st = {"brute": 0, "ineq": 0, "lower": 0, "mech": 0, "lag": 0, "minfull": {}, "pairs": 0,
          "triples": 0, "hits": 0}
    n_orb = 0
    for b in (3, 5):
        beta = (b, 2 * (b - 1))
        modes = adm_modes(b, beta)
        require(len(modes) == b - 1, "b-1 modes under shifted rounding")
        require(cb_value(b, beta) == Fr(2 * b - 3, b - 1), "c_b unchanged")
        bt = Fr(b, 2 * (b - 1))
        clr = min(min(Fr(h, b - 1) + bt, 1 - bt - Fr(h, b - 1)) for h in modes)
        require(clr == Fr(1, 2 * (b - 1)), "shifted clearance 1/(2(b-1))")
        cases = [(1, 7, 36), (3, 11, 36), (1, 2, 20), (1, 4, 20), (0, 1, 12)]
        for h0 in modes:
            cases.append((h0 * b ** 24 * 7 + (b - 1), (b - 1) * b ** 24 * 7, 34))
        for (P, q, Nmax) in cases:
            for ties in ("up", "down"):
                theorem1_orbit(b, P, q, Nmax, beta, ties, 8, st)
                n_orb += 1
    emit("E2 odd-base repair: with R_i = floor(b^i x + b/(2(b-1))) (b = 3, 5) the b-1 fixed points "
         "have clearance 1/(2(b-1)) and Theorem 1 holds verbatim: %d orbits incl. x = 1/2, 1/4, "
         "%d (1.1) instances, %d (1.2)/(1.2')/(1.2'') instances, %d minimizing-arc mechanisms (%d per-hit, "
         "%d via good pairs, %d via three-hit edges)"
         % (n_orb, st["ineq"], st["lower"], st["mech"], st["hits"], st["pairs"], st["triples"]))
    # lookahead: K = 1 counts never need it; K >= 2 truncation costs exactly K-1
    b = 4
    L = 3000
    q = (b - 1) * (b ** L) * 7
    P = ((b ** (L - 1)) + (b ** (L - 3)) + (b ** (L - 2500))) * (b - 1) * 7 + (b - 1)
    rs, Es, d = orbit(P, q, b, L - 10)
    run = capped_runs(d, 0)
    for N in (64, 256, 1024):
        trunc = [min(r, N - i) for i, r in enumerate(run[:N])]
        for K in range(1, 9):
            tv = sum(1 for r in trunc if r < K)
            tr = sum(1 for r in run[:N] if r < K)
            require(tv - tr == (0 if K == 1 else K - 1), "truncation changes only K >= 2")
    emit("E3 lookahead (BA-298 witness, b=4, gap to 2500): truncating runs at N leaves V_0(N,1) "
         "unchanged and raises V_0(N,K) by exactly K-1 (N = 64, 256, 1024; K <= 8)")
    alpha = (-2, -1, 0, 1, 2)
    modes = (-1, 0, 1)
    n_seq = n_bad = 0
    frontier = [()]
    witness = None
    for Lq in range(1, 7):
        frontier = [s + (v,) for s in frontier for v in alpha]
        for seq in frontier:
            N = len(seq)
            dis = lag_dis_brute(seq, N)
            cnt = label_counts(seq, N)
            require(2 * sum(dis) == N * N - sum(v * v for v in cnt.values()), "lag identity")
            Vmin = min(N - cnt.get(h, 0) for h in modes)
            mx = max(dis)
            require(mx <= 2 * Vmin, "lag <= 2 * mode")
            ok = all(not (abs(seq[i]) == 2 and seq[i] == seq[i + 1]) for i in range(N - 1))
            if ok:
                require(2 * sum(dis) >= N * min(Vmin, N // 2), "averaged lag under orbit constraint")
                require(2 * mx >= min(Vmin, N // 2), "mode <= lag under orbit constraint")
            elif 2 * mx < min(Vmin, N // 2):
                n_bad += 1
                if witness is None:
                    witness = seq
            n_seq += 1
    require(witness == (-2, -2), "minimal unconstrained failure")
    emit("E4 lag identity 2 sum_r dis_r = N^2 - sum_c n_c^2 and (1/2)min(N m, floor(N/2)) <= max_r "
         "dis_r <= 2 N m: exhaustive over %d sequences on {-2..2} (b = 4) of length <= 6; the lower "
         "inequality needs the orbit fact that +-b/2 never repeats with the same sign (%d "
         "unconstrained failures, minimal %s)" % (n_seq, n_bad, str(witness)))


# ------------------------------------------------- F. literal ln 2 and pi
def ln2_taylor(G):
    """lo < 2^G ln 2 < hi from the unmodified Taylor series sum 1/(k 2^k)."""
    S = 0
    for k in range(1, G + 1):
        S += (1 << (G - k)) // k
    return S, S + G + 1


def ln2_atanh(G):
    """lo < 2^G ln 2 < hi from 2 atanh(1/3) = sum_{k odd} 2/(k 3^k)."""
    t = (1 << (G + 1)) // 3
    S = 0
    k = 1
    n = 0
    while t:
        S += t // k
        n += 1
        k += 2
        t //= 9
    return S, S + n + 1


def atan_inv(m, G):
    """(S, err): |2^G atan(1/m) - S| < err, alternating series of floored terms."""
    t = (1 << G) // m
    S = 0
    k = 0
    m2 = m * m
    while t:
        term = t // (2 * k + 1)
        S += term if k % 2 == 0 else -term
        k += 1
        t //= m2
    return S, k + 1


def pi_machin(G):
    s5, e5 = atan_inv(5, G)
    s239, e239 = atan_inv(239, G)
    S = 16 * s5 - 4 * s239
    E = 16 * e5 + 4 * e239
    return S - E, S + E


def pi_bbp(G):
    """lo < 2^G pi < hi from the unmodified four-term BBP series."""
    S = 0
    j = 0
    while 4 * j <= G:
        u = 1 << (G - 4 * j)
        S += (4 * u) // (8 * j + 1) - (2 * u) // (8 * j + 4) - u // (8 * j + 5) - u // (8 * j + 6)
        j += 1
    return S - 3 * j, S + j + 1


def bbp_coeff(j):
    return Fr(120 * j * j + 151 * j + 47, (2 * j + 1) * (4 * j + 3) * (8 * j + 1) * (8 * j + 5))


def taylor_coeff(n):
    return Fr(2, 2 * n - 1) + Fr(1, 2 * n)


def ln2_head_tail(n, Q):
    """Enclosure of 2^Q tau_n, tau_n = sum_{j>=1} 2^{-j}/(2n+j) (Taylor tail at row n)."""
    S = 0
    cnt = 0
    for j in range(1, Q + 8):
        S += (1 << Q) // ((1 << j) * (2 * n + j))
        cnt += 1
    return S, S + cnt + 2


BBP_CACHE = {}


def pi_head_tail(n, Q):
    """Enclosure of 2^Q tau_n, tau_n = sum_{t>=1} 16^{-t} c_{n+t} (BBP tail at row n)."""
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


def certify_rows(lo, hi, G, s, Q, nrows):
    """From lo < 2^G X < hi: certified R_n = floor(2^{sn} X + 1/2), n <= nrows."""
    half = 1 << (Q - 1)
    mask = (1 << Q) - 1
    R0 = None
    prev = None
    d, Y, clr = [], [], []
    width = 0
    for n in range(nrows + 1):
        t = G - Q - s * n
        require(t >= 16, "precision margin")
        a = lo >> t
        c = (hi >> t) + 1
        r1 = (a + half) >> Q
        require(r1 == ((c + half) >> Q), "certified nearest integer at row %d" % n)
        clr.append(min((a + half) - (r1 << Q), ((r1 + 1) << Q) - (c + half)))
        Y.append(a & mask)
        width = max(width, c - a)
        if prev is None:
            R0 = r1
        else:
            d.append(r1 - (prev << s))
        prev = r1
    return R0, d, Y, clr, width


def restore_heads(name, b, d, nh, H0, coeff, head_tail, Q):
    """Exact literal heads H_n = b H_{n-1} + coeff(n), rounded [H_n] = floor(H_n + 1/2);
    certified tail corrections s_n with R_n = [H_n] + s_n reproduce the anchors."""
    eps = []
    v = H0
    t = v + Fr(1, 2)
    k = t.numerator // t.denominator
    eps.append(v - k)
    dh = []
    for n in range(1, nh + 1):
        v = b * eps[-1] + coeff(n)
        t = v + Fr(1, 2)
        k = t.numerator // t.denominator
        dh.append(k)
        eps.append(v - k)
    sgn = []
    for n in range(nh + 1):
        tlo, thi = head_tail(n, Q)
        e = eps[n] + Fr(1, 2)
        z_lo = (e.numerator << Q) // e.denominator + tlo
        z_hi = -((-(e.numerator << Q)) // e.denominator) + thi
        s1 = z_lo >> Q
        require(s1 == (z_hi >> Q), name + ": certified restored-head rounding at row %d" % n)
        require(s1 in (0, 1), "restored correction in {0,1}")
        sgn.append(s1)
    for i in range(nh):
        require(dh[i] + sgn[i + 1] - b * sgn[i] == d[i], name + ": restored head = anchors at row %d" % i)
    cross = [n for n in range(nh + 1) if sgn[n]]
    ties = [n for n in range(nh + 1) if eps[n] == Fr(-1, 2)]
    differ = sum(1 for i in range(nh) if dh[i] != d[i])
    return cross, ties, differ


def literal_report(name, b, s, anchors, head, Nmax, Ns, nh):
    Q = 112
    nrows = Nmax + 64
    G = s * (nrows + 2) + Q + 64
    hs = adm_modes(b)
    cb = cb_value(b)
    encl = []
    for (aname, f) in anchors:
        lo, hi = f(G)
        require(lo < hi, "nonempty enclosure")
        encl.append((aname, lo, hi))
    lo = max(e[1] for e in encl)
    hi = min(e[2] for e in encl)
    require(lo < hi, name + ": anchor enclosures overlap")
    per = []
    for (aname, alo, ahi) in encl:
        R0, d, Y, clr, width = certify_rows(alo, ahi, G, s, Q, nrows)
        per.append((aname, R0, d, min(clr), ahi - alo))
    R0, d, Y, clr, width = certify_rows(lo, hi, G, s, Q, nrows)
    for (aname, aR0, ad, aclr, aw) in per:
        require(aR0 == R0 and ad == d, name + ": " + aname + " increments agree")
        require(aclr > 0, "positive clearance")
    blocks = []
    k = 0
    while (1 << k) <= nrows:
        lo_r, hi_r = (0 if k == 0 else 1 << (k - 1)), min(1 << k, nrows + 1)
        m = min(clr[lo_r:hi_r])
        blocks.append(str(Q - m.bit_length() + 1))
        k += 1
    for i in range(nrows):
        require(-(b // 2) <= d[i] <= b // 2, "increment range")
        if i + 1 < nrows:
            require(not (2 * abs(d[i]) == b and d[i] == d[i + 1]), "no repeated same-sign +-b/2")
    emit("F1 %s base %d: rows 0..%d; %s and %s each certify every nearest integer on their own "
         "(min clearance >= 2^-%d and 2^-%d; enclosure widths %d and %d units of 2^-%d), R_0 = %d, "
         "identical signed increments; joint clearance exponent by row block [2^(k-1),2^k): %s"
         % (name, b, nrows, per[0][0], per[1][0], Q - per[0][3].bit_length() + 1,
            Q - per[1][3].bit_length() + 1, per[0][4], per[1][4], G, R0, ",".join(blocks)))
    emit("F2 %s first 64 increments: %s" % (name, " ".join(str(v) for v in d[:64])))
    hname, H0, coeff, tail = head
    cross, ties, differ = restore_heads(name, b, d, nh, H0, coeff, tail, Q)
    emit("F3 %s literal %s heads, rows <= %d: exact rational heads plus certified tail corrections "
         "reproduce every increment; raw head rounding differs from the true rounding at rows %s "
         "(%d increments differ); exact half-integer heads at rows %s"
         % (name, hname, nh, cross, differ, ties))
    runs = {h: capped_runs(d, h) for h in hs}
    Kmax = 12
    for N in Ns:
        C, a0, ln = closed_arc_min(Y[:N], 1 << Q)
        slack = 2 * N * width
        Wlo = Fr(C - slack, 1 << Q)
        Whi = Fr(C + slack, 1 << Q)
        V1 = {}
        for h in hs:
            Vs = v_counts(runs[h], N, Kmax)
            V1[h] = Vs[0]
            for K in range(1, Kmax + 1):
                require(Whi <= Vs[K - 1] + N * cb * Fr(1, b ** K), "run-arc bound (literal)")
                require(Whi <= K * Vs[0] + K - 1 + N * cb * Fr(1, b ** K), "(1.1) literal")
        Vmin = min(V1.values())
        hmin = min(h for h in hs if V1[h] == Vmin)
        floor12 = min(Fr(1, 2 * b), Fr(Vmin * N - N, 2 * N * N) if Vmin >= 1 else Fr(0))
        require(Wlo >= N * floor12, "(1.2) literal")
        floor12 = min(Fr(1, b + 1), Fr(Vmin - 2, 2 * N) if Vmin >= 2 else Fr(0))
        require(Wlo >= N * floor12, "(1.2') literal")
        require(2 * b * b * Wlo >= N, "(1.2'') literal: Wlo >= N/(2b^2)")
        dis = lag_profile(d, N)
        cnt = label_counts(d, N)
        require(2 * sum(dis) == N * N - sum(v * v for v in cnt.values()), "lag identity literal")
        if N <= 256:
            require(dis == lag_dis_brute(d, N), "convolution = brute lag profile")
        mx = max(dis)
        rmx = dis.index(mx)
        require(mx <= 2 * Vmin and 2 * mx >= min(Vmin, N // 2), "lag/mode comparison literal")
        small = min(range(1, 33), key=lambda r: (Fr(dis[r], N - r), r))
        emit("F4 %s N=%d: counts %s; V_h(N,1) %s; 1000 m(N) = %d (h=%d); W_N in [%d,%d] so 1000 W/N in "
             "[%d,%d]; (1.1) all h, K <= 12; (1.2') floor 1000*min(1/(b+1),(m-2/N)/2) = %d; lag max_r dis_r "
             "= %d at r=%d (1000/N: %d); min over r <= 32 of 1000 dis_r/(N-r) = %d at r=%d"
             % (name, N, ",".join("%d:%d" % (c, cnt[c]) for c in sorted(cnt)),
                ",".join("%d:%d" % (h, V1[h]) for h in hs), milli(Fr(Vmin, N)), hmin,
                Wlo.numerator // Wlo.denominator, -((-Whi.numerator) // Whi.denominator),
                milli(frdiv(Wlo, N)), milli(frdiv(Whi, N)) + 1, milli(floor12), mx, rmx,
                milli(Fr(mx, N)), milli(Fr(dis[small], N - small)), small))
    cnt = {h: 0 for h in hs}
    mvals = []
    argm = []
    for N in range(1, Nmax + 1):
        v = d[N - 1]
        if v in cnt:
            cnt[v] += 1
        best = None
        for h in hs:
            a = Fr(N - cnt[h], N)
            if best is None or a < best[0]:
                best = (a, h)
        mvals.append(best[0])
        argm.append(best[1])
    switches = sum(1 for i in range(1, Nmax) if argm[i] != argm[i - 1])
    late = min(mvals[Nmax // 2 - 1:])
    nwin = 0
    k = 1
    while (1 << k) <= Nmax:
        N0, N1 = 1 << (k - 1), 1 << k
        mx_m = max(mvals[N0 - 1:N1])
        mx_a = []
        c2 = {h: 0 for h in hs}
        amax = {h: Fr(0) for h in hs}
        for N in range(1, N1 + 1):
            v = d[N - 1]
            if v in c2:
                c2[v] += 1
            if N >= N0:
                for h in hs:
                    amax[h] = max(amax[h], Fr(N - c2[h], N))
        mx_a = min(amax.values())
        require(mx_m >= min(Fr(1, 2), mx_a), "finite quantifier swap on literal window")
        nwin += 1
        k += 1
    longest = []
    for h in hs:
        best = (0, 0)
        for i in range(Nmax):
            if (i == 0 or d[i - 1] != h) and d[i] == h:
                require(runs[h][i] < nrows - i, "run ends inside the certified rows")
                if runs[h][i] > best[0]:
                    best = (runs[h][i], i)
        longest.append("%d:%d@%d" % (h, best[0], best[1]))
    emit("F5 %s all N <= %d: min over N in [%d,%d] of 1000 m(N) = %d; argmin-mode switches %d "
         "(allowed: m(N) >= 1/2 there); quantifier-swap inequality on %d dyadic windows; longest "
         "runs per mode (length@start) %s"
         % (name, Nmax, Nmax // 2, Nmax, milli(late), switches, nwin, ",".join(longest)))
    hsh = hashlib.sha256(",".join(str(v) for v in d[:Nmax]).encode()).hexdigest()
    emit("F6 %s increment stream Delta_0..Delta_%d sha256 %s" % (name, Nmax - 1, hsh))
    return (lo, hi, G, s)


def ln_int_bounds(p, q, G):
    """lo < 2^G ln(p/q) < hi for integers p > q > 0 via 2 atanh((p-q)/(p+q))."""
    require(p > q > 0, "p > q > 0")
    a = p - q
    d = p + q
    a2 = a * a
    d2 = d * d
    apow = a
    dpow = d
    S = 0
    k = 0
    while True:
        term = (apow << (G + 1)) // dpow
        if term == 0:
            break
        S += term // (2 * k + 1)
        k += 1
        apow *= a2
        dpow *= d2
    tail_hi = d2 // ((2 * k + 1) * (d2 - a2)) + 1
    return S, S + k + tail_hi + 1


def dual_unrelaxed_ln2(d_anchor, R0_anchor, nrows):
    """Exact rational simultaneous Taylor + atanh(1/3) unrelaxed rounding on rows 0..nrows."""
    H = Fr(0)
    A = Fr(0)
    m = 0
    p3 = 3
    Rs = []
    min_gap = None
    min_clr = None
    for n in range(nrows + 1):
        if n >= 1:
            H = 4 * H + taylor_coeff(n)
        beta = Fr(1, 2 * n + 1)
        pow4 = 4 ** n
        # Advance unmodified atanh(1/3) partial sum until tail < 1/(16384 * (2n+1))
        while True:
            sigma = Fr(9 * pow4, 4 * (2 * m + 1) * p3)
            if sigma * 16384 * (2 * n + 1) < 1:
                break
            A += Fr(2, (2 * m + 1) * p3)
            m += 1
            p3 *= 9
        T = pow4 * A
        gap = T - H
        require(gap > 0 and gap < beta, "ln2 dual: 0 < T_atanh - H_Tay < 1/(2n+1) at row %d" % n)
        if min_gap is None or gap < min_gap:
            min_gap = gap
        ilo = max(H, T)
        ihi = min(H + beta, T + sigma)
        require(ilo < ihi, "ln2 dual: Taylor and atanh intervals overlap at row %d" % n)
        tlo = ilo + Fr(1, 2)
        thi = ihi + Fr(1, 2)
        rlo = tlo.numerator // tlo.denominator
        rhi = thi.numerator // thi.denominator
        require(rlo == rhi, "ln2 dual: joint enclosure certifies R_n at row %d" % n)
        clr = min(tlo - rlo, (rlo + 1) - thi)
        require(clr > 0, "ln2 dual: positive clearance at row %d" % n)
        if min_clr is None or clr < min_clr:
            min_clr = clr
        Rs.append(rlo)
    require(Rs[0] == R0_anchor, "ln2 dual: R_0 matches anchor")
    for i in range(nrows):
        require(Rs[i + 1] - 4 * Rs[i] == d_anchor[i], "ln2 dual: Delta_%d matches anchor" % i)
    return m, min_gap, min_clr


def dual_unrelaxed_pi(d_anchor, R0_anchor, nrows):
    """Exact rational simultaneous BBP + Machin unrelaxed rounding on rows 0..nrows."""
    H = bbp_coeff(0)
    S5 = Fr(0)
    k5 = 0
    p5 = 5
    S239 = Fr(0)
    k239 = 0
    p239 = 239
    # Maintain k5 even (S5 < atan(1/5)) and k239 odd (S239 > atan(1/239)), so 16*S5 - 4*S239 < pi
    S239 += Fr(1, 239)
    k239 = 1
    p239 = 239 ** 3
    Rs = []
    min_gap = None
    min_clr = None
    for n in range(nrows + 1):
        if n >= 1:
            H = 16 * H + bbp_coeff(n)
        beta = Fr(1, 64 * (n + 1) * (n + 1))
        pow16 = 16 ** n
        while True:
            e5 = Fr(16 * pow16, (2 * k5 + 1) * p5)
            e239 = Fr(4 * pow16, (2 * k239 + 1) * p239)
            sigma = e5 + e239
            if sigma * 16384 * (n + 1) ** 3 < 1:
                break
            if e5 >= e239:
                S5 += Fr(1, (2 * k5 + 1) * p5) - Fr(1, (2 * k5 + 3) * p5 * 25)
                k5 += 2
                p5 *= 625
            else:
                S239 += -Fr(1, (2 * k239 + 1) * p239) + Fr(1, (2 * k239 + 3) * p239 * 239 * 239)
                k239 += 2
                p239 *= 239 ** 4
        T = pow16 * (16 * S5 - 4 * S239)
        gap = T - H
        require(gap > 0 and gap < beta, "pi dual: 0 < T_Machin - H_BBP < 1/(64(n+1)^2) at row %d" % n)
        if min_gap is None or gap < min_gap:
            min_gap = gap
        ilo = max(H, T)
        ihi = min(H + beta, T + sigma)
        require(ilo < ihi, "pi dual: BBP and Machin intervals overlap at row %d" % n)
        tlo = ilo + Fr(1, 2)
        thi = ihi + Fr(1, 2)
        rlo = tlo.numerator // tlo.denominator
        rhi = thi.numerator // thi.denominator
        require(rlo == rhi, "pi dual: joint enclosure certifies R_n at row %d" % n)
        clr = min(tlo - rlo, (rlo + 1) - thi)
        require(clr > 0, "pi dual: positive clearance at row %d" % n)
        if min_clr is None or clr < min_clr:
            min_clr = clr
        Rs.append(rlo)
    require(Rs[0] == R0_anchor, "pi dual: R_0 matches anchor")
    for i in range(nrows):
        require(Rs[i + 1] - 16 * Rs[i] == d_anchor[i], "pi dual: Delta_%d matches anchor" % i)
    return k5, k239, min_gap, min_clr


def section_f():
    for j in range(0, 1100):
        lit = Fr(4, 8 * j + 1) - Fr(2, 8 * j + 4) - Fr(1, 8 * j + 5) - Fr(1, 8 * j + 6)
        require(lit == bbp_coeff(j) and lit > 0, "literal BBP coefficient identity")
    emit("F0 literal BBP four-term coefficients equal the combined form for j < 1100")
    Ns = (256, 512, 1024, 2048, 4096, 8192)
    out = {}
    out["ln2"] = literal_report("ln2", 4, 2, (("Taylor", ln2_taylor), ("atanh(1/3)", ln2_atanh)),
                                ("Taylor", Fr(0), taylor_coeff, ln2_head_tail), 8192, Ns, 1024)
    out["pi"] = literal_report("pi", 16, 4, (("BBP", pi_bbp), ("Machin", pi_machin)),
                               ("BBP", bbp_coeff(0), bbp_coeff, pi_head_tail), 8192, Ns, 1024)
    # Simultaneous unrelaxed dual-series rational rounding check on growing prefixes
    lo_l, hi_l, G_l, s_l = out["ln2"]
    R0_l, d_l, _, _, _ = certify_rows(lo_l, hi_l, G_l, s_l, 112, 64)
    m_at, g_l, c_l = dual_unrelaxed_ln2(d_l, R0_l, 48)
    lo_p, hi_p, G_p, s_p = out["pi"]
    R0_p, d_p, _, _, _ = certify_rows(lo_p, hi_p, G_p, s_p, 112, 64)
    k5, k239, g_p, c_p = dual_unrelaxed_pi(d_p, R0_p, 32)
    emit("F3b simultaneous unrelaxed dual-series rounding: ln2 (rows 0..48, Taylor vs atanh(1/3), "
         "m_atanh=%d): 0 < T-H < 1/(2n+1) everywhere, min clr >= 1/%d; pi (rows 0..32, BBP vs Machin, "
         "k5=%d, k239=%d): 0 < T-H < 1/(64(n+1)^2) everywhere, min clr >= 1/%d"
         % (m_at, (c_l.denominator // c_l.numerator) + 1, k5, k239,
            (c_p.denominator // c_p.numerator) + 1))
    # F7: certified rational bounds on unconditional irrationality-measure rate constants
    G = 96
    l2_lo, l2_hi = ln2_taylor(G)
    l4_hi = 2 * l2_hi
    l16_hi = 4 * l2_hi
    _, l_mar_hi = ln_int_bounds(3574554, 1000000, G)
    _, l_gf72_hi = ln_int_bounds(3527898, 1000000, G)
    _, l_zz_hi = ln_int_bounds(7103206, 1000000, G)
    c_mar_v = Fr(1 << G, l_mar_hi)
    c_mar_w = Fr(1 << (2 * G), l4_hi * l_mar_hi)
    c_gf72_v = Fr(1 << G, l_gf72_hi)
    c_gf72_w = Fr(1 << (2 * G), l4_hi * l_gf72_hi)
    c_zz_v = Fr(1 << G, l_zz_hi)
    c_zz_w = Fr(1 << (2 * G), l16_hi * l_zz_hi)
    require(c_mar_v > Fr(785, 1000) and c_mar_w > Fr(566, 1000), "Marcovecchio rate floors")
    require(c_gf72_v > Fr(793, 1000) and c_gf72_w > Fr(572, 1000), "GF-72 rate floors")
    require(c_zz_v > Fr(510, 1000) and c_zz_w > Fr(183, 1000), "Zeilberger-Zudilin rate floors")
    emit("F7 certified unconditional rate floors (1000 * const): ln2 Marcovecchio (mu<3.574554) "
         "V/lnN>=%d, W/ln^2N>=%d; ln2 GF-72 (mu_2<=3.527898) V/lnN>=%d, W/ln^2N>=%d; pi "
         "Zeilberger-Zudilin (mu<=7.103206) V/lnN>=%d, W/ln^2N>=%d"
         % (milli(c_mar_v), milli(c_mar_w), milli(c_gf72_v), milli(c_gf72_w),
            milli(c_zz_v), milli(c_zz_w)))
    return out


# ------------------------------------------------- G. substitutes and barrier
def substitute(b, n0, a, h, L, tailq):
    """x_h = (a-1)/b^n0 + digits d = h mod (b-1) after n0, +1 at positions k^2+1 > n0,
    truncated at L digits plus 1/(tailq b^L)."""
    dg = h % (b - 1)
    num = a - 1
    for j in range(n0 + 1, L + 1):
        num = num * b + dg
    k = 1
    npert = 0
    while k * k + 1 <= L:
        p = k * k + 1
        if p > n0:
            num += b ** (L - p)
            npert += 1
        k += 1
    return num * tailq + 1, (b ** L) * tailq


def section_g(lit):
    for (name, b, s, n0, Lsub, radius_ok) in (
            ("ln2", 4, 2, 200, 4096 + 64, 2 * 28 * 201 * 201 * 3 ** 200 < 4 ** 200),
            ("pi", 16, 4, 80, 2048 + 64, 2 * 1024 * 64 ** 3 * 16 ** 63 < 16 ** 80)):
        require(radius_ok, name + ": 2 b^-n0 lies inside the BA-294 local radius")
        lo, hi, G, s0 = lit[name]
        a = lo >> (G - s * n0)
        require(a == (hi >> (G - s * n0)), "floor(b^n0 X) certified")
        modes = adm_modes(b)
        Nmax = Lsub - 64
        worst = Fr(0)
        worst_lag = Fr(0)
        worst_w = Fr(0)
        rows = []
        for h in modes:
            P, q = substitute(b, n0, a, h, Lsub, 7)
            scale = b ** (Lsub - n0) * 7
            require((a - 1) * scale < P < a * scale, "(a-1)/b^n0 < x_h < a/b^n0 <= X")
            rs, Es, d = orbit(P, q, b, Nmax + 2)
            cnt = 0
            for N in range(1, Nmax + 1):
                if d[N - 1] != h:
                    cnt += 1
                require(cnt <= n0 + 2 * isqrt(N) + 2, "V_h(N,1;x_h) <= n0 + 2 sqrt(N) + 2")
            V = mismatch_count(d, h, Nmax)
            others = min(mismatch_count(d, h2, Nmax) for h2 in modes if h2 != h) if len(modes) > 1 else Nmax
            worst = max(worst, Fr(V, Nmax))
            dis = lag_profile(d, Nmax)
            require(max(dis) <= 2 * V, "lag route on x_h bounded by 2 V_h(N,1;x_h)")
            worst_lag = max(worst_lag, Fr(max(dis), Nmax))
            C, a0, ln = closed_arc_min(rs[:Nmax], q)
            worst_w = max(worst_w, Fr(C, q * Nmax))
            rows.append("%d:%d/%d" % (h, milli(Fr(V, Nmax)), milli(Fr(others, Nmax))))
        emit("G1 %s: 0 < X - x_h < 2 %d^-%d inside the BA-294 radius; x_0 is the registered fixed "
             "example; for every mode h, V_h(N,1;x_h) <= %d + 2 sqrt(N) + 2 for all N <= %d; "
             "1000 a_h(%d;x_h) / 1000 min_{h'!=h} a_h'(%d;x_h): %s; max_h 1000 max_r dis_r/N = %d "
             "(lag route); max_h 1000 W_N/N = %d at N = %d"
             % (name, b, n0, n0, Nmax, Nmax, Nmax, ",".join(rows), milli(worst_lag), milli(worst_w),
                Nmax))
    for b in (4, 16):
        L = (4096 if b == 4 else 2048) + 64
        Ns_g2 = (256, 512, 1024, 2048, 4096) if b == 4 else (256, 512, 1024, 2048)
        jump = 1 if b == 4 else 8
        out = []
        for h in (0, 1):
            dg = h % (b - 1)
            pert = set()
            p = 3
            while p <= L:
                pert.add(p)
                p += p.bit_length()
            num = 0
            for pos in range(1, L + 1):
                num = num * b + (dg + jump if pos in pert else dg)
            q = (b ** L) * 7
            rs, Es, d = orbit(num * 7 + 1, q, b, L - 8)
            run = capped_runs(d, h)
            worst = 0
            for i in range(1, L - 80):
                if d[i - 1] != h and d[i] == h:
                    worst = max(worst, run[i] - i.bit_length())
            require(worst <= 3, "every run of mode h at position n has length <= bitlen(n) + 3")
            row = []
            prevW = None
            for N in Ns_g2:
                V = mismatch_count(d, h, N)
                C, a0, ln = closed_arc_min(rs[:N], q)
                W = Fr(C, q)
                lg = N.bit_length() - 1
                if prevW is not None:
                    require(frdiv(W, N) < prevW, "W/N decreases")
                prevW = frdiv(W, N)
                row.append("N=%d:a=%d,W/N=%d,W/log2(N)^2=%d" % (N, milli(Fr(V, N)), milli(frdiv(W, N)),
                                                               milli(frdiv(W, lg * lg))))
            out.append("h=%d (max run excess over bitlen %d) " % (h, worst) + ";".join(row))
        emit("G2 per-position barrier, b=%d, sparse changes with gaps bitlen(p): " % b + " | ".join(out))


# ------------------------------------------------- H. Baker slopes
def section_h():
    G = 256
    pl, ph = pi_machin(G)
    ll, lh = ln2_taylor(G)
    PI = (Fr(pl, 1 << G), Fr(ph, 1 << G))
    L2 = (Fr(ll, 1 << G), Fr(lh, 1 << G))
    require(PI[0] > 3 and PI[1] < 4 and L2[0] > 0 and L2[1] < 1, "enclosures")
    require(-(PI[0] * L2[0]) < 0, "det [[0, ln 2], [pi, 0]] = -pi ln 2 < 0")
    n = 0
    signs = {}
    for b in (2, 4, 10, 16):
        for order in ("pi,ln2", "ln2,pi"):
            for h in range(0, 9):
                if order == "pi,ln2":
                    vec = (0, b ** h, -1)
                    lo = b ** h * PI[0] - L2[1]
                    hi = b ** h * PI[1] - L2[0]
                else:
                    vec = (0, -1, b ** h)
                    lo = b ** h * L2[0] - PI[1]
                    hi = b ** h * L2[1] - PI[0]
                require(vec[1] != 0 and vec[2] != 0, "both logarithms present")
                require(lo > 0 or hi < 0, "slope enclosure excludes 0")
                signs[(b, order, h)] = 1 if lo > 0 else -1
                n += 1
    neg = sum(1 for v in signs.values() if v < 0)
    require(signs[(2, "ln2,pi", 0)] < 0 and signs[(2, "ln2,pi", 3)] > 0, "sign change of 2^h ln 2 - pi")
    require(PI[0] + L2[0] > Fr(383, 100) and PI[1] + L2[1] < Fr(384, 100), "pi + ln 2 in (3.83, 3.84)")
    emit("H1 Baker slopes: %d cases b in {2,4,10,16} x both orders x lag h = 0..8; coefficient vectors "
         "(0,b^h,-1) and (0,-1,b^h) over (1,pi,ln 2) have both logarithmic coordinates nonzero; "
         "enclosures exclude 0 (%d negative slopes); pi+ln2 in (3.83,3.84); i pi and ln 2 independent "
         "over Q by real and imaginary parts (determinant -pi ln 2 < 0)" % (n, neg))
    nrel = 0
    for a1 in range(-64, 65):
        for a2 in range(-64, 65):
            if a1 == 0 and a2 == 0:
                continue
            lo = (a1 * PI[0] if a1 >= 0 else a1 * PI[1]) + (a2 * L2[0] if a2 >= 0 else a2 * L2[1])
            hi = (a1 * PI[1] if a1 >= 0 else a1 * PI[0]) + (a2 * L2[1] if a2 >= 0 else a2 * L2[0])
            fl = lo.numerator // lo.denominator
            require(hi < fl + 1 and lo > fl, "no integer in the enclosure of a1 pi + a2 ln 2")
            nrel += 1
    emit("H2 finite consistency only: %d pairs (a1,a2) != 0 with |a1|,|a2| <= 64 give a1 pi + a2 ln 2 "
         "outside Z; pi + ln 2 is a linear form (Baker), pi ln 2 is not (outside Theorem 11.1)" % nrel)


def main():
    section_a()
    section_b()
    section_c()
    section_d()
    section_e()
    lit = section_f()
    section_g(lit)
    section_h()
    digest = hashlib.sha256("\n".join(LINES).encode()).hexdigest()
    emit("summary sha256 of preceding lines %s" % digest)


if __name__ == "__main__":
    main()
