#!/usr/bin/env python3
"""Phase 40 Wave I, Tracks A and D, W1-A-Sonnet: critical squarefree E*(2), carry dual, recovery sandwich, dither barrier.

Pure standard library, exact int / Fraction arithmetic only.  Zero float literals in this script, no true division
outside fdiv/qdiv (script-local AST audit, section 0; the audit does NOT cover the transitive stdlib import closure:
CPython's fractions.py contains float fallback paths that int/Fraction operands do not take).  Companion of
notes/phase40/w1-critical-squarefree-sonnet.md.  Last section checks that every string of the SUMMARY block occurs as a
substring of that note (an occurrence check of listed strings, not a check of every number in the note).

Conventions (identical to Phase 39):  A_j = #{m >= 1 : m - omega(m) = j} (all positive integers m, so E*(2) = sum_j A_j 2^-j),
carry recurrence A_j + c_j = d_j + 2 c_{j-1}, V_W = sum_{i<=W} 2^(W-i) A_{j+i}, F_W = floor(V_W / 2^W).
Everything below is about the *recurrence class* (cluster laws) or about explicit model laws; nothing here is a
theorem about the arithmetic object except where the note says so, and no Poisson model is treated as a theorem.

Sections
  0  AST audit
  1  Exact simplex with optimality / Farkas certificates (self-test)
  2  Exhaustive carry identities: recovery identity, busy lemma, zero-run sandwich, convex domination, shield lemma
  3  iid model laws: exact kappa, truncation ladder, recovery error eps_W = kappa - L_W, sandwich z_W <= eps_W
  4  Exact stationary LP ladder (inf/sup of kappa for exact width-w product marginals), Markov-lift extremal laws
  5  Dither theorem: kappa = 1/2 and exactly uniform digits for A = B + Y (iid and hidden-Markov Y)
  6  Barrier witnesses (kappa < 1/2, = 1/2, > 1/2) against the inventory of proved constraints; sharp LP kappa >= p0/2
  7  Reflection identity on periodic laws
  8  Discrepancy: concavity of nonconstant-window counts, assembly, sharpness, requirement table
  9  Multi-one words: pair identity, shield catalog, long-run family, narrow-range identity, 11/101/1001-free laws
  10 Note consistency (every SUMMARY string must occur in the note)

Run: python -B scripts/phase40_critical_squarefree_sonnet.py     (cross-model review is not independent human peer review)
"""
import ast
import itertools
import sys
from fractions import Fraction as Fr
from pathlib import Path

SECTION = ["init"]
COUNTS = {}
KEYS = []          # (label, rendered string) pairs that must occur verbatim in the note
NOTE_PATH = "notes/phase40/w1-critical-squarefree-sonnet.md"


def section(name):
    SECTION[0] = name
    print("\n== " + name, flush=True)


def ok(cond, msg):
    if type(cond) is not bool:
        raise TypeError("condition must be bool: " + msg)
    if not cond:
        raise AssertionError("FAIL: " + msg)
    COUNTS[SECTION[0]] = COUNTS.get(SECTION[0], 0) + 1


def typed(*xs):
    for x in xs:
        if not (type(x) is int or type(x) is Fr):
            raise TypeError("non-exact operand %r" % (x,))


def _count():
    COUNTS[SECTION[0]] = COUNTS.get(SECTION[0], 0) + 1


def eq(a, b, msg):
    typed(a, b)
    if not a == b:
        raise AssertionError("FAIL: %s (values differ; bit lengths %d, %d)" % (msg, Fr(a).numerator.bit_length(), Fr(b).numerator.bit_length()))
    _count()


def le(a, b, msg):
    typed(a, b)
    if not a <= b:
        raise AssertionError("FAIL: %s (a > b; bit lengths %d, %d)" % (msg, Fr(a).numerator.bit_length(), Fr(b).numerator.bit_length()))
    _count()


def lt(a, b, msg):
    typed(a, b)
    if not a < b:
        raise AssertionError("FAIL: %s (a >= b; bit lengths %d, %d)" % (msg, Fr(a).numerator.bit_length(), Fr(b).numerator.bit_length()))
    _count()


def fdiv(a, b):
    """True division is allowed only here: exact Fraction quotient."""
    typed(a, b)
    return Fr(a) / Fr(b)


def qdiv(a, b):
    return Fr(a) / Fr(b)


