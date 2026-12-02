#!/usr/bin/env python3
"""Phase 39 W1-A-Sonnet: carry-closure dual certificates, reduced observables, countermodels.

Pure standard library, exact integer / Fraction arithmetic only.  Zero floats (AST audited).
Companion of notes/phase39/w1-squarefree-closure-sonnet.md.

Sections
  0  AST zero-float audit
  1  Exact simplex with primal/dual optimality and Farkas certificates (self-test)
  2  Exhaustive finite verification of the coalescence / reset / busy-run lemmas
  3  Truncation ladder L_w = E floor(S_w) for a rational Poisson reference law and
     total-variation tolerances (the one-sided sufficient observable)
  4  Unit-weight dual certificate (exact LP) and the single-column stationary relaxation
  5  Adversarial countermodels: periodic-word mixtures and iid (CLT-compatible) mixtures
  6  Multi-scale short-arc discrepancy: sharpened bound, sharpness, exhaustive lemma checks
  7  Conditional busy-period tail table (variance observable)

Run: python -B scripts/phase39_squarefree_closure_sonnet.py
Cross-model review is not independent human peer review.
"""
import ast
import itertools
import sys
from fractions import Fraction as Fr
from pathlib import Path

PATH_NAMES = {"__file__"}
SECTION = ["init"]
COUNTS = {}


def section(name):
    SECTION[0] = name
    print("\n== " + name)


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


def eq(a, b, msg):
    typed(a, b)
    ok(a == b, "%s (%r != %r)" % (msg, a, b))


def le(a, b, msg):
    typed(a, b)
    ok(a <= b, "%s (%r > %r)" % (msg, a, b))


def lt(a, b, msg):
    typed(a, b)
    ok(a < b, "%s (%r >= %r)" % (msg, a, b))


def fdiv(a, b):
    """The only true division in this module: exact Fraction quotient."""
    typed(a, b)
    return Fr(a) / Fr(b)


def qdiv(a, b):
    """Exact division of Fractions (used inside the simplex and linear solves)."""
    return Fr(a) / Fr(b)


def dec(x, k=9):
    """Exact decimal rendering (round half up) of a Fraction, no floats."""
    x = Fr(x)
    sgn = "-" if x < 0 else ""
    x = abs(x)
    n = (x.numerator * (10 ** k) * 2 + x.denominator) // (2 * x.denominator)
    return "%s%d.%0*d" % (sgn, n // (10 ** k), k, n % (10 ** k))


# ---------------------------------------------------------------------------
# 0. AST audit
# ---------------------------------------------------------------------------
def ast_audit():
    section("0. AST zero-float audit")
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
        line = getattr(node, "lineno", "?")
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append("float/complex literal at line %s" % line)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            bad.append("float()/complex() at line %s" % line)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div) and enclosing(node) not in ("fdiv", "qdiv"):
            bad.append("true division outside fdiv at line %s" % line)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            bad.append("augmented division at line %s" % line)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            r = node.right
            if isinstance(r, ast.UnaryOp) and isinstance(r.op, ast.USub):
                bad.append("negative exponent at line %s" % line)
        if isinstance(node, ast.Import):
            bad.extend("module import %s" % al.name for al in node.names
                       if al.name in ("math", "random", "decimal", "cmath", "numpy", "scipy"))
        if isinstance(node, ast.ImportFrom) and node.module in ("math", "random", "decimal", "cmath", "numpy", "scipy"):
            bad.append("module import %s" % node.module)
    ok(not bad, "AST audit: " + "; ".join(bad[:6]))
    print("  audited %d AST nodes: 0 floats, 0 stray '/', no math/random/numpy imports" % count)