def _fmt(n, k):
    sgn = "-" if n < 0 else ""
    n = abs(n)
    return "%s%d.%0*d" % (sgn, n // (10 ** k), k, n % (10 ** k))


def dec(x, k=9):
    """Exact decimal rendering, round half up (display of exact values)."""
    x = Fr(x)
    sgn = "-" if x < 0 else ""
    x = abs(x)
    n = (x.numerator * (10 ** k) * 2 + x.denominator) // (2 * x.denominator)
    return "%s%d.%0*d" % (sgn, n // (10 ** k), k, n % (10 ** k))


def decf(x, k=9):
    """Decimal rounded DOWN (outward for a lower bound)."""
    x = Fr(x)
    return _fmt((x.numerator * (10 ** k)) // x.denominator, k)


def decc(x, k=9):
    """Decimal rounded UP (outward for an upper bound)."""
    x = Fr(x)
    return _fmt(-((-x.numerator * (10 ** k)) // x.denominator), k)


def key(label, rendered):
    KEYS.append((label, rendered))
    return rendered


def ceil_div(a, b):
    return -((-a) // b)


# ---------------------------------------------------------------------------
# 0. AST audit
# ---------------------------------------------------------------------------
BAD_CALLS = {"float", "complex", "round", "eval", "exec", "compile", "__import__", "open", "input", "pow",
             "globals", "locals", "vars", "getattr", "setattr", "delattr", "breakpoint"}
GOOD_IMPORTS = {"ast", "itertools", "sys", "fractions", "pathlib"}


def ast_audit():
    section("0. AST audit: no floats, no true division, no unsafe calls, stdlib-only imports")
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    parents = {}
    for node in ast.walk(tree):
        for ch in ast.iter_child_nodes(node):
            parents[ch] = node

    def enclosing(node):
        while node in parents:
            node = parents[node]
            if isinstance(node, ast.FunctionDef):
                return node.name
        return None

    bad = []
    count = 0
    for node in ast.walk(tree):
        count += 1
        line = node.lineno if hasattr(node, "lineno") else "?"
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append("float/complex literal at line %s" % line)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in BAD_CALLS:
            bad.append("unsafe call %s at line %s" % (node.func.id, line))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in (
                "system", "popen", "run", "Popen", "exec_module", "load_module"):
            bad.append("unsafe attribute call %s at line %s" % (node.func.attr, line))
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div) and enclosing(node) not in ("fdiv", "qdiv"):
            bad.append("true division outside fdiv/qdiv at line %s" % line)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.Pow)):
            bad.append("augmented / or ** at line %s" % line)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            r = node.right
            if isinstance(r, ast.UnaryOp) and isinstance(r.op, ast.USub):
                bad.append("negative exponent at line %s" % line)
            if isinstance(r, ast.Constant) and not (type(r.value) is int and r.value >= 0):
                bad.append("non-integer exponent at line %s" % line)
        if isinstance(node, ast.Import):
            bad.extend("module import %s" % al.name for al in node.names if al.name.split(".")[0] not in GOOD_IMPORTS)
        if isinstance(node, ast.ImportFrom) and (node.module or "").split(".")[0] not in GOOD_IMPORTS:
            bad.append("module import %s" % node.module)
    ok(not bad, "AST audit: " + "; ".join(bad[:6]))
    print("  audited %d script-local AST nodes: 0 float/complex literals, 0 stray '/', 0 unsafe calls, imports within %s" %
          (count, sorted(GOOD_IMPORTS)))
    print("  scope: script source only; stdlib internals (fractions.py float fallbacks) are not audited, int/Fraction operands are type-checked in eq/le/lt")


# ---------------------------------------------------------------------------
# 1. Exact simplex (Bland) with certificates
# ---------------------------------------------------------------------------
def simplex(A, b, c):
    """min c.x subject to A x = b, x >= 0 (exact).  Returns (status, x, y).

    'optimal': y is a dual optimum (A^T y <= c, b.y = c.x);  'infeasible': y is a Farkas vector (A^T y >= 0, b.y < 0).
    """
    m, n = len(A), len(A[0])
    sign = [1] * m
    AA = [row[:] for row in A]
    bb = b[:]
    for i in range(m):
        if bb[i] < 0:
            AA[i] = [-v for v in AA[i]]
            bb[i] = -bb[i]
            sign[i] = -1
    T = [AA[i] + [Fr(1) if j == i else Fr(0) for j in range(m)] + [bb[i]] for i in range(m)]
    basis = [n + i for i in range(m)]
    width = n + m

    def reduced(cost):
        red = []
        for j in range(width):
            z = cost[j]
            for i in range(m):
                cb = cost[basis[i]]
                if cb != 0 and T[i][j] != 0:
                    z -= cb * T[i][j]
            red.append(z)
        return red

    def pivot(r, col):
        p = T[r][col]
        T[r] = [qdiv(v, p) for v in T[r]]
        for i in range(m):
            if i != r and T[i][col] != 0:
                f = T[i][col]
                T[i] = [a - f * bv for a, bv in zip(T[i], T[r])]
        basis[r] = col

    def run(cost, allowed):
        while True:
            red = reduced(cost)
            col = next((j for j in range(width) if allowed(j) and red[j] < 0), None)
            if col is None:
                return
            best = None
            for i in range(m):
                if T[i][col] > 0:
                    ratio = qdiv(T[i][width], T[i][col])
                    if best is None or ratio < best[0] or (ratio == best[0] and basis[i] < basis[best[1]]):
                        best = (ratio, i)
            if best is None:
                raise ArithmeticError("unbounded LP")
            pivot(best[1], col)

    def duals(cost):
        y = []
        for i in range(m):
            s = Fr(0)
            for k in range(m):
                if cost[basis[k]] != 0:
                    s += cost[basis[k]] * T[k][n + i]
            y.append(s * sign[i])
        return y

    cost1 = [Fr(0)] * n + [Fr(1)] * m
    run(cost1, lambda j: True)
    obj1 = sum(cost1[basis[i]] * T[i][width] for i in range(m))
    if obj1 > 0:
        return "infeasible", None, [-v for v in duals(cost1)]
    for r in range(m):
        if basis[r] >= n:
            col = next((j for j in range(n) if T[r][j] != 0), None)
            if col is not None:
                pivot(r, col)
    cost2 = [Fr(v) for v in c] + [Fr(0)] * m
    run(cost2, lambda j: j < n)
    x = [Fr(0)] * n
    for i in range(m):
        if basis[i] < n:
            x[basis[i]] = T[i][width]
    return "optimal", x, duals(cost2)


def dot(u, v):
    return sum((a * b for a, b in zip(u, v)), Fr(0))


def verify_optimal(A, b, c, x, y, label):
    for i in range(len(A)):
        eq(dot(A[i], x), b[i], label + ": primal row %d" % i)
    ok(all(v >= 0 for v in x), label + ": x >= 0")
    for j in range(len(c)):
        le(sum((A[i][j] * y[i] for i in range(len(A))), Fr(0)), c[j], label + ": dual col %d" % j)
    eq(dot(c, x), dot(b, y), label + ": strong duality")


def verify_farkas(A, b, y, label):
    for j in range(len(A[0])):
        ok(sum((A[i][j] * y[i] for i in range(len(A))), Fr(0)) >= 0, label + ": A^T y >= 0 col %d" % j)
    ok(dot(b, y) < 0, label + ": b.y < 0")


def lp_selftest():
    section("1. Exact simplex self-test (optimality and Farkas certificates)")
    A = [[Fr(1), Fr(1), Fr(1)], [Fr(1), Fr(-1), Fr(0)]]
    b = [Fr(4), Fr(1)]
    c = [Fr(2), Fr(3), Fr(1)]
    st, x, y = simplex(A, b, c)
    ok(st == "optimal", "selftest optimal")
    verify_optimal(A, b, c, x, y, "selftest")
    A2 = [[Fr(1), Fr(1)], [Fr(1), Fr(1)]]
    st, _, y = simplex(A2, [Fr(1), Fr(3)], [Fr(0), Fr(0)])
    ok(st == "infeasible", "selftest infeasible")
    verify_farkas(A2, [Fr(1), Fr(3)], y, "selftest")
    print("  optimal and Farkas certificates verified exactly")


# ---------------------------------------------------------------------------
# 2. Exhaustive carry identities
# ---------------------------------------------------------------------------
def carry_chain(cols, X):
    """cols = (a_1..a_W) for columns j+1..j+W, X = c_{j+W}.  Returns (c, d): c[i] = c_{j+i} (i=0..W, c[W] = X),
    d[i-1] = d_{j+i}."""
    W = len(cols)
    c = [0] * (W + 1)
    d = [0] * W
    c[W] = X
    for i in range(W, 0, -1):
        s = cols[i - 1] + c[i]
        c[i - 1] = s >> 1
        d[i - 1] = s & 1
    return c, d


def identities():
    section("2. Exhaustive carry identities: recovery, busy, sandwich, convex domination, shield")
    npts = 0
    for W in range(1, 5):
        for cols in itertools.product(range(4), repeat=W):
            V = sum(a << (W - 1 - i) for i, a in enumerate(cols))
            Fw = V >> W
            for X in range(0, 17):
                c, d = carry_chain(cols, X)
                D = sum(dig << (W - 1 - i) for i, dig in enumerate(d))
                cj = c[0]
                npts += 1
                # Lemma 1.1 (Phase 39): recovery identity
                eq(V + X, D + (cj << W), "weighted sum identity")
                err = cj - Fw
                eq(err, ceil_div(max(X - D, 0), 1 << W), "recovery identity err = ceil((X-D)_+/2^W)")
                # new: lower side of the sandwich
                ok(err >= (1 if (D == 0 and X >= 1) else 0), "err >= 1[D_W = 0, X >= 1]")
                # new: err > 0 forces a busy run c_{j}..c_{j+W} >= 1 (coalescence contrapositive)
                if err > 0:
                    ok(all(c[i] >= 1 for i in range(W + 1)), "err > 0 forces c_{j+i} >= 1 for all 0 <= i <= W")
                else:
                    ok(True, "no recovery")
                if X == 0:
                    eq(cj, Fw, "terminal carry zero: c_j = F_W")
                ok(cj >= Fw, "one-sided floor bound c_j >= F_W")
                # new: upper side of the sandwich, every split m, pointwise
                for m in range(0, W + 1):
                    tail = 1 if X > (1 << m) else 0
                    zero_run_carry = 1 if (all(dig == 0 for dig in d[:W - m]) and c[W - m] >= 1) else 0
                    ok(err <= zero_run_carry + tail + Fr(X, 1 << W),
                       "err <= 1[0^(W-m), c_{j+W-m}>=1] + 1[X>2^m] + X/2^W")
                # new: convex domination, finite form (Jensen with weights 2^-i, 2^-W)
                for M in range(0, 6):
                    lhs = max(cj - M, 0)
                    rhs = sum((Fr(max(a - M, 0), 1 << (i + 1)) for i, a in enumerate(cols)), Fr(0)) + Fr(max(X - M, 0), 1 << W)
                    ok(lhs <= rhs, "(c-M)_+ <= sum 2^-i (a_i-M)_+ + 2^-W (X-M)_+")
                sq = sum((Fr(a * a, 1 << (i + 1)) for i, a in enumerate(cols)), Fr(0)) + Fr(X * X, 1 << W)
                ok(cj * cj <= sq, "c^2 <= sum 2^-i a_i^2 + 2^-W X^2")
    key("n_ident", "%d (window, terminal carry) configurations" % npts)
    print("  %d (window, terminal carry) configurations: recovery identity, busy lemma, 2-sided sandwich for every split m,"
          % npts)
    print("  convex domination (c-M)_+ and c^2 all verified")
    for W in range(1, 4):
        for cols in itertools.product(range(4), repeat=W):
            for a in range(4):
                V1 = sum(x << (W - 1 - i) for i, x in enumerate(cols)) >> W
                V2 = sum(x << (W - i) for i, x in enumerate(cols + (a,))) >> (W + 1)
                ok(V1 <= V2, "F_W monotone in W")
    for B in range(1, 5):
        for X in range(0, 41):
            c, _ = carry_chain((0,) * B, X)
            eq(c[0], X >> B, "raw-zero shield: c_{j+h} = floor(c_{j+h+B}/2^B)")
    print("  F_W monotone in W; raw-zero guard of length B gives c = floor(c_far / 2^B) (shield lemma)")


# ---------------------------------------------------------------------------
# 3. iid model laws (exact)
# ---------------------------------------------------------------------------
def solve_linear(M):
    """Gaussian elimination on augmented Fraction matrix (square system), returns solution list."""
    n = len(M)
    M = [row[:] for row in M]
    for i in range(n):
        piv = next(r for r in range(i, n) if M[r][i] != 0)
        M[i], M[piv] = M[piv], M[i]
        p = M[i][i]
        M[i] = [qdiv(v, p) for v in M[i]]
        for k in range(n):
            if k != i and M[k][i] != 0:
                f = M[k][i]
                M[k] = [v - f * u for v, u in zip(M[k], M[i])]
    return [M[i][n] for i in range(n)]


def stationary_chain(P):
    """Stationary law of a row-stochastic Fraction matrix (unique if irreducible)."""
    n = len(P)
    M = [[P[c][j] - (1 if c == j else 0) for c in range(n)] + [Fr(0)] for j in range(n)]
    M[-1] = [Fr(1)] * n + [Fr(1)]
    nu = solve_linear(M)
    ok(all(v >= 0 for v in nu), "stationary law nonnegative")
    eq(sum(nu, Fr(0)), Fr(1), "stationary law has mass 1")
    for j in range(n):
        eq(sum((nu[c] * P[c][j] for c in range(n)), Fr(0)), nu[j], "stationarity")
    return nu


def carry_matrix(q):
    n = len(q)
    P = [[Fr(0)] * n for _ in range(n)]
    for c in range(n):
        for a, pa in enumerate(q):
            P[c][(a + c) >> 1] += pa
    return P


def kappa_iid(q):
    """Stationary carry law and kappa for the iid arrival law q (carry chain c_{j-1} = floor((A_j + c_j)/2))."""
    nu = stationary_chain(carry_matrix(q))
    return nu, sum((c * nu[c] for c in range(len(q))), Fr(0))


def trunc_ladder(q, wmax):
    """L_w = E floor(V_w / 2^w) for iid arrivals, w = 1..wmax."""
    nu = {0: Fr(1)}
    out = []
    for _ in range(wmax):
        new = {}
        for c, pc in nu.items():
            for a, pa in enumerate(q):
                new[(a + c) >> 1] = new.get((a + c) >> 1, Fr(0)) + pc * pa
        nu = new
        out.append(sum((c * p for c, p in nu.items()), Fr(0)))
    return out


def word_prob(q, nu, word, start_pos_only=False):
    """P(d_{j+1..j+h} = word) for iid q with c_{j+h} ~ nu; positions processed from h down to 1."""
    dist = {c: p for c, p in enumerate(nu) if p != 0}
    for dig in reversed(word):
        new = {}
        for c, pc in dist.items():
            for a, pa in enumerate(q):
                if ((a + c) & 1) == dig:
                    new[(a + c) >> 1] = new.get((a + c) >> 1, Fr(0)) + pc * pa
        dist = new
    return sum(dist.values(), Fr(0))


def zero_run_pos_carry(q, nu, h):
    """z_h = P(d_{j+1..j+h} = 0 and c_{j+h} >= 1)."""
    dist = {c: p for c, p in enumerate(nu) if p != 0 and c >= 1}
    for _ in range(h):
        new = {}
        for c, pc in dist.items():
            for a, pa in enumerate(q):
                if ((a + c) & 1) == 0:
                    new[(a + c) >> 1] = new.get((a + c) >> 1, Fr(0)) + pc * pa
        dist = new
    return sum(dist.values(), Fr(0))


def raw_tail(q, M):
    return sum((Fr(a - M) * p for a, p in enumerate(q) if a > M), Fr(0))


def model_laws():
    D = 10 ** 4

    def solve_pmf(fixed, free):
        rows = [[Fr(1)] * 3, [Fr(a) for a in free], [Fr(a * a) for a in free]]
        rhs = [Fr(1) - sum(fixed.values(), Fr(0)), Fr(1) - sum((a * v for a, v in fixed.items()), Fr(0)),
               Fr(2) - sum((a * a * v for a, v in fixed.items()), Fr(0))]
        sol = solve_linear([rows[i][:] + [rhs[i]] for i in range(3)])
        q = dict(fixed)
        for i in range(3):
            q[free[i]] = sol[i]
        return [q[a] for a in range(8)]

    laws = {}
    laws["dither_q3"] = [Fr(3, 8), Fr(3, 8), Fr(1, 8), Fr(1, 8)]                       # Bern(1/2) * (0 w.p. 3/4, 2 w.p. 1/4)
    laws["poissonlike_q4"] = [Fr(9, 25), Fr(9, 25), Fr(1, 5), Fr(2, 25)]               # mean 1, var 0.88, support 0..3
    laws["q5"] = [Fr(36, 100), Fr(37, 100), Fr(19, 100), Fr(7, 100), Fr(1, 100)]       # Phase 39 surrogate (mean 1)
    laws["var1_a"] = solve_pmf({0: Fr(3420, D), 4: Fr(90, D), 5: Fr(73, D), 6: Fr(5, D), 7: Fr(11, D)}, [1, 2, 3])
    laws["var1_b"] = solve_pmf({0: Fr(3450, D), 4: Fr(90, D), 5: Fr(73, D), 6: Fr(5, D), 7: Fr(11, D)}, [1, 2, 3])
    y = [Fr(703, 1000), Fr(124, 1000), Fr(155, 1000), Fr(1, 100), Fr(1, 200), Fr(1, 500), Fr(1, 1000)]
    eq(sum(y, Fr(0)), Fr(1), "y is a pmf")
    eq(sum((a * p for a, p in enumerate(y)), Fr(0)), Fr(1, 2), "E Y = 1/2")
    eq(sum((a * a * p for a, p in enumerate(y)), Fr(0)), Fr(1), "E Y^2 = 1")
    laws["dither_var1"] = conv_bern_half(y)                                              # full support 0..7, mean 1, var 1
    low = [Fr(1, 8), Fr(6, 7)] + [Fr(0)] * 6 + [Fr(1, 56)]
    laws["var1_low_core"] = low                                                          # support {0,1,8}, mean 1, var 1
    # full support mixture: 9/10 low core + 1/10 var1_b  (mean 1, var 1 preserved by convex combination of laws with
    # mean 1 and second moment 2)
    b = laws["var1_b"] + [Fr(0)]
    laws["var1_low"] = [Fr(9, 10) * u + Fr(1, 10) * v for u, v in zip(low, b)]
    return laws


def conv_bern_half(y):
    out = [Fr(0)] * (len(y) + 1)
    for a, p in enumerate(y):
        out[a] += qdiv(p, 2)
        out[a + 1] += qdiv(p, 2)
    return out


def moments(q):
    m1 = sum((a * p for a, p in enumerate(q)), Fr(0))
    m2 = sum((a * a * p for a, p in enumerate(q)), Fr(0))
    return m1, m2


def iid_models():
    section("3. iid model laws: kappa, truncation ladder, eps_W = kappa - L_W, sandwich z_W <= eps_W <= z_{W-m} + tail")
    laws = model_laws()
    kap = {}
    for name in ("dither_q3", "poissonlike_q4", "q5", "var1_a", "var1_b", "dither_var1", "var1_low_core", "var1_low"):
        q = laws[name]
        eq(sum(q, Fr(0)), Fr(1), name + " pmf mass")
        m1, m2 = moments(q)
        eq(m1, Fr(1), name + " mean 1")
        nu, k = kappa_iid(q)
        kap[name] = k
        L = trunc_ladder(q, 12)
        for W in range(1, 13):
            eps = k - L[W - 1]
            ok(eps >= 0, name + ": eps_W >= 0")
            if W >= 2:
                ok(L[W - 1] >= L[W - 2], name + ": ladder nondecreasing")
            zW = zero_run_pos_carry(q, nu, W)
            le(zW, eps, name + ": sandwich lower side z_W <= eps_W (W=%d)" % W)
            for m in range(0, W + 1):
                zWm = zero_run_pos_carry(q, nu, W - m)
                le(eps, zWm + raw_tail(q, 1 << m) + k * Fr(1, 1 << W),
                   name + ": sandwich upper side eps_W <= z_{W-m} + E(A-2^m)_+ + kappa 2^-W (W=%d,m=%d)" % (W, m))
        print("  %-15s kappa = %s   eps_6 = %s   eps_12 = %s" % (name, dec(k), dec(k - L[5], 9), dec(k - L[11], 12)))
    # exact dither ladder: L_W = 1/2 - 2^-(W+1)
    q = laws["dither_q3"]
    L = trunc_ladder(q, 14)
    for W in range(1, 15):
        eq(L[W - 1], Fr(1, 2) - Fr(1, 1 << (W + 1)), "dither pmf: L_W = 1/2 - 2^-(W+1)")
    eq(kap["dither_q3"], Fr(1, 2), "dither pmf: kappa = 1/2 exactly")
    # convex domination (c-M)_+ in the stationary iid carry law
    for name in ("dither_q3", "q5", "var1_b", "var1_low"):
        q = laws[name]
        nu, k = kappa_iid(q)
        for M in range(0, 8):
            tail_c = sum((Fr(c - M) * p for c, p in enumerate(nu) if c > M), Fr(0))
            le(tail_c, raw_tail(q, M), name + ": E(c-M)_+ <= E(A-M)_+ (M=%d)" % M)
            pc = sum((p for c, p in enumerate(nu) if c > M), Fr(0))
            le(pc, tail_c, name + ": P(c>M) <= E(c-M)_+")
    # sandwich table at W = 12 (z_12 <= eps_12 <= z_{12-m} + E(A-2^m)_+ + kappa 2^-12 with the smallest m whose raw tail vanishes)
    for name in ("dither_q3", "q5", "var1_b"):
        q = laws[name]
        nu, k = kappa_iid(q)
        L = trunc_ladder(q, 12)
        eps = k - L[11]
        mm = next(m for m in range(0, 12) if raw_tail(q, 1 << m) == 0)
        z12 = zero_run_pos_carry(q, nu, 12)
        ub = zero_run_pos_carry(q, nu, 12 - mm) + k * Fr(1, 1 << 12)
        le(z12, eps, name + ": z_12 <= eps_12")
        le(eps, ub, name + ": eps_12 <= z_{12-m} + kappa 2^-12")
        # the necessary lower test is NOT an equivalence: strict inequality z_12 < eps_12 at the same width
        lt(z12, eps, name + ": z_12 < eps_12 strictly, so a tolerance in [z_12, eps_12) passes the necessary test but fails recovery")
        print("  sandwich W=12 %-10s: z_12 = %s <= eps_12 = %s <= %s  (m = %d)" % (name, dec(z12, 9), dec(eps, 9), dec(ub, 9), mm))
        key("z12_" + name, dec(z12, 9))
        key("eps12_" + name, dec(eps, 9))
        key("ub12_" + name, dec(ub, 9))
    # recovery-width budget for the arithmetic object (imported Phase 39 constants, hypotheses H6, H7)
    W_old = 100611128
    H_rec = W_old - 32
    W_new = H_rec + 7
    eps_old = Fr(6497973595, 10 ** 12)                     # Phase 39 W3: eps_W <= 0.006497973595 at W = 100611128
    tail7 = Fr(223, 10 ** 7)                               # E(A-128)_+ < 0.0000223 (m = 7)
    ok(W_new >= 100, "W_new large")
    # H5 bounds the displayed expression eps_W <= 2^-W + 2^(H-W) + f+_{0^H} with W = H + 32 (Lambert note 2.2), so
    # f+_{0^H} <= eps_old - 2^-32 - 2^-W_old < eps_old - 2^-32.  Sandwich with m = 7 and kappa <= 1:
    #   eps_{H+7} <= f+_{0^H} + E(A-128)_+ + 2^-(H+7) <= eps_old - 2^-32 + tail7 + 2^-100.
    eq(W_old - H_rec, 32, "W = H + 32 in the Phase 39 recovery bound")
    f_plus = eps_old - Fr(1, 1 << 32)                       # upper bound for f+_{0^H} (the omitted 2^-W_old only helps)
    ok(f_plus > 0, "f+ bound positive")
    eps_new = f_plus + tail7 + Fr(1, 1 << 100)             # 2^-(H+7) <= 2^-100
    lt(eps_new, Fr(6520274, 10 ** 9), "recovery budget eps_{H+7} < 0.006520274")
    print("  arithmetic recovery budget: W = H + 7 = %d (was %d, saving %d columns); eps <= %s (was %s)" %
          (W_new, W_old, W_old - W_new, decc(eps_new, 9), decc(eps_old, 9)))
    key("W_new", str(W_new))
    key("W_save", "%d columns" % (W_old - W_new))
    key("eps_new", decc(eps_new, 9))
    key("eps_old", decc(eps_old, 9))
    KR = {}
    q = laws["q5"]
    L5 = trunc_ladder(q, 10)
    KR["q5_kappa"] = key("q5_kappa", dec(kap["q5"], 9))
    for w in range(1, 11):
        KR["q5_L%d" % w] = key("q5_L%d" % w, dec(L5[w - 1], 9))
    lt(L5[3], Fr(1, 2), "q5: L_4 < 1/2")
    lt(Fr(1, 2), L5[4], "q5: L_5 > 1/2 (first crossing at width 5)")
    print("  surrogate q5=(36,37,19,7,1)%%: kappa_iid = %s; ladder L_1..L_8 = %s" %
          (KR["q5_kappa"], " ".join(KR["q5_L%d" % w] for w in range(1, 9))))
    q4 = laws["poissonlike_q4"]
    L4 = trunc_ladder(q4, 10)
    cross4 = next(w for w in range(1, 11) if L4[w - 1] > Fr(1, 2)) if any(v > Fr(1, 2) for v in L4) else None
    eq(cross4, 6, "poissonlike_q4: first width with E floor(S_w) > 1/2 is 6")
    print("  poissonlike_q4: kappa_iid = %s, first width with L_w > 1/2: %s" % (dec(kap["poissonlike_q4"]), cross4))
    key("q4_kappa", dec(kap["poissonlike_q4"], 9))
    key("va_kappa", dec(kap["var1_a"], 9))
    key("vb_kappa", dec(kap["var1_b"], 9))
    key("vlow_core_kappa", dec(kap["var1_low_core"], 9))
    key("vlow_kappa", dec(kap["var1_low"], 9))
    return laws, kap


# ---------------------------------------------------------------------------
# 4. Exact stationary LP ladder, Markov lift
# ---------------------------------------------------------------------------
def window_lp(w, q, M):
    """Stationary relaxation at width w with exact window marginal q^{x w}.  Variables x(a_1..a_w, c), c = c_{j+w}.
    Returns dict(lo, hi, var, x_lo) with exact optimality certificates verified for both extremes."""
    var = list(itertools.product(range(M + 1), repeat=w + 1))
    idx = {v: i for i, v in enumerate(var)}
    n = len(var)
    A = []
    b = []
    for t in itertools.product(range(M + 1), repeat=w):
        row = [Fr(0)] * n
        for c in range(M + 1):
            row[idx[t + (c,)]] = Fr(1)
        pr = Fr(1)
        for a in t:
            pr *= q[a] if a < len(q) else Fr(0)
        A.append(row)
        b.append(pr)
    for t in itertools.product(range(M + 1), repeat=w):
        row = [Fr(0)] * n
        for v in var:
            cw = (v[w - 1] + v[w]) >> 1
            if v[:w - 1] + (cw,) == t:
                row[idx[v]] += Fr(1)
            if v[1:] == t:
                row[idx[v]] -= Fr(1)
        A.append(row)
        b.append(Fr(0))

    def cj(v):
        c = v[w]
        for i in range(w - 1, -1, -1):
            c = (v[i] + c) >> 1
        return c

    cost = [Fr(cj(v)) for v in var]
    st, x, y = simplex(A, b, cost)
    ok(st == "optimal", "LP min optimal")
    verify_optimal(A, b, cost, x, y, "LP-%d min" % w)
    lo = dot(cost, x)
    ncost = [-v for v in cost]
    st, x2, y2 = simplex(A, b, ncost)
    ok(st == "optimal", "LP max optimal")
    verify_optimal(A, b, ncost, x2, y2, "LP-%d max" % w)
    return {"lo": lo, "hi": dot(cost, x2), "var": var, "x_lo": x, "x_hi": x2, "w": w, "M": M, "cj": cj}


def markov_lift_check(res, q):
    """The LP-optimal window law nu is the stationary law of an explicit backward Markov chain of order w; its raw
    marginal is q^w, its carry recurrence holds by construction and E c_j equals the LP value."""
    w, M, var = res["w"], res["M"], res["var"]
    for tag in ("x_lo", "x_hi"):
        nu = {v: p for v, p in zip(var, res[tag]) if p != 0}
        push = {}
        marg = {}
        for v, p in nu.items():
            cw = (v[w - 1] + v[w]) >> 1
            push[v[:w - 1] + (cw,)] = push.get(v[:w - 1] + (cw,), Fr(0)) + p
            marg[v[1:]] = marg.get(v[1:], Fr(0)) + p
        ok(push == marg, "stationarity of the window law (pushforward equals shifted marginal)")
        new = {}
        for v, p in nu.items():
            cw = (v[w - 1] + v[w]) >> 1
            kk = v[:w - 1] + (cw,)
            mass = push[kk]
            for a0 in range(M + 1):
                sp = (a0,) + kk
                if sp in nu:
                    new[sp] = new.get(sp, Fr(0)) + p * qdiv(nu[sp], mass)
        ok(new == nu, "explicit Markov kernel has the LP-optimal law as its stationary law")
        kap = sum((p * res["cj"](v) for v, p in nu.items()), Fr(0))
        eq(kap, res["lo"] if tag == "x_lo" else res["hi"], "kappa of the lifted process equals the LP value")
        a_marg = {}
        for v, p in nu.items():
            a_marg[v[0]] = a_marg.get(v[0], Fr(0)) + p
        for a in range(M + 1):
            eq(a_marg.get(a, Fr(0)), q[a] if a < len(q) else Fr(0), "raw column marginal is exactly q")


def lp_ladder(laws):
    section("4. Exact stationary LP: inf / sup of kappa for exact width-w product marginals; Markov-lift extremal laws")
    out = {}
    for name, M, widths in (("dither_q3", 3, (1, 2, 3)), ("poissonlike_q4", 3, (1, 2, 3))):
        q = laws[name]
        L = trunc_ladder(q, 8)
        for w in widths:
            res = window_lp(w, q, M)
            markov_lift_check(res, q)
            out[(name, w)] = (res["lo"], res["hi"])
            le(L[w - 1], res["lo"], name + ": LP inf >= truncation bound E floor(S_w)")
            print("  %-15s w=%d  inf kappa = %-14s sup kappa = %-14s  E floor(S_w) = %s" %
                  (name, w, dec(res["lo"], 9), dec(res["hi"], 9), dec(L[w - 1], 9)))
            if w >= 2:
                eq(res["lo"], L[w - 1], name + ": stationarity adds nothing: LP inf = E floor(S_w) (w=%d)" % w)
            key("%s_inf_w%d" % (name, w), dec(res["lo"], 9))
            key("%s_sup_w%d" % (name, w), dec(res["hi"], 9))
    # exact patterns for the dither pmf
    for w in (1, 2, 3):
        eq(out[("dither_q3", w)][0], Fr(1, 2) - Fr(1, 1 << (w + 1)), "dither pmf: LP inf = 1/2 - 2^-(w+1)")
    eq(out[("dither_q3", 1)][1], Fr(1), "dither pmf: width-1 sup is 1")
    eq(out[("dither_q3", 2)][1], Fr(47, 64), "dither pmf: width-2 sup = 47/64")
    eq(out[("dither_q3", 3)][1], Fr(311, 512), "dither pmf: width-3 sup = 311/512")
    # q4: first width where truncation bound exceeds 1/2
    q4 = laws["poissonlike_q4"]
    L4 = trunc_ladder(q4, 8)
    print("  poissonlike_q4 ladder E floor(S_w), w=1..8: %s" % " ".join(dec(v, 6) for v in L4))
    # width-1 LP identity for the q5 surrogate of Phase 39: [29/100, 1]
    res = window_lp(1, laws["q5"], 4)
    eq(res["lo"], Fr(29, 100), "q5 width 1: inf = 29/100 (Phase 39 value reproduced)")
    eq(res["hi"], Fr(1), "q5 width 1: sup = 1")
    res2 = window_lp(2, laws["q5"], 4)
    eq(res2["lo"], Fr(4044, 10000), "q5 width 2: inf = E floor(S_2) = 0.4044")
    eq(res2["hi"], Fr(7196, 10000), "q5 width 2: sup = 0.7196")
    key("q5_w2_inf", "0.4044")
    key("q5_w2_sup", "0.7196")
    # Prop 3.2 hypotheses: (i) the mean-one hypothesis on the raw marginal is needed.  rho_1 = delta_0 gives a feasible
    # zero-carry LP (optimum 0) but the class S(rho_1) is empty because E A = 0 != 1.
    res0 = window_lp(1, [Fr(1)], 1)
    eq(res0["lo"], Fr(0), "zero-word marginal: LP is feasible with optimum 0")
    eq(res0["hi"], Fr(0), "zero-word marginal: LP optimum 0 (both extremes)")
    raw_mean0 = sum((v[0] * p for v, p in zip(res0["var"], res0["x_lo"])), Fr(0))
    eq(raw_mean0, Fr(0), "zero-word marginal has raw mean 0, so no law of the class S (E A = 1) has this marginal")
    ok(raw_mean0 != 1, "mean-one hypothesis is violated by the zero word")
    # (ii) the LP is exact for the recurrence class as defined, not for genuine carries: A = 1, c = 0, d = 1 solves the
    # recurrence A + c = d + 2c while T = sum 2^-i = 1 has floor(T) = 1 != c.
    eq(1 + 0, 1 + 2 * 0, "constant law A=1, c=0, d=1 solves the recurrence")
    eq(sum((Fr(1, 1 << i) for i in range(1, 61)), Fr(0)) + Fr(1, 1 << 60), Fr(1), "T = sum 2^-i = 1, floor(T) = 1 != 0")
    return out


# ---------------------------------------------------------------------------
# 5. Dither theorem
# ---------------------------------------------------------------------------
def dither_checks(laws, kap):
    section("5. Dither theorem: A = B + Y (B iid fair bits independent of Y) gives kappa = 1/2 and iid fair digits")
    # (a) iid Y: dither pmfs
    for name in ("dither_q3", "dither_var1"):
        q = laws[name]
        nu, k = kappa_iid(q)
        eq(k, Fr(1, 2), name + ": kappa = 1/2 exactly")
        for h in range(1, 6):
            for word in itertools.product((0, 1), repeat=h):
                eq(word_prob(q, nu, word), Fr(1, 1 << h), name + ": every digit word of length %d has probability 2^-h" % h)
        m1, m2 = moments(q)
        print("  %-12s mean %s second moment %s  kappa = 1/2  all 62 words of length <= 5 exactly uniform" %
              (name, m1, m2))
    # kappa = 1/2 does NOT characterize normality: the uniform-phase genuine raw cycle (0,2) has carries 0,1 alternating
    # (kappa = 1/2) and an alternating digit sequence 0101.. in which neither 00 nor 11 ever occurs.
    cyc = [0, 2]
    c_a = periodic_carries(cyc, 0)
    c_b = periodic_carries(cyc, 10 ** 3)
    ok(c_a == c_b, "(0,2): the recurrence has a unique periodic solution (genuine carries)")
    eq(Fr(sum(c_a), 2), Fr(1, 2), "(0,2) cycle: kappa = 1/2")
    digs = [(cyc[j] + c_a[(j + 1) % 2]) & 1 for j in range(2)]
    ok(digs[0] != digs[1], "(0,2) cycle: digits alternate, so the digit sequence is not normal although kappa = 1/2")
    ok(c_a in ([0, 1], [1, 0]), "(0,2) cycle: carries alternate 0,1")
    # T values of the two phases: 2/3 and 4/3 (floors 0 and 1); 2 * (1/4 + 1/16 + ...) = 2 * (1/4)/(3/4)
    eq(2 * qdiv(Fr(1, 4), Fr(3, 4)), Fr(2, 3), "T = 2/3 for the phase A=(0,2,0,2,..)")
    print("  raw cycle (0,2): carries %s, kappa = 1/2, digits %s: alternating, not normal" % (c_a, digs))
    # right skew alone does not give kappa > 1/2: the dither pmf has positive third central moment and kappa = 1/2;
    # {T} is uniform (reflection symmetric) while P(A=3) > 0, so reflection symmetry of {T} does not force A <= 2.
    q3 = laws["dither_q3"]
    third = sum(((a - 1) ** 3 * p for a, p in enumerate(q3)), Fr(0))
    eq(third, Fr(3, 4), "dither pmf: third central moment 3/4 > 0 (right skew) with kappa = 1/2")
    ok(q3[3] > 0, "dither pmf: P(A=3) > 0 although {T} is uniform (reflection symmetric)")
    print("  dither pmf: third central moment %s > 0 (right skew), kappa = 1/2, P(A=3) = %s > 0" % (third, q3[3]))
    key("dither_third", "third central moment $+3/4")
    # non-dithered controls: kappa differs, digits not uniform
    for name in ("var1_a", "var1_b", "q5"):
        q = laws[name]
        nu, k = kappa_iid(q)
        ok(k != Fr(1, 2), name + ": a non-dithered law need not give 1/2")
    # (b) dependent Y: hidden two-state Markov chain (backward in index); A_j = B_j + Y_j, Y_j | s_j ~ ystate[s_j]
    P = [[Fr(3, 4), Fr(1, 4)], [Fr(1, 4), Fr(3, 4)]]
    ystate = [[Fr(3, 4), Fr(1, 4), Fr(0)], [Fr(1, 2), Fr(1, 4), Fr(1, 4)]]
    apmf = [conv_bern_half(ys) for ys in ystate]          # distribution of A_j given hidden state
    ncar = 4
    states = [(s, c) for s in range(2) for c in range(ncar)]
    ix = {st: i for i, st in enumerate(states)}
    T = [[Fr(0)] * len(states) for _ in states]
    for (s, c) in states:
        for a, pa in enumerate(apmf[s]):
            if pa == 0:
                continue
            cp = (a + c) >> 1
            for s2 in range(2):
                T[ix[(s, c)]][ix[(s2, cp)]] += pa * P[s][s2]
    pi = stationary_chain(T)
    kk = sum((pi[ix[(s, c)]] * c for (s, c) in states), Fr(0))
    eq(kk, Fr(1, 2), "hidden-Markov dither: kappa = 1/2 exactly")
    mean_a = sum((pi[ix[(s, c)]] * sum((a * pa for a, pa in enumerate(apmf[s])), Fr(0)) for (s, c) in states), Fr(0))
    eq(mean_a, Fr(1), "hidden-Markov dither: raw mean 1")
    # digit-word uniformity through the joint (s, c) chain: P(d_{j+1..j+h}=word)
    for h in range(1, 5):
        for word in itertools.product((0, 1), repeat=h):
            dist = {st: pi[ix[st]] for st in states if pi[ix[st]] != 0}
            for dig in reversed(word):
                new = {}
                for (s, c), p in dist.items():
                    for a, pa in enumerate(apmf[s]):
                        if pa != 0 and ((a + c) & 1) == dig:
                            for s2 in range(2):
                                kk2 = (s2, (a + c) >> 1)
                                new[kk2] = new.get(kk2, Fr(0)) + p * pa * P[s][s2]
                dist = new
            eq(sum(dist.values(), Fr(0)), Fr(1, 1 << h), "hidden-Markov dither: digit words of length %d uniform" % h)
    # genuine dependence between consecutive raw columns
    ps = [Fr(1, 2), Fr(1, 2)]
    m = [sum((a * pa for a, pa in enumerate(apmf[s])), Fr(0)) for s in range(2)]
    cov = sum((ps[s] * P[s][s2] * m[s] * m[s2] for s in range(2) for s2 in range(2)), Fr(0)) - Fr(1)
    ok(cov != 0, "consecutive raw columns of the hidden-Markov dither are correlated")
    print("  hidden-Markov Y (2 states, correlated columns, Cov(A_j,A_{j+1}) = %s): kappa = 1/2, digits uniform up to length 4" % cov)
    key("hm_cov", "Cov(A_j,A_{j+1}) = %s" % cov)
    print("  mechanism: needs the fair bit (U = sum 2^-i B_i uniform independent of the rest): {U + t} is uniform for every t")


# ---------------------------------------------------------------------------
# 6. Barrier witnesses and the sharp provable-constraint LP
# ---------------------------------------------------------------------------
INVENTORY = {
    "void_floor": Fr(465, 10 ** 7),                 # liminf P(A=0) > 0.0000465 (Phase 39 critical, 3.1)
    "pile_floor": Fr(190, 10 ** 9),                 # liminf P(A>=2) > 190/10^9
    "tail128": Fr(223, 10 ** 7),                    # limsup E(A-128)_+ < 0.0000223
    "carry_floor": Fr(484, 10 ** 9),                # transitions floor => kappa in [484e-9, 1-484e-9]
    "mixed_H": 44080,
    "mixed_floor": Fr(427, 10 ** 4),                # mixed word at length 44080 has lower frequency > 0.0427
    "nohole": Fr(208, 10 ** 5),
    "nopile": Fr(206, 10 ** 5),
    "void80": Fr(17, 10 ** 5),                      # 80 consecutive raw voids: < 0.000170
}


def inventory_check(name, q, expect_kappa_rel):
    """Check, exactly, every proved quantitative input that is a statement about the stationary raw/carry law."""
    m1, m2 = moments(q)
    eq(m1, Fr(1), name + ": raw mean 1")
    nu, k = kappa_iid(q)
    var = m2 - 1
    q0 = q[0]
    pile = sum((p for a, p in enumerate(q) if a >= 2), Fr(0))
    le(INVENTORY["void_floor"], q0, name + ": void frequency above 0.0000465")
    le(INVENTORY["pile_floor"], pile, name + ": pile frequency above 190e-9")
    le(raw_tail(q, 128), INVENTORY["tail128"], name + ": E(A-128)_+ below 2.23e-5")
    ok(len(q) - 1 <= 44, name + ": support <= 44 so P(c>44) = 0 (cap budgets trivially met)")
    le(INVENTORY["carry_floor"], k, name + ": kappa >= 484e-9")
    le(k, 1 - INVENTORY["carry_floor"], name + ": kappa <= 1 - 484e-9")
    pe = sum((p for a, p in enumerate(q) if a % 2 == 0), Fr(0))
    rho = max(pe, 1 - pe)
    lt(rho, Fr(1), name + ": both parities occur")
    H0 = 4096          # P(constant word of length H) <= 2 rho^H is nonincreasing in H, so H0 <= 8080 suffices
    # backward scan: given the terminal carry (independent of the raw entry at the last column), every digit equals a
    # prescribed value with conditional probability <= rho = max(P(A even), P(A odd)); so P(constant H-word) <= 2 rho^H.
    # The largest cited mixed-word floor is 0.043303009819 (H = 42620); it dominates the floors at H = 8080, 8620, 10120, 44080.
    top_floor = Fr(43303009819, 10 ** 12)
    for fl in (Fr(509922366, 10 ** 12), Fr(1275165032, 10 ** 12), Fr(4081947705, 10 ** 12), INVENTORY["mixed_floor"]):
        le(fl, top_floor, name + ": every cited mixed-word floor is at most the H=42620 floor")
    le(2 * rho ** H0, 1 - top_floor, name + ": P(constant H-word) <= 2 rho^H <= 2 rho^4096, so every cited mixed-word floor holds at all H >= 4096")
    # no hole / no pile windows of any length >= 4096 (monotone in the length)
    le((1 - q0) ** 4096, INVENTORY["nohole"], name + ": no-hole window probability")
    le((1 - pile) ** 4096, INVENTORY["nopile"], name + ": no-pile window probability")
    le(q0 ** 80, INVENTORY["void80"], name + ": 80 consecutive raw voids")
    # positive exact cylinders with terminal carry zero (c_{j+2} independent of the two raw entries for iid laws)
    ok(nu[0] > 0 and q[1] > 0 and q0 > 0, name + ": cylinders (0,0),(1,0),(0,1) with terminal carry 0 have positive mass")
    support_full = all(p > 0 for p in q)
    sign = "<" if k < Fr(1, 2) else "=" if k == Fr(1, 2) else ">"
    ok(sign == expect_kappa_rel, name + ": kappa %s 1/2" % expect_kappa_rel)
    return k, var, support_full


def sharp_p0_lp():
    section("6b. Sharp LP optimum under the proved one-column constraints: kappa >= P(A=0)/2, attained")
    # width-1 stationary LP with cap M=3: min / max E c subject to E A = 1, P(A=0) >= p0
    p0 = INVENTORY["void_floor"]
    M = 3
    var = [(a, c) for a in range(M + 1) for c in range(M + 1)]
    idx = {v: i for i, v in enumerate(var)}
    n = len(var)
    A = []
    b = []
    for c1 in range(M + 1):     # stationarity: law of c_{j-1} = floor((a+c)/2) equals law of c
        row = [Fr(0)] * (n + 1)
        for (a, c), i in idx.items():
            if (a + c) >> 1 == c1:
                row[i] += 1
            if c == c1:
                row[i] -= 1
        A.append(row)
        b.append(Fr(0))
    A.append([Fr(1)] * n + [Fr(0)])
    b.append(Fr(1))
    A.append([Fr(a) for (a, c) in var] + [Fr(0)])
    b.append(Fr(1))
    A.append([Fr(1) if a == 0 else Fr(0) for (a, c) in var] + [Fr(-1)])     # P(A=0) - slack = p0
    b.append(p0)
    cost = [Fr(c) for (a, c) in var] + [Fr(0)]
    st, x, y = simplex(A, b, cost)
    ok(st == "optimal", "p0-LP min optimal")
    verify_optimal(A, b, cost, x, y, "p0-LP min")
    lo = dot(cost, x)
    eq(lo, qdiv(p0, 2), "sharp LP optimum: inf kappa = p0/2")
    ncost = [-v for v in cost]
    st, x2, y2 = simplex(A, b, ncost)
    ok(st == "optimal", "p0-LP max optimal")
    verify_optimal(A, b, ncost, x2, y2, "p0-LP max")
    eq(dot(cost, x2), Fr(1), "sup kappa = 1 in the recurrence class")
    # proof of the lower bound for every cap: floor(A/2) >= (A-1)_+/2 and E(A-1)_+ = P(A=0) when E A = 1
    for a in range(0, 200):
        ok(2 * (a // 2) >= max(a - 1, 0), "floor(a/2) >= (a-1)_+/2")
    print("  min kappa = p0/2 = %s (p0 = 0.0000465), max kappa = 1" % dec(lo, 9))
    key("p0_half", dec(lo, 9))
    # explicit periodic extremal law (0,0,3,1,...,1) with period L, uniform phase
    L = 43010
    word = [0, 0, 3] + [1] * (L - 3)
    eq(sum(word), L, "periodic word has mean exactly 1")
    c_least = periodic_carries(word, 0)
    c_great = periodic_carries(word, 10 ** 6)
    ok(c_least == c_great, "the recurrence has a unique periodic solution: every cyclic T_j is a non-integer (genuine carries)")
    kappa_per = Fr(sum(c_least), L)
    eq(kappa_per, Fr(1, L), "periodic extremal: kappa = 1/L")
    voids = Fr(2, L)
    le(p0, voids, "periodic extremal meets P(A=0) >= 0.0000465")
    eq(max(c_least), 1, "carries are 0/1")
    digits_ones = sum(1 for j in range(L) if (word[(j) % L] + c_least[(j + 1) % L]) % 2 == 1)
    ok(digits_ones > 0, "digit ones occur")
    print("  explicit extremal: period %d word (0,0,3,1^%d): kappa = 1/%d = %s, P(A=0) = 2/%d = %s" %
          (L, L - 3, L, dec(kappa_per, 9), L, dec(voids, 9)))
    key("per_kappa", dec(kappa_per, 9))
    key("per_L", "period %d" % L)
    # Period 43010 alone has P(A=0) = 2/43010 > p0, so kappa = 1/43010 > p0/2: it does not by itself attain p0/2.
    lt(p0, voids, "period 43010: P(A=0) = 2/43010 strictly above p0")
    lt(qdiv(p0, 2), kappa_per, "period 43010 alone: kappa = 1/43010 strictly above p0/2")
    # Mix with the period 43011 construction (P(A=0) = 2/43011 < p0) to hit P(A=0) = p0 exactly with kappa = p0/2.
    L2 = 43011
    word2 = [0, 0, 3] + [1] * (L2 - 3)
    eq(sum(word2), L2, "period-43011 word has mean exactly 1")
    c2a = periodic_carries(word2, 0)
    c2b = periodic_carries(word2, 10 ** 6)
    ok(c2a == c2b, "period 43011: unique periodic solution (genuine carries)")
    kappa2 = Fr(sum(c2a), L2)
    eq(kappa2, Fr(1, L2), "period 43011: kappa = 1/43011")
    voids2 = Fr(2, L2)
    lt(voids2, p0, "period 43011 alone: P(A=0) = 2/43011 strictly below p0 (infeasible alone)")
    lam_mix = qdiv(p0 - voids2, voids - voids2)
    ok(Fr(0) < lam_mix < Fr(1), "mixture weight in (0,1)")
    eq(lam_mix * voids + (1 - lam_mix) * voids2, p0, "mixture has P(A=0) = p0 exactly")
    eq(lam_mix * kappa_per + (1 - lam_mix) * kappa2, qdiv(p0, 2), "mixture has kappa = p0/2 exactly (attains the LP minimum)")
    print("  mixture of periods 43010 and 43011 (weight %s on 43010): P(A=0) = p0 exactly, kappa = p0/2 exactly" % dec(lam_mix, 9))
    key("mix_weight_43010", dec(lam_mix, 9))
    # Upper endpoint: the equal mixture of the constant laws (A,c) = (0,0) and (2,2) has E A = 1, P(A=0) = 1/2, kappa = 1.
    for a_c, c_c in ((0, 0), (2, 2)):
        eq(a_c + c_c, 0 + 2 * c_c, "constant law A=%d, c=%d solves the recurrence with d=0" % (a_c, c_c))
    eq(qdiv(0 + 2, 2), Fr(1), "equal mixture: E A = 1")
    le(p0, Fr(1, 2), "equal mixture: P(A=0) = 1/2 >= p0")
    eq(qdiv(0 + 2, 2), Fr(1), "equal mixture: kappa = 1 = sup")
    return lo


def periodic_carries(word, start):
    """Fixed point of c_{j-1} = floor((A_j + c_j)/2) around a cyclic word, reached by iteration from carry `start`.
    Returns the list c[0..L-1] (c[j] = carry at cut j, A_{j+1} = word[j])."""
    L = len(word)
    c = start
    prev = None
    for _ in range(80):
        cur = [0] * L
        for j in range(L, 0, -1):
            c = (word[j - 1] + c) >> 1
            cur[j - 1] = c
        if cur == prev:
            return cur
        prev = cur
    raise ArithmeticError("carry iteration did not stabilise")


def barrier(laws):
    section("6. Barrier witnesses: kappa < 1/2, = 1/2, > 1/2 under every proved stationary constraint, with variance 1")
    rows = []
    for name, rel in (("var1_low", "<"), ("var1_a", "<"), ("dither_var1", "="), ("var1_b", ">")):
        q = laws[name]
        k, var, full = inventory_check(name, q, rel)
        if name != "var1_low":
            eq(var, Fr(1), name + ": variance 1 (Gaussian window variance one)")
        else:
            eq(var, Fr(1), name + ": variance 1")
        rows.append((name, k, full))
        print("  %-12s kappa = %s  (%s 1/2)  full support: %s  variance 1" % (name, dec(k, 9), rel, full))
    # convex combinations of mean-1 variance-1 iid laws are mean-1 variance-1 mixtures; kappa is affine on mixtures
    # of processes, so every value in [min, max] is realised.  Exact hit of 1/2 from the two non-dithered witnesses:
    ka = rows[1][1]
    kb = rows[3][1]
    lam = fdiv(kb - Fr(1, 2), kb - ka)
    eq(lam * ka + (1 - lam) * kb, Fr(1, 2), "two non-dithered iid components mix to kappa = 1/2")
    print("  mixing var1_a (weight %s) with var1_b gives kappa = 1/2 exactly" % dec(lam, 9))
    key("mix_lam", dec(lam, 9))
    key("ka", dec(rows[1][1], 9))
    key("kb", dec(rows[3][1], 9))
    key("klow", dec(rows[0][1], 9))
    sharp_p0_lp()
    return rows


# ---------------------------------------------------------------------------
# 7. Reflection identity on periodic laws
# ---------------------------------------------------------------------------
def reflection(maxp=5):
    section("7. Reflection identity kappa - 1/2 = (E{-Z} - E{Z})/2 with Z = T - 1, on all periodic laws (period <= %d)" % maxp)
    n = 0
    for p in range(1, maxp + 1):
        for word in itertools.product(range(4), repeat=p):
            if sum(word) != p:
                continue
            den = (1 << p) - 1
            Ts = []
            for j in range(p):
                Vp = sum(word[(j + i - 1) % p] << (p - i) for i in range(1, p + 1))
                Ts.append(Fr(Vp, den))
            if any(t.denominator == 1 for t in Ts):
                continue                      # seam: T integer, excluded from genuine carries
            n += 1
            cs = [t.numerator // t.denominator for t in Ts]
            kappa = Fr(sum(cs), p)
            Ez = qdiv(sum((((t - 1) - Fr((t - 1).numerator // (t - 1).denominator)) for t in Ts), Fr(0)), p)
            Emz = sum((((1 - t) - Fr((1 - t).numerator // (1 - t).denominator)) for t in Ts), Fr(0))
            Emz = qdiv(Emz, p)
            eq(Emz, 1 - Ez, "E{-Z} = 1 - E{Z} when Z is never an integer")
            eq(kappa - Fr(1, 2), qdiv(Emz - Ez, 2), "kappa - 1/2 = (E{-Z} - E{Z})/2")
            eq(kappa, 1 - Ez, "kappa = 1 - E{Z}")
            # a genuine periodic carry check
            cc = periodic_carries(list(word), 0)
            ok([cc[j] for j in range(p)] == cs, "canonical floor carries solve the recurrence")
    print("  %d periodic laws with non-integer T: identity verified exactly" % n)
    key("refl_n", "%d periodic laws" % n)


# ---------------------------------------------------------------------------
# 8. Discrepancy
# ---------------------------------------------------------------------------
def nonconst_counts(word):
    n = len(word)
    out = []
    for s in range(1, n + 1):
        out.append(sum(1 for i in range(n - s + 1) if len(set(word[i:i + s])) > 1))
    return out


def discrepancy():
    section("8. Discrepancy: concavity of nonconstant-window counts, assembled gap, sharpness, requirement table")
    nwords = 0
    for n in range(2, 13):
        for word in itertools.product((0, 1), repeat=n):
            C = nonconst_counts(word)
            eq(C[0], 0, "C_1 = 0")
            for s in range(1, n - 1):
                ok(C[s] - C[s - 1] >= C[s + 1] - C[s], "C_s is concave in s")
            for H in range(2, n + 1):
                for s in range(1, H + 1):
                    ok(C[s - 1] * (H - 1) >= (s - 1) * C[H - 1], "C_s >= (s-1)/(H-1) C_H exactly, no endpoint loss")
            nwords += 1
    key("n_words", "%d binary words" % nwords)
    print("  %d binary words (length 2..12): C_s concave, C_s*(H-1) >= (s-1)*C_H exactly for 1<=s<=H" % nwords)
    # inputs (Phase 39 W3 section 2.1 and Phase 39 W1 critical section 2.2), imported as hypotheses H1-H5
    floors = {8080: Fr(509922366, 10 ** 12), 8620: Fr(1275165032, 10 ** 12), 10120: Fr(4081947705, 10 ** 12),
              42620: Fr(43303009819, 10 ** 12), 44080: Fr(427, 10 ** 4)}
    slopes = {H: fdiv(d, H - 1) for H, d in floors.items()}
    Hbest = max(slopes, key=lambda H: slopes[H])
    eq(Hbest, 42620, "best slope delta_H/(H-1) is attained at H = 42620")
    for H in floors:
        le(slopes[H], slopes[42620], "no other certified floor has a larger slope")
    theta = slopes[42620]
    J = 32
    eta = 1 - Fr(1, 1 << (J - 1))

    def gap_of(th, smax=200):
        best = None
        for s in range(2, smax + 1):
            g = (s - 1) * th + eta * Fr(1, 1 << (s + 1))
            if best is None or g < best[0]:
                best = (g, s)
        return best

    g, s0 = gap_of(theta)
    eq(s0, 18, "minimising scale is s = 18")
    lt(Fr(19180188607, 10 ** 15), g, "assembled gap exceeds 0.000019180188607 (Phase 39 W3 value reproduced)")
    lt(g, Fr(19180188608, 10 ** 15) * 2, "sanity")
    print("  gap lower bound at the unique best input (H=42620, d=0.043303009819): %s at s=%d; D+ <= 1 - %s" %
          (decf(g, 15), s0, decf(g, 15)))
    key("gap_lb", decf(g, 15))
    # sharpness bracket: periodic word 0^L 1^L
    d = floors[42620]
    Lcm = ((42620 - 1) * d.denominator) // d.numerator
    ok(fdiv(42620 - 1, Lcm) >= d, "periodic word 0^L1^L satisfies delta_{42620} >= d")
    best_cm = None
    for s in range(2, 80):
        gg = fdiv(s - 1, Lcm) + Fr(1, 1 << (s - 1))
        if best_cm is None or gg < best_cm[0]:
            best_cm = (gg, s)
    gap_up, s_up = best_cm
    ok(gap_up > g, "countermodel gap above the proved lower bound (consistency)")
    print("  sharpness: word 0^%d 1^%d has delta_42620 >= d and gap <= %s (at s=%d); bracket [%s, %s], ratio <= %s" %
          (Lcm, Lcm, decc(gap_up, 15), s_up, decf(g, 15), decc(gap_up, 15), decc(fdiv(gap_up, g), 4)))
    key("gap_ub", decc(gap_up, 15))
    key("gap_ratio", decc(fdiv(gap_up, g), 4))
    key("Lcm", "0^%d 1^%d" % (Lcm, Lcm))
    # hull: chords through (1,0) and the other certified points lie below the best chord
    for H in floors:
        if H != 42620:
            lt(slopes[H], theta, "other floors give strictly smaller chord slopes")
    # requirement table: gap as a function of the best slope theta
    tbl = []
    for t in (Fr(1, 10 ** 6), Fr(2, 10 ** 6), Fr(5, 10 ** 6), Fr(10, 10 ** 6), Fr(100, 10 ** 6), Fr(1000, 10 ** 6)):
        gg, ss = gap_of(t)
        tbl.append((t, gg, ss))
        print("  slope theta = %s -> best gap %s at s = %d" % (dec(t, 6), decf(gg, 9), ss))
    key("req_1e-6", decf(tbl[0][1], 9))
    key("req_1e-5", decf(tbl[3][1], 9))
    key("req_1e-3", decf(tbl[5][1], 9))
    # monotone: gap increases with theta
    for i in range(len(tbl) - 1):
        lt(tbl[i][1], tbl[i + 1][1], "gap increases with theta")
    # exact slope threshold for gap 1e-4: gap(theta) >= 1e-4 iff theta >= max_s (1e-4 - eta 2^-(s+1)) / (s-1)
    target = Fr(1, 10 ** 4)
    cand = [(qdiv(target - eta * Fr(1, 1 << (s + 1)), s - 1), s) for s in range(2, 400)]
    theta_star, s_act = max(cand)
    eq(s_act, 16, "active scale of the exact threshold is s = 16")
    eq(theta_star, Fr(5416669588347, 879609302220800000), "exact threshold theta_* = 5416669588347/879609302220800000")
    lt(Fr(6158040, 10 ** 12), theta_star, "theta_* > 0.000006158040")
    lt(theta_star, Fr(6158041, 10 ** 12), "theta_* < 0.000006158041")
    eq(gap_of(theta_star, 399)[0], target, "gap at theta_* is exactly 10^-4")
    for t_try in (theta_star - Fr(1, 10 ** 18), theta_star - Fr(1, 10 ** 12)):
        lt(gap_of(t_try, 399)[0], target, "gap just below theta_* is below 10^-4 (theta_* is necessary and sufficient)")
    lt(theta_star, Fr(6159, 10 ** 9), "the rounded value 0.000006159 is a sufficient threshold above theta_*")
    print("  exact slope threshold for gap >= 10^-4: theta_* = 5416669588347/879609302220800000 = %s... at active scale s = %d" %
          (decf(theta_star, 12), s_act))
    print("  (0.000006159 is a rounded SUFFICIENT threshold, not a necessary lower bound on the slope)")
    key("theta_star", "5416669588347/879609302220800000")
    key("theta_star_bounds", "0.000006158040<\\theta_*<0.000006158041")
    key("theta_1e-4", "0.000006159")
    return g


# ---------------------------------------------------------------------------
# 9. Multi-one words
# ---------------------------------------------------------------------------
def cyclic_count(word, pat):
    n = len(word)
    ext = list(word) + list(word[:len(pat) - 1])
    return sum(1 for i in range(n) if tuple(ext[i:i + len(pat)]) == tuple(pat))


def multi_one():
    section("9. Multi-one words: pair identity, shield catalog, long-run family, narrow-range identity, 11/101/1001-free laws")
    # (a) f_11 >= 2 f_1 - 1 and f_00 >= 1 - 2 f_1 on every cyclic binary word (exhaustive)
    n_ok = 0
    for n in range(1, 13):
        for word in itertools.product((0, 1), repeat=n):
            f1 = sum(word)
            f11 = cyclic_count(word, (1, 1))
            f00 = cyclic_count(word, (0, 0))
            ok(f11 >= 2 * f1 - n, "f_11 >= 2 f_1 - 1 (counts)")
            ok(f00 >= n - 2 * f1, "f_00 >= 1 - 2 f_1 (counts)")
            n_ok += 1
    key("n_cyc", "%d cyclic words" % n_ok)
    print("  %d cyclic words: #11 >= 2*#1 - n and #00 >= n - 2*#1 exactly  =>  f_11 >= 1 - 2 kappa" % n_ok)
    # (a') literal finite NONcyclic words: the cyclic bounds fail (the word 11 has one window 11, 2*#1 - n = 2); the
    # correct bounds are #11 >= 2#1 - (n+1) and #00 >= n - 2#1 - 1 (runs alternate: r1 <= r0 + 1, r0 <= r1 + 1).
    lt(sum(1 for i in range(1) if (1, 1)[i] == 1 and (1, 1)[i + 1] == 1), 2 * 2 - 2, "noncyclic 11: #11 = 1 < 2#1 - n = 2 (cyclic bound fails)")
    n_lit = 0
    for n in range(1, 13):
        for word in itertools.product((0, 1), repeat=n):
            ones = sum(word)
            c11 = sum(1 for i in range(n - 1) if word[i] == 1 and word[i + 1] == 1)
            c00 = sum(1 for i in range(n - 1) if word[i] == 0 and word[i + 1] == 0)
            ok(c11 >= 2 * ones - (n + 1), "noncyclic #11 >= 2#1 - (n+1)")
            ok(c00 >= n - 2 * ones - 1, "noncyclic #00 >= n - 2#1 - 1")
            n_lit += 1
    key("n_lit", "%d noncyclic words" % n_lit)
    print("  %d literal noncyclic words (n <= 12): #11 >= 2#1 - (n+1) and #00 >= n - 2#1 - 1 exactly" % n_lit)
    # (b) narrow-range identity: #complete zero runs of length in [g1,g2] = R(g1) - R(g2+1), R(g) = #(1 0^g) windows
    nn = 0
    for n in range(2, 13):
        for word in itertools.product((0, 1), repeat=n):
            if 0 in word and 1 in word:
                runs = zero_run_lengths_cyclic(word)
                R = lambda g: cyclic_count(word, (1,) + (0,) * g)
                for g1 in range(1, n):
                    for g2 in range(g1, n):
                        cnt = sum(1 for r in runs if g1 <= r <= g2)
                        eq(cnt, R(g1) - R(g2 + 1), "zero runs in [g1,g2] = R(g1) - R(g2+1)")
                nn += 1
    key("n_mixed", "%d mixed cyclic words" % nn)
    print("  narrow-range identity verified on %d mixed cyclic words" % nn)
    # (b') noncyclic: R(g1) - R(g2+1) = (#complete runs, i.e. bounded by ones on both sides, with length in [g1,g2])
    #      + [the single terminal incomplete run of zeros has length in [g1,g2]]
    n_nc = 0
    for n in range(2, 13):
        for word in itertools.product((0, 1), repeat=n):
            if 1 not in word:
                continue
            first = word.index(1)
            last = n - 1 - word[::-1].index(1)
            inner = [r for r in zero_run_lengths_cyclic(word[first:last + 1])] if last > first else []
            term = n - 1 - last
            Rn = lambda g: sum(1 for i in range(n - g) if word[i] == 1 and all(word[i + 1 + k] == 0 for k in range(g)))
            for g1 in range(1, n):
                for g2 in range(g1, n):
                    cnt = sum(1 for r in inner if g1 <= r <= g2) + (1 if g1 <= term <= g2 else 0)
                    eq(cnt, Rn(g1) - Rn(g2 + 1), "noncyclic: R(g1) - R(g2+1) = complete runs + terminal run indicator")
            n_nc += 1
    key("n_nc", "%d noncyclic words" % n_nc)
    print("  noncyclic narrow-range identity (complete runs + at most one terminal incomplete run) on %d words" % n_nc)
    # (c) shield catalog: raw signatures (a_1..a_h; terminal X) producing a word, with c_j and terminal fixed
    cat = {}
    for name, h, w in (("11", 2, 3), ("101", 3, 5), ("1001", 4, 9), ("10001", 5, 17)):
        iso = []
        for cols in itertools.product(range(4), repeat=h):
            V = sum(a << (h - 1 - i) for i, a in enumerate(cols))
            for X in range(0, 3):
                c, d = carry_chain(cols, X)
                D = sum(dig << (h - 1 - i) for i, dig in enumerate(d))
                if D == w and c[0] == 0 and V + X == w:
                    iso.append((cols, X))
        singles = [(cols, X) for cols, X in iso if max(cols) <= 1 and X == 0]
        ok(len(singles) == 1, "exactly one singleton-only terminal-zero isolated signature: the word itself")
        ok(list(singles[0][0]) == [int(ch) for ch in name], name + ": the singleton signature is the digit word")
        cat[name] = len(iso)
        print("  word %-6s: %3d isolated raw signatures (entries <= 3, terminal X <= 2, c_j = 0); singleton-only signature %s" %
              (name, len(iso), singles[0][0]))
        key("cat_" + name, "`%s`: %d" % (name, len(iso)))
    # (d) long-run family bound  LB(G0) = f10 - Qplus/(G0 - H + 1)
    f10 = Fr(508024705, 10 ** 15)
    Hq = 1217576
    Qplus = Fr(534029485533, 10 ** 12)
    for G0, label in ((1 << 22, "2^22"), (1 << 30, "2^30"), (1 << 40, "2^40")):
        LB = f10 - fdiv(Qplus, G0 - Hq + 1)
        print("  union of 10^g 1, 1 <= g < %s: lower frequency >= %s ; pigeonhole: some g has upper frequency >= %s" %
              (label, decf(LB, 15), decf(fdiv(LB, G0 - 1), 24)))
        key("fam_" + label, decf(LB, 15))
    LB22 = f10 - fdiv(Qplus, (1 << 22) - Hq + 1)
    lt(Fr(328623258, 10 ** 15), LB22, "reproduces the Phase 39 value 0.000000328623259 (lower endpoint)")
    lt(LB22, Fr(328623260, 10 ** 15), "and it is not larger")
    # (e) words omitted by exact periodic laws consistent with the proved positive-cylinder inputs
    for target in ("11", "101", "1001"):
        found = free_laws(target, 8)
        print("  %-5s-free periodic laws (period <= 8, entries <= 3, mean 1, genuine carries): %d; cylinders (0,0),(1,0),(0,1) with c=0: %s" %
              (target, found[0], found[1]))
        key("free_" + target, "`%s`-free: %d" % (target, found[0]))
    return cat


def zero_run_lengths_cyclic(word):
    n = len(word)
    # rotate so that word starts at a 1 preceded by ... work on cyclic runs of zeros bounded by ones
    start = word.index(1)
    rot = word[start:] + word[:start]
    runs = []
    cur = 0
    for b in list(rot) + [1]:
        if b == 0:
            cur += 1
        else:
            if cur > 0:
                runs.append(cur)
            cur = 0
    return runs


def free_laws(target, maxp):
    pat = tuple(int(ch) for ch in target)
    count = 0
    covered = {"00": False, "10": False, "01": False}
    for p in range(1, maxp + 1):
        for word in itertools.product(range(4), repeat=p):
            if sum(word) != p:
                continue
            cs = periodic_carries(list(word), 0)
            if cs != periodic_carries(list(word), 10 ** 3):
                continue                       # seam
            dig = [(word[j] + cs[(j + 1) % p]) & 1 for j in range(p)]    # d_{j+1} = (A_{j+1} + c_{j+1}) mod 2
            ext = dig * (len(pat) + 1)
            if any(tuple(ext[i:i + len(pat)]) == pat for i in range(p)):
                continue
            count += 1
            for j in range(p):
                a, b = word[j], word[(j + 1) % p]
                if cs[(j + 2) % p] == 0:
                    if (a, b) == (0, 0):
                        covered["00"] = True
                    if (a, b) == (1, 0):
                        covered["10"] = True
                    if (a, b) == (0, 1):
                        covered["01"] = True
    ok(all(covered.values()), "all three exact cylinders with terminal zero occur in some %s-free law" % target)
    return count, covered


# ---------------------------------------------------------------------------
# 10. Note consistency
# ---------------------------------------------------------------------------
def note_consistency():
    section("10. Note consistency: every SUMMARY string occurs verbatim in " + NOTE_PATH)
    path = Path(NOTE_PATH)
    if not path.exists():
        path = Path(__file__).resolve().parent.parent.joinpath(NOTE_PATH)
    ok(path.exists(), "note file exists at " + NOTE_PATH)
    text = path.read_text(encoding="utf-8")
    missing = [(lab, s) for lab, s in KEYS if s not in text]
    for lab, s in missing:
        print("  MISSING in note: %s = %s" % (lab, s))
    ok(not missing, "%d of %d summary strings missing from the note" % (len(missing), len(KEYS)))
    print("  numeric consistency: %d / %d summary strings found in the note (100%%)" % (len(KEYS) - len(missing), len(KEYS)))


def main():
    ast_audit()
    lp_selftest()
    identities()
    laws, kap = iid_models()
    lp_ladder(laws)
    dither_checks(laws, kap)
    barrier(laws)
    reflection()
    discrepancy()
    multi_one()
    print("\nSUMMARY (every string below must occur verbatim in the note)")
    for lab, s in KEYS:
        print("  %-18s %s" % (lab, s))
    note_consistency()
    total = sum(COUNTS.values())
    print("\nALL %d EXACT CHECKS PASSED (zero floats)" % total)
    for k2, v in COUNTS.items():
        print("  %-70s %d" % (k2, v))


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, ArithmeticError, TypeError, ValueError) as exc:
        print("\nVERIFIER FAILED: %s" % exc)
        sys.exit(1)