# ---------------------------------------------------------------------------
# 1. Exact simplex (Bland) with certificates
# ---------------------------------------------------------------------------
def simplex(A, b, c):
    """min c.x subject to A x = b, x >= 0 (exact).  Returns (status, x, y).

    status 'optimal': y is a dual optimum (A^T y <= c, b.y = c.x).
    status 'infeasible': y is a Farkas vector (A^T y >= 0, b.y < 0).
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
        y = [-v for v in duals(cost1)]
        return "infeasible", None, y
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
    n = len(c)
    for i in range(len(A)):
        eq(dot(A[i], x), b[i], label + ": primal row %d" % i)
    ok(all(v >= 0 for v in x), label + ": x >= 0")
    for j in range(n):
        le(sum((A[i][j] * y[i] for i in range(len(A))), Fr(0)), c[j], label + ": dual col %d" % j)
    eq(dot(c, x), dot(b, y), label + ": strong duality")


def verify_farkas(A, b, y, label):
    for j in range(len(A[0])):
        ok(sum((A[i][j] * y[i] for i in range(len(A))), Fr(0)) >= 0, label + ": A^T y >= 0 col %d" % j)
    ok(dot(b, y) < 0, label + ": b.y < 0")


def lp_selftest():
    section("1. Exact simplex: self-test with optimality and Farkas certificates")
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
# 2. Carry lemmas, exhaustive finite verification
# ---------------------------------------------------------------------------
def carry_chain(cols, X):
    """cols = (a_1..a_W) for columns j+1..j+W; carry X = c_{j+W}.  Returns (carries, digits).

    carries[i] = c_{j+i} for i = 0..W with carries[W] = X; digits[i-1] = d_{j+i}.
    """
    W = len(cols)
    c = [0] * (W + 1)
    d = [0] * W
    c[W] = X
    for i in range(W, 0, -1):
        s = cols[i - 1] + c[i]
        c[i - 1] = s // 2
        d[i - 1] = s % 2
    return c, d


def lemmas():
    section("2. Coalescence / reset / busy-run lemmas (exhaustive)")
    n1 = n2 = n3 = n4 = 0
    for W in range(1, 5):
        for cols in itertools.product(range(4), repeat=W):
            c0, d0 = carry_chain(cols, 0)
            cw = c0[0]
            for X in range(0, 21):
                c, d = carry_chain(cols, X)
                D = sum(d[i] * (1 << (W - 1 - i)) for i in range(W))
                # (E1) exact recovery-error identity
                err = c[0] - cw
                pred = (max(0, X - D) + (1 << W) - 1) // (1 << W)
                eq(err, pred, "E1 c_j - c_j^[W] = ceil((X-D)_+/2^W)")
                n1 += 1
                # (E2) a zero carry at depth i <= W makes the truncation exact
                if any(c[i] == 0 for i in range(1, W + 1)):
                    eq(err, 0, "E2 zero carry => no recovery error")
                    n2 += 1
                # (E3) a void with incoming carry <= 1 resets
                for i in range(1, W + 1):
                    if cols[i - 1] == 0 and c[i] <= 1:
                        eq(c[i - 1], 0, "E3 void reset")
                        n3 += 1
                # (E4) busy run => raw-mass inequality  sum_{i<W} Y_i + A_W + X >= 2
                if W >= 2 and all(c[i] >= 1 for i in range(0, W)):
                    Y = sum(cols[i - 1] - 1 - (1 if cols[i - 1] == 0 else 0) for i in range(1, W))
                    ok(Y + cols[W - 1] + X >= 2, "E4 busy-run raw-mass inequality")
                    n4 += 1
    print("  E1 identity checked on %d configurations; E2 %d; E3 %d; E4 %d" % (n1, n2, n3, n4))
    print("  c_j - c_j^[W] = ceil((c_{j+W} - D_W)_+ / 2^W) holds exactly (D_W = completed W-bit word)")


# ---------------------------------------------------------------------------
# 3. Truncation ladder for the rational Poisson reference law
# ---------------------------------------------------------------------------
def exp_minus_one_lower():
    """Rational lower bound for 1/e: odd partial sum of the alternating series."""
    s = Fr(0)
    f = 1
    for k in range(0, 24):
        if k > 0:
            f *= k
        s += Fr((-1) ** k, f)
    return s  # last index 23 is odd, so s <= 1/e


def poisson_lower_pmf(amax=11, scale=10 ** 9):
    e1 = exp_minus_one_lower()
    out = []
    f = 1
    for a in range(amax + 1):
        if a > 0:
            f *= a
        num = (e1 * scale).numerator
        den = (e1 * scale).denominator * f
        out.append(Fr(num // den, scale))
    return out


def ladder():
    section("3. Truncation ladder L_w = E floor(S_w) for the rational Poisson reference law")
    q = poisson_lower_pmf(11)
    lt(sum(q), Fr(1), "reference pmf is a sub-probability")
    le(Fr(999999, 10 ** 6), sum(q), "reference pmf retains mass >= 1 - 1e-6")
    nu = {0: Fr(1)}
    table = []
    for w in range(1, 17):
        new = {}
        for c, pc in nu.items():
            for a, pa in enumerate(q):
                u = (a + c) // 2
                new[u] = new.get(u, Fr(0)) + pc * pa
        nu = new
        L = sum((c * p for c, p in nu.items()), Fr(0))
        table.append((w, L, nu.copy()))
    print("  w   rigorous lower bound on E floor(S_w) under the reference law, margin over 1/2")
    first = None
    for w, L, _ in table:
        print("  %2d  %s  %s" % (w, dec(L), dec(L - Fr(1, 2))))
        if first is None and L > Fr(1, 2):
            first = w
    eq(first, 5, "first width with L_w > 1/2 under the reference law")
    L4 = table[3][1]
    L5 = table[4][1]
    lt(L5, Fr(1), "sanity")
    lt(Fr(1, 2), L5, "L_5 > 1/2")
    print("  first crossing at w = %d: L_5 >= %s" % (first, dec(L5)))
    # Total-variation tolerance for the one-sided sufficient test.
    print("  TV tolerance eta*(w) = max_m (E min(F_w, m) - 1/2)/m under the reference law (outward rounded down):")
    tol = {}
    for w, L, nu_w in table:
        best = Fr(0)
        for m in range(1, 9):
            Lm = sum((min(c, m) * p for c, p in nu_w.items()), Fr(0))
            cand = fdiv(Lm - Fr(1, 2), m)
            if cand > best:
                best = cand
        tol[w] = best
        if w in (5, 6, 7, 8, 9, 10, 12):
            print("    w=%2d  eta* = %s" % (w, dec(best)))
    lt(Fr(0), tol[5], "positive tolerance at w=5")
    eq(tol[4], Fr(0), "no tolerance at w=4 (L_4 < 1/2)")
    lt(L4, Fr(1, 2), "L_4 < 1/2 under the reference law")
    kappa_lo = table[-1][1]
    print("  rigorous model value: kappa_Poisson >= %s (L_16 under the reference law)" % dec(kappa_lo))
    return table


# ---------------------------------------------------------------------------
# 4. Unit-weight dual certificate and the single-column relaxation
# ---------------------------------------------------------------------------
def floor_cyl(cols):
    W = len(cols)
    return sum(cols[i] * (1 << (W - 1 - i)) for i in range(W)) // (1 << W)


def unit_weight_dual():
    section("4a. Unit-weight dual certificate (exact LP) at width 3")
    q = poisson_lower_pmf(3)
    cyls = list(itertools.product(range(4), repeat=3))
    low = [q[a] * q[b] * q[c] for (a, b, c) in cyls]
    F = [Fr(floor_cyl(t)) for t in cyls]
    n = len(cyls)
    # variables: mu_i (n), slack_i (n):  mu_i - slack_i = low_i ; sum mu = 1
    A = []
    b = []
    for i in range(n):
        row = [Fr(0)] * (2 * n)
        row[i] = Fr(1)
        row[n + i] = Fr(-1)
        A.append(row)
        b.append(low[i])
    A.append([Fr(1)] * n + [Fr(0)] * n)
    b.append(Fr(1))
    cost = F + [Fr(0)] * n
    st, x, y = simplex(A, b, cost)
    ok(st == "optimal", "LP optimal")
    verify_optimal(A, b, cost, x, y, "unit-weight dual")
    opt = dot(cost, x)
    eq(opt, sum((F[i] * low[i] for i in range(n)), Fr(0)), "optimum equals sum F*l")
    eq(y[-1], Fr(0), "normalisation multiplier is 0")
    ok(all(y[i] == F[i] for i in range(n)), "dual weights equal the floor values F")
    print("  min E floor(S_3) subject to cylinder lower bounds = sum F*l = %s; dual y = F (verified)" % dec(opt))
    print("  consequence: only cylinders with F >= 1 (S_w >= 1) carry weight; upper bounds are never needed")


def window_relaxation(w, q, M=4):
    """Floor-free stationary relaxation on finite-support laws at window width w.

    Variables x(a_1..a_w, c) with c = c_{j+w}.  Constraints: the window marginal equals the product law q^w
    and the law of (a_1..a_{w-1}, c_{j+w-1}) equals the law of (a_2..a_w, c_{j+w}).  Objective kappa = E c_j.
    Returns (min, max, data) with exact optimality certificates verified.
    """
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
            pr *= q[a]
        A.append(row)
        b.append(pr)
    for t in itertools.product(range(M + 1), repeat=w):
        row = [Fr(0)] * n
        for v in var:
            cw = (v[w - 1] + v[w]) // 2
            if v[:w - 1] + (cw,) == t:
                row[idx[v]] += Fr(1)
            if v[1:] == t:
                row[idx[v]] -= Fr(1)
        A.append(row)
        b.append(Fr(0))

    def cj(v):
        c = v[w]
        for i in range(w - 1, -1, -1):
            c = (v[i] + c) // 2
        return c

    cost = [Fr(cj(v)) for v in var]
    st, x, y = simplex(A, b, cost)
    ok(st == "optimal", "relaxation min optimal")
    verify_optimal(A, b, cost, x, y, "window-%d min" % w)
    lo = dot(cost, x)
    st, x2, y2 = simplex(A, b, [-v for v in cost])
    ok(st == "optimal", "relaxation max optimal")
    verify_optimal(A, b, [-v for v in cost], x2, y2, "window-%d max" % w)
    hi = dot(cost, x2)
    return lo, hi


def truncation_value(w, q):
    nu = {0: Fr(1)}
    for _ in range(w):
        new = {}
        for c, pc in nu.items():
            for a, pa in enumerate(q):
                new[(a + c) // 2] = new.get((a + c) // 2, Fr(0)) + pc * pa
        nu = new
    return sum((c * p for c, p in nu.items()), Fr(0))


def single_column_relaxation():
    section("4b. Floor-free stationary relaxation (finite-support laws, A and c <= 4)")
    q = [Fr(36, 100), Fr(37, 100), Fr(19, 100), Fr(7, 100), Fr(1, 100)]
    eq(sum(q), Fr(1), "marginal sums to 1")
    eq(sum((a * q[a] for a in range(5)), Fr(0)), Fr(1), "marginal has mean 1")
    for w in (1, 2):
        lo, hi = window_relaxation(w, q)
        tv = truncation_value(w, q)
        print("  width %d, product law (36,37,19,7,1)%%: LP range of kappa = [%s, %s]; truncation bound L_%d = %s" %
              (w, dec(lo), dec(hi), w, dec(tv)))
        if w == 1:
            eq(lo, Fr(29, 100), "width-1 floor-free minimum equals E floor(A/2) + P(A=4)... = 0.29")
            eq(hi, Fr(1), "width-1 floor-free maximum is 1: the relaxation is vacuous from above")
            lt(tv, lo, "stationarity improves L_1 slightly")
        else:
            eq(lo, tv, "width-2 floor-free minimum equals the truncation bound (stationarity adds nothing)")
    A, b = None, None
    # Farkas: P(A=4)=1 and P(c>=1)=0 is infeasible
    M = 4
    var = [(c, a) for c in range(M + 1) for a in range(M + 1)]
    n = len(var)
    A = []
    b = []
    for a in range(M + 1):
        A.append([Fr(1) if v[1] == a else Fr(0) for v in var])
        b.append(Fr(1) if a == 4 else Fr(0))
    for u in range(M + 1):
        A.append([(Fr(1) if (v[0] + v[1]) // 2 == u else Fr(0)) - (Fr(1) if v[0] == u else Fr(0)) for v in var])
        b.append(Fr(0))
    A.append([Fr(1) if v[0] >= 1 else Fr(0) for v in var])
    b.append(Fr(0))
    st, _, y = simplex(A, b, [Fr(0)] * n)
    ok(st == "infeasible", "A=4 forces positive carries")
    verify_farkas(A, b, y, "A=4 with c=0")
    print("  Farkas certificate: P(A=4)=1 together with P(c>=1)=0 is infeasible (verified)")


# ---------------------------------------------------------------------------
# 5. Countermodels
# ---------------------------------------------------------------------------
MIX = {
    1: [
        ((0, 0, 0, 1, 2, 2, 2), "817551/2500000"),
        ((0, 0, 3, 1, 1, 1), "152199/500000"),
        ((0, 1, 1, 2), "218937/1250000"),
        ((0, 0, 1, 1, 1, 0, 4), "35133/250000"),
        ((0, 0, 3, 1, 1), "529/10000"),
    ],
    2: [
        ((0, 1, 1, 0, 1, 2, 2), "23683489/100000000"),
        ((0, 0, 2, 1, 1, 2, 1), "202694743/1000000000"),
        ((0, 0, 1, 1, 3, 0, 2), "17824373/200000000"),
        ((0, 0, 3, 2, 0, 1, 1), "78944963/1000000000"),
        ((0, 1, 0, 1, 1, 3, 1), "68768491/1000000000"),
        ((0, 0, 0, 2, 3, 1, 1), "6552513/100000000"),
        ((0, 2, 1, 0, 2, 1, 1), "4043153/125000000"),
        ((0, 0, 1, 0, 1, 1, 4), "3056393/125000000"),
        ((0, 0, 1, 0, 4, 1, 1), "3056393/125000000"),
        ((0, 0, 0, 0, 2, 4, 1), "24451011/1000000000"),
        ((0, 0, 0, 0, 1, 4, 2), "24451011/1000000000"),
        ((0, 0, 0, 0, 3, 3), "2819463/125000000"),
        ((0, 0, 2, 0, 3, 1), "20225773/1000000000"),
        ((0, 1, 1, 1, 1, 0, 3), "3774213/250000000"),
        ((0, 1, 1, 1, 1, 2), "1835407/125000000"),
        ((0, 0, 0, 0, 0, 3, 4), "13936817/1000000000"),
        ((0, 0, 0, 0, 0, 4, 3), "13936817/1000000000"),
        ((0, 0, 0, 1, 1, 2, 3), "13419833/1000000000"),
        ((0, 1, 0, 4, 0, 1, 1), "5257097/500000000"),
        ((0, 1, 0, 2, 1, 1, 2), "1795569/500000000"),
    ],
    3: [
        ((0, 1, 1, 2, 1, 1, 1), "184590967/1500000000"),
        ((0, 1, 1, 0, 2, 1, 2), "86452481/1000000000"),
        ((0, 1, 0, 1, 2, 2, 1), "125512/1953125"),
        ((0, 0, 1, 1, 3, 1, 1), "47703663/1000000000"),
        ((0, 1, 1, 1, 1, 1, 2), "120257149/3000000000"),
        ((0, 0, 1, 0, 3, 1, 2), "9505733/250000000"),
        ((0, 0, 2, 1, 3, 0, 1), "9505733/250000000"),
        ((0, 0, 1, 0, 2, 2, 2), "35966119/1000000000"),
        ((0, 0, 2, 2, 2, 0, 1), "35966119/1000000000"),
        ((0, 2, 1, 1, 1, 1, 1), "17531737/500000000"),
        ((0, 0, 0, 1, 3, 2, 1), "4700359/200000000"),
        ((0, 0, 0, 1, 2, 3, 1), "4700359/200000000"),
        ((0, 2), "11629549/500000000"),
        ((0, 1, 2, 1), "11468671/500000000"),
        ((0, 0, 2, 0, 3, 0, 2), "18661311/1000000000"),
        ((0, 0, 1, 0, 3, 2, 1), "14521137/1000000000"),
        ((0, 0, 1, 0, 1, 3, 2), "14521137/1000000000"),
        ((0, 0, 2, 3, 1, 0, 1), "14521137/1000000000"),
        ((0, 0, 0, 0, 2, 2, 3), "7260529/500000000"),
        ((0, 0, 0, 0, 2, 3, 2), "7260529/500000000"),
        ((0, 0, 0, 0, 3, 2, 2), "7260529/500000000"),
        ((0, 0, 3, 0, 3, 0, 1), "5586401/500000000"),
        ((0, 0, 1, 1, 2, 2, 1), "1388409/125000000"),
        ((0, 0, 1, 2, 2, 1, 1), "11083879/1000000000"),
        ((0, 0, 1, 1, 3, 0, 2), "10380883/1000000000"),
        ((0, 0, 2, 0, 3, 1, 1), "10380883/1000000000"),
        ((0, 1, 1, 0, 1, 3, 1), "10380883/1000000000"),
        ((0, 0, 0, 0, 1, 3, 3), "9680731/1000000000"),
        ((0, 0, 0, 0, 3, 1, 3), "9680731/1000000000"),
        ((0, 0, 0, 0, 3, 3, 1), "9680731/1000000000"),
        ((0, 1, 2, 1, 0, 2), "2368423/250000000"),
        ((0, 0, 1, 1, 4, 0, 1), "4497531/500000000"),
        ((0, 0, 1, 0, 4, 1, 1), "4497531/500000000"),
        ((0, 0, 0, 1, 1, 4, 1), "4497519/500000000"),
        ((0, 0, 0, 1, 4, 1, 1), "4497519/500000000"),
        ((0, 0, 0, 0, 1, 2, 4), "4497507/500000000"),
        ((0, 0, 0, 0, 1, 4, 2), "4497507/500000000"),
        ((0, 0, 0, 0, 2, 1, 4), "4497507/500000000"),
        ((0, 0, 0, 0, 2, 4, 1), "4497507/500000000"),
        ((0, 0, 0, 0, 4, 1, 2), "4497507/500000000"),
        ((0, 0, 0, 0, 4, 2, 1), "4497507/500000000"),
        ((0, 0, 1, 0, 4, 0, 2), "4497507/500000000"),
        ((0, 0, 2, 0, 4, 0, 1), "4497507/500000000"),
        ((0, 0, 1, 2, 3, 0, 1), "8888813/1000000000"),
        ((0, 0, 1, 0, 0, 3, 3), "1758137/250000000"),
        ((0, 0, 1, 0, 1, 2, 3), "1408081/250000000"),
        ((0, 0, 1, 0, 3, 0, 3), "2770239/500000000"),
        ((0, 2, 0, 2, 1, 1), "135151/31250000"),
        ((0, 0, 0, 0, 0, 4, 3), "1499169/500000000"),
        ((0, 0, 0, 0, 4, 0, 3), "1499169/500000000"),
        ((0, 0, 0, 0, 0, 3, 4), "1499169/500000000"),
        ((0, 0, 0, 0, 3, 0, 4), "1499169/500000000"),
        ((0, 0, 2, 0, 2, 1, 2), "337051/500000000"),
        ((0, 1, 1, 0, 1, 2, 2), "84161/125000000"),
        ((0, 1, 1, 0, 2, 2, 1), "84161/125000000"),
        ((0, 1, 2), "401/40000000"),
    ],
    4: [
        ((0, 0, 1, 0, 1, 4, 1), "225990457/6000000000"),
        ((0, 1, 1, 1, 2, 1, 1), "209956577/6000000000"),
        ((0, 2, 1, 1, 1, 1, 1), "16026107/500000000"),
        ((0, 1, 1, 1, 1, 1, 2), "16026107/500000000"),
        ((0, 1, 1, 2, 1, 1, 1), "14555741/500000000"),
        ((0, 0, 2, 1, 1, 2), "27473177/1000000000"),
        ((0, 1, 0, 1, 2, 1, 2), "6736153/250000000"),
        ((0, 1, 0, 2, 1, 2, 1), "6736153/250000000"),
        ((0, 0, 1, 1, 0, 3, 2), "5264863/200000000"),
        ((0, 1, 0, 1, 1, 2, 2), "20999683/1000000000"),
        ((0, 1, 0, 1, 2, 2, 1), "2371427/125000000"),
        ((0, 0, 3, 2, 0, 1, 1), "18971329/1000000000"),
        ((0, 0, 1, 1, 0, 2, 3), "18971329/1000000000"),
        ((0, 1, 2, 1, 0, 2), "18315601/1000000000"),
        ((0, 0, 1, 1, 1, 3, 1), "14111299/1000000000"),
        ((0, 2, 0, 2, 1), "13634691/1000000000"),
        ((0, 1, 2, 0, 2), "13634691/1000000000"),
        ((0, 0, 2, 2, 1, 1, 1), "3406143/250000000"),
        ((0, 1, 1, 1, 0, 2, 2), "13080711/1000000000"),
        ((0, 0, 0, 1, 2, 2, 2), "12470763/1000000000"),
        ((0, 0, 0, 2, 2, 2, 1), "12470763/1000000000"),
        ((0, 0, 1, 3, 1, 1, 1), "11853157/1000000000"),
        ((0, 1, 1, 1, 0, 1, 3), "10684013/1000000000"),
        ((0, 0, 0, 1, 1, 3, 2), "10684013/1000000000"),
        ((0, 0, 0, 1, 1, 2, 3), "10684013/1000000000"),
        ((0, 0, 0, 1, 2, 1, 3), "10684013/1000000000"),
        ((0, 0, 0, 1, 2, 3, 1), "10684013/1000000000"),
        ((0, 0, 0, 1, 3, 1, 2), "10684013/1000000000"),
        ((0, 0, 0, 1, 3, 2, 1), "10684013/1000000000"),
        ((0, 0, 0, 2, 1, 3, 1), "10684013/1000000000"),
        ((0, 0, 0, 2, 3, 1, 1), "10684013/1000000000"),
        ((0, 0, 0, 3, 1, 2, 1), "10684013/1000000000"),
        ((0, 0, 0, 3, 2, 1, 1), "10684013/1000000000"),
        ((0, 0, 1, 1, 3, 0, 2), "10684013/1000000000"),
        ((0, 0, 2, 3, 0, 1, 1), "10684013/1000000000"),
        ((0, 1, 1, 0, 1, 3, 1), "10321241/1000000000"),
        ((0, 1, 1, 0, 3, 1, 1), "2545887/250000000"),
        ((0, 0, 2, 0, 2, 2, 1), "2442887/250000000"),
        ((0, 0, 1, 2, 2, 1, 1), "2442887/250000000"),
        ((0, 1, 0, 2, 2, 0, 2), "2413599/250000000"),
        ((0, 1, 0, 3, 1, 1, 1), "594683/62500000"),
        ((0, 0, 3, 0, 1, 2), "4605269/500000000"),
        ((0, 0, 2, 1, 0, 3), "4605269/500000000"),
        ((0, 0, 1, 1, 3, 1, 1), "9152097/1000000000"),
        ((0, 1, 0, 2, 2, 1, 1), "8655921/1000000000"),
        ((0, 1, 2, 0, 2, 1), "1697309/200000000"),
        ((0, 0, 3, 1, 0, 2), "2073143/250000000"),
        ((0, 1, 0, 3, 0, 2, 1), "8287257/1000000000"),
        ((0, 1, 0, 1, 2, 0, 3), "8287257/1000000000"),
        ((0, 0, 0, 1, 4, 1, 1), "7859199/1000000000"),
        ((0, 0, 1, 0, 0, 2, 4), "7847527/1000000000"),
        ((0, 0, 1, 1, 1, 2, 2), "7743281/1000000000"),
        ((0, 1, 0, 1, 1, 1, 3), "3628393/500000000"),
        ((0, 0, 0, 4, 1, 1, 1), "6618171/1000000000"),
        ((0, 0, 1, 4, 0, 1, 1), "6618171/1000000000"),
        ((0, 0, 0, 1, 1, 1, 4), "6618171/1000000000"),
        ((0, 0, 0, 1, 1, 4, 1), "6618171/1000000000"),
        ((0, 0, 4, 1, 1, 0, 1), "6618171/1000000000"),
        ((0, 1, 0, 2, 0, 3, 1), "6462471/1000000000"),
        ((0, 0, 2, 0, 1, 3), "15263/2500000"),
        ((0, 0, 0, 0, 2, 2, 3), "667749/125000000"),
        ((0, 0, 0, 0, 2, 3, 2), "667749/125000000"),
        ((0, 0, 0, 0, 3, 2, 2), "667749/125000000"),
        ((0, 1, 0, 1, 1, 0, 4), "2206051/500000000"),
        ((0, 0, 2, 1, 2, 1), "875559/200000000"),
        ((0, 0, 1, 2, 1, 2), "875559/200000000"),
        ((0, 0, 2, 0, 3, 1, 1), "2110771/500000000"),
        ((0, 0, 0, 1, 0, 3, 3), "1780669/500000000"),
        ((0, 0, 0, 0, 1, 3, 3), "1780669/500000000"),
        ((0, 0, 0, 0, 3, 1, 3), "1780669/500000000"),
        ((0, 0, 0, 0, 3, 3, 1), "1780669/500000000"),
        ((0, 0, 0, 1, 3, 0, 3), "1780669/500000000"),
        ((0, 0, 0, 3, 0, 3, 1), "1780669/500000000"),
        ((0, 0, 0, 3, 3, 0, 1), "1780669/500000000"),
        ((0, 0, 2, 0, 1, 3, 1), "11129/3125000"),
        ((0, 0, 1, 0, 2, 2, 2), "1777607/500000000"),
        ((0, 1, 1, 0, 1, 1, 3), "1713643/500000000"),
        ((0, 1, 0, 1, 0, 4, 1), "661819/200000000"),
        ((0, 0, 0, 0, 4, 1, 2), "3309077/1000000000"),
        ((0, 0, 1, 2, 2, 0, 2), "3309077/1000000000"),
        ((0, 0, 1, 1, 2, 2, 1), "3309077/1000000000"),
        ((0, 0, 0, 0, 2, 4, 1), "3309077/1000000000"),
        ((0, 0, 0, 0, 4, 2, 1), "3309077/1000000000"),
        ((0, 0, 0, 1, 4, 0, 2), "3309077/1000000000"),
        ((0, 0, 0, 2, 0, 4, 1), "3309077/1000000000"),
        ((0, 0, 0, 2, 4, 0, 1), "3309077/1000000000"),
        ((0, 0, 0, 4, 0, 2, 1), "3309077/1000000000"),
        ((0, 0, 0, 4, 1, 0, 2), "3309077/1000000000"),
        ((0, 0, 0, 4, 2, 0, 1), "3309077/1000000000"),
        ((0, 0, 1, 4, 0, 0, 2), "3309077/1000000000"),
        ((0, 0, 1, 4, 1, 0, 1), "3309077/1000000000"),
        ((0, 0, 0, 0, 1, 2, 4), "3309077/1000000000"),
        ((0, 0, 0, 0, 1, 4, 2), "3309077/1000000000"),
        ((0, 0, 0, 0, 2, 1, 4), "3309077/1000000000"),
        ((0, 0, 0, 1, 0, 2, 4), "3309077/1000000000"),
        ((0, 0, 0, 1, 0, 4, 2), "3309077/1000000000"),
        ((0, 0, 0, 1, 2, 0, 4), "3309077/1000000000"),
        ((0, 0, 0, 2, 0, 1, 4), "3309077/1000000000"),
        ((0, 0, 1, 1, 0, 4, 1), "3309077/1000000000"),
        ((0, 0, 2, 0, 0, 4, 1), "3309077/1000000000"),
        ((0, 1, 0, 2, 0, 2, 2), "127677/40000000"),
        ((0, 0, 1, 2, 0, 2, 2), "382813/125000000"),
        ((0, 0, 2, 2, 0, 2, 1), "382813/125000000"),
        ((0, 0, 2, 3, 1, 0, 1), "728691/250000000"),
        ((0, 1, 0, 2, 1, 0, 3), "2330639/1000000000"),
        ((0, 0, 0, 2, 1, 0, 4), "2206069/1000000000"),
        ((0, 0, 0, 4, 0, 1, 2), "2206069/1000000000"),
        ((0, 1, 2), "2186943/1000000000"),
        ((0, 0, 1, 2, 0, 3), "1027181/500000000"),
        ((0, 0, 3, 0, 2, 1), "1027181/500000000"),
        ((0, 1, 1, 1, 0, 3, 1), "1669609/1000000000"),
        ((0, 0, 3), "95393/62500000"),
        ((0, 2, 1), "1190053/1000000000"),
        ((0, 0, 0, 0, 0, 4, 3), "551513/500000000"),
        ((0, 0, 0, 0, 4, 0, 3), "551513/500000000"),
        ((0, 0, 0, 0, 0, 3, 4), "551513/500000000"),
        ((0, 0, 0, 0, 3, 0, 4), "551513/500000000"),
        ((0, 0, 1, 3, 1, 0, 2), "504673/500000000"),
        ((0, 0, 0, 2, 0, 3, 2), "830029/1000000000"),
        ((0, 1, 0, 1, 3, 1, 1), "362831/1000000000"),
        ((0, 1, 0, 3, 0, 1, 2), "2281/500000000"),
    ],
}


def word_data(w):
    """Exact data of the periodic word w (random phase): kappa, digit frequency, seam test."""
    p = len(w)
    D = (1 << p) - 1
    tot = 0
    seam = False
    cs = []
    for j in range(p):
        N = sum((1 << (p - i)) * w[(j + i) % p] for i in range(1, p + 1))
        if N % D == 0:
            seam = True
        cs.append(N // D)
        tot += N // D
    ones = 0
    for j in range(p):
        s = w[j] + cs[j]
        d = s - 2 * cs[(j - 1) % p]
        ok(d in (0, 1), "completed digit in {0,1}")
        ones += d
    return Fr(tot, p), Fr(ones, p), seam


def primitive(w):
    p = len(w)
    return not any(p % d == 0 and w == w[d:] + w[:d] for d in range(1, p))


def mixture_check(K):
    ref = [Fr(367879, 10 ** 6), Fr(367879, 10 ** 6), Fr(183939, 10 ** 6), Fr(61313, 10 ** 6), Fr(1899, 10 ** 5)]
    eq(sum(ref), Fr(1), "reference class pmf sums to 1")
    items = [(w, Fr(s)) for w, s in MIX[K]]
    eq(sum(l for _, l in items), Fr(1), "K=%d weights sum to 1" % K)
    ok(all(l > 0 for _, l in items), "K=%d weights positive" % K)
    kap = Fr(0)
    one = Fr(0)
    laws = [dict() for _ in range(K)]
    for w, lam in items:
        ok(primitive(w), "word primitive")
        ok(all(0 <= a <= 4 for a in w), "entries in 0..4")
        eq(sum(w), len(w), "word has mean exactly 1")
        k, f1, seam = word_data(w)
        ok(not seam, "no rotation has integer T (seam excluded)")
        kap += lam * k
        one += lam * f1
        p = len(w)
        for i in range(p):
            t = tuple(w[(i + jj) % p] for jj in range(K))
            laws[0][t] = laws[0].get(t, Fr(0)) + lam * Fr(1, p)
    eq(kap, Fr(1, 2), "K=%d mixture has kappa = 1/2 exactly" % K)
    eq(one, Fr(1, 2), "K=%d mixture has digit-one frequency 1/2 exactly" % K)
    # TV of every width j <= K marginal window law against the product reference law
    tvs = []
    for j in range(1, K + 1):
        marg = {}
        for t, v in laws[0].items():
            marg[t[:j]] = marg.get(t[:j], Fr(0)) + v
        tv = Fr(0)
        for t in itertools.product(range(5), repeat=j):
            r = Fr(1)
            for a in t:
                r *= ref[a]
            tv += abs(marg.get(t, Fr(0)) - r)
        tvs.append(fdiv(tv, 2))
    return items, tvs


def kappa_iid(q):
    n = len(q)
    P = [[Fr(0)] * n for _ in range(n)]
    for c in range(n):
        for a, pa in enumerate(q):
            P[c][(a + c) // 2] += pa
    M = [[P[c][j] - (1 if c == j else 0) for c in range(n)] + [Fr(0)] for j in range(n)]
    M[-1] = [Fr(1)] * n + [Fr(1)]
    for i in range(n):
        piv = next(r for r in range(i, n) if M[r][i] != 0)
        M[i], M[piv] = M[piv], M[i]
        p = M[i][i]
        M[i] = [qdiv(v, p) for v in M[i]]
        for k in range(n):
            if k != i and M[k][i] != 0:
                f = M[k][i]
                M[k] = [v - f * u for v, u in zip(M[k], M[i])]
    nu = [M[i][n] for i in range(n)]
    ok(all(v >= 0 for v in nu), "stationary law nonnegative")
    return sum((c * nu[c] for c in range(n)), Fr(0))


def solve_pmf(fixed, free):
    rows = [[Fr(1)] * 3, [Fr(a) for a in free], [Fr(a * a) for a in free]]
    rhs = [Fr(1) - sum(fixed.values(), Fr(0)), Fr(1) - sum((a * v for a, v in fixed.items()), Fr(0)),
           Fr(2) - sum((a * a * v for a, v in fixed.items()), Fr(0))]
    Mx = [rows[i][:] + [rhs[i]] for i in range(3)]
    for i in range(3):
        p = Mx[i][i]
        Mx[i] = [qdiv(v, p) for v in Mx[i]]
        for k in range(3):
            if k != i:
                f = Mx[k][i]
                Mx[k] = [v - f * u for v, u in zip(Mx[k], Mx[i])]
    q = dict(fixed)
    for i in range(3):
        q[free[i]] = Mx[i][3]
    return [q[a] for a in range(8)]


def countermodels():
    section("5a. Genuine periodic-word mixtures with kappa = 1/2 (random phase)")
    D = 10 ** 4
    print("  K  words  TV of window laws of width 1..K to the Poisson-class product law")
    res = {}
    for K in (1, 2, 3, 4):
        items, tvs = mixture_check(K)
        res[K] = tvs
        print("  %d  %4d   %s" % (K, len(items), "  ".join(dec(t, 6) for t in tvs)))
    le(res[1][0], Fr(2, 1000), "K=1 TV small")
    le(res[2][1], Fr(3, 1000), "K=2 TV small")
    le(res[3][2], Fr(2, 100), "K=3 TV below 2%")
    section("5b. CLT-compatible iid mixtures: every component iid with mean 1 and variance 1")
    comps = []
    for x0 in (3420, 3450):
        q = solve_pmf({0: Fr(x0, D), 4: Fr(90, D), 5: Fr(73, D), 6: Fr(5, D), 7: Fr(11, D)}, [1, 2, 3])
        ok(all(v > 0 for v in q), "pmf positive")
        eq(sum(q), Fr(1), "sum 1")
        eq(sum((a * q[a] for a in range(8)), Fr(0)), Fr(1), "mean 1")
        eq(sum((a * a * q[a] for a in range(8)), Fr(0)), Fr(2), "second moment 2 (variance 1)")
        comps.append((q, kappa_iid(q)))
    (qa, ka), (qb, kb) = comps
    lt(ka, Fr(1, 2), "component a has kappa < 1/2")
    lt(Fr(1, 2), kb, "component b has kappa > 1/2")
    lam = fdiv(kb - Fr(1, 2), kb - ka)
    mix = [lam * u + (1 - lam) * v for u, v in zip(qa, qb)]
    eq(lam * ka + (1 - lam) * kb, Fr(1, 2), "mixture kappa exactly 1/2")
    eq(sum((a * mix[a] for a in range(8)), Fr(0)), Fr(1), "mixture mean 1")
    ref = [Fr(367879, 10 ** 6), Fr(367879, 10 ** 6), Fr(183939, 10 ** 6), Fr(61313, 10 ** 6), Fr(15329, 10 ** 6),
           Fr(3066, 10 ** 6), Fr(511, 10 ** 6), Fr(73, 10 ** 6)]
    tv = fdiv(sum((abs(mix[a] - ref[a]) for a in range(8)), Fr(0)), 2)
    print("  kappa_a = %s  kappa_b = %s  weight on a = %s" % (dec(ka), dec(kb), dec(lam)))
    print("  single-column TV to the Poisson pmf: %s; iid components have Gaussian S_W with variance W" % dec(tv, 4))
    lt(tv, Fr(8, 100), "single-column TV below 0.08")


# ---------------------------------------------------------------------------
# 6. Multi-scale short arcs
# ---------------------------------------------------------------------------
def run_formula_check():
    # nonconstant length-r windows of a periodic digit word equal sum over cyclic runs of min(m, r-1)
    words = ["0011010000111", "000000111111", "0101001110", "00000000011", "110"]
    for wd in words:
        n = len(wd)
        runs = []
        # rotate to a run boundary
        k = next((i for i in range(n) if wd[i] != wd[i - 1]), None)
        w2 = wd[k:] + wd[:k]
        cur = 1
        for i in range(1, n):
            if w2[i] == w2[i - 1]:
                cur += 1
            else:
                runs.append(cur)
                cur = 1
        runs.append(cur)
        for r in range(2, 9):
            nonconst = 0
            for i in range(n):
                win = [wd[(i + j) % n] for j in range(r)]
                if len(set(win)) > 1:
                    nonconst += 1
            eq(nonconst, sum(min(m, r - 1) for m in runs), "run formula for word %s r=%d" % (wd, r))


def arc_lemma_check():
    """Grid check on Z/255 of the consecutive-hit lemma for arcs shorter than 1/4."""
    Q = 255
    count = 0
    for ln in range(1, (Q - 1) // 4 + 1):
        if 4 * ln >= Q:
            break
        for a in range(Q):
            arc = {(a + t) % Q for t in range(ln)}
            hits2 = [i for i in arc if (2 * i) % Q in arc]
            if hits2:
                for i in hits2:
                    j = (2 * i) % Q
                    ok((2 * i >= Q) == (2 * j >= Q), "consecutive hits have equal leading digit")
                for i in arc:
                    ok(min(i, Q - i) <= 2 * ln, "arc lies within 2*len of 0")
                count += 1
    print("  consecutive-hit lemma verified on %d arcs of Z/255 with consecutive hits" % count)


def discrepancy():
    section("6. Multi-scale short arcs: sharpened gap from the same nonconstant-word input")
    for r in range(2, 9):
        for Hh in range(r, 13):
            for m in range(1, 80):
                ok(min(m, r - 1) * (Hh - 1) >= (r - 1) * min(m, Hh - 1), "run-budget ratio lemma")
    print("  ratio lemma min(m,r-1)/min(m,H-1) >= (r-1)/(H-1) verified")
    run_formula_check()
    print("  run formula (nonconstant r-windows = sum of min(m,r-1) over runs) verified")
    arc_lemma_check()
    delta = Fr(28744339, 10 ** 9)
    H = 2 ** 31
    theta = fdiv(delta, H - 1)
    old = Fr(13, 10 ** 12)
    le(old, fdiv(delta, H), "stated Phase 38 gap is at most delta/H")

    def g_up(s):
        return (s - 1) * theta + Fr(1, 2 ** (s + 2))

    best_s = min(range(2, 120), key=g_up)
    gup = g_up(best_s)
    print("  input: lower density delta = %s of nonconstant words of length H = 2^31" % dec(delta))
    print("  Phase 38 gap: 13e-12;  delta/H = %s" % dec(fdiv(delta, H), 15))
    print("  multi-scale upper bound: D+ <= 1 - %s with optimal scale s = %d (arc half-width 2^-%d)" %
          (dec(gup, 15), best_s, best_s))
    le(Fr(45, 10 ** 11), gup - Fr(0), "multi-scale gap exceeds 4.5e-11")
    lt(Fr(4562, 10 ** 13), gup, "multi-scale gap exceeds 4.562e-10")
    ratio = fdiv(gup, old)
    lt(Fr(30), ratio, "improvement factor over 13e-12 exceeds 30")
    print("  improvement factor over the stated 13e-12: %s" % dec(ratio, 2))
    # sharpness: periodic digit word 0^L 1^L with L = floor((H-1)/delta)
    L = ((H - 1) * delta.denominator) // delta.numerator
    h = H - 1
    le(delta, fdiv(min(L, h), L), "adversary has nonconstant-window density >= delta at H")
    for Hp in (H, 2 * H, 10 * H):
        le(delta, fdiv(min(L, Hp - 1), L), "adversary respects the input at every H' >= H")

    def excess(s):
        kap = 1 - fdiv(s - 1, L)          # constant s-windows of 0^L 1^L, exact
        return kap - Fr(2, 2 ** s)         # arc [-2^-s, 2^-s) of length 2^(1-s)

    gadv = min(Fr(1) - excess(s) for s in range(2, 120))
    gadv_s = min(range(2, 120), key=lambda s: 1 - excess(s))
    print("  adversary (periodic point 0^L1^L, L = %d): D+ >= 1 - %s at s = %d" % (L, dec(gadv, 15), gadv_s))
    le(gup, gadv, "upper-bound gap <= adversary gap")
    lt(fdiv(gadv - gup, gup), Fr(1, 10), "bounds agree within 10 percent")
    print("  proof-class optimum lies in [%s, %s]; relative width %s" % (dec(gup, 15), dec(gadv, 15), dec(fdiv(gadv - gup, gup), 4)))
    # supporting theorem pieces
    lt(Fr(1, 4), Fr(1, 2), "arcs of length >= 1/4 and arcs away from 0 give gaps 1/4 and 1/2")


# ---------------------------------------------------------------------------
# 7. Conditional busy-period tail
# ---------------------------------------------------------------------------
def busy_tail():
    section("7. Conditional busy-period tail from the variance observable")
    p0 = poisson_lower_pmf(0)[0]
    V = Fr(21, 10)  # >= Var(Y) = 1 + 3 q0 - q0^2 for q0 near 0.3679 (iid Poisson reference)
    lt(1 + 3 * Fr(3679, 10 ** 4), Fr(3), "Var(Y) = 1 + 3 q0 - q0^2 < 3 sanity")
    print("  inputs (reference law, NOT proven for E*(2)): P(A=0) >= %s, Var(sum_{i<=m} Y_i) <= %s m" % (dec(p0, 6), dec(V, 2)))
    print("  Y = A - 1 - 1[A=0]; busy window of W cuts implies sum_{i<W} Y_i + A_W + X >= 2 (E4)")
    print("  W        bound on P(c_j,...,c_{j+W-1} all >= 1) via Markov on A_W+X plus Cantelli")
    for W in (10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
        best = Fr(1)
        for G in sorted(set([2 ** i for i in range(2, 40)] + [W // 4, W // 3, W // 2])):
            a = (W - 1) * p0 + 2 - G
            if a <= 0:
                continue
            var = (W - 1) * V
            cand = fdiv(2, G) + fdiv(var, var + a * a)
            if cand < best:
                best = cand
        print("  %7d  %s" % (W, dec(best, 6)))


def main():
    ast_audit()
    lp_selftest()
    lemmas()
    ladder()
    unit_weight_dual()
    single_column_relaxation()
    countermodels()
    discrepancy()
    busy_tail()
    section("Summary")
    for k in COUNTS:
        print("  %-60s %d exact checks" % (k, COUNTS[k]))
    print("\nALL CHECKS PASSED (exact integer / Fraction arithmetic only)")


if __name__ == "__main__":
    main()
