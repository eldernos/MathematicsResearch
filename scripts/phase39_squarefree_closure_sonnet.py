#!/usr/bin/env python3
"""Phase 39 W1-A-Sonnet: carry-closure dual certificates, reduced observables, countermodels.

Pure standard library, exact integer / Fraction arithmetic only.  Zero floats (AST audited).
Companion of notes/phase39/w1-squarefree-closure-sonnet.md.

Sections
  0  AST zero-float audit
  1  Exact simplex with primal/dual optimality and Farkas certificates (self-test)
  2  Exhaustive finite verification of the coalescence / reset / busy-run lemmas, the one-sided nested-floor
     inequality (A-C1) and the split estimate err <= 1[D < 2^(W-m)] + X/2^(W-m) (A-M2)
  2b Carry/seam hypotheses: the A == 1 counterexample, canonical carry, first passage on periodic words (A-C1)
  3  Truncation ladder L_w = E floor(S_w) for a rational Poisson reference law with outward lower AND upper
     enclosures (A-M1), direct weighted-sum convolution and first-passage layers tau_t (A-M4), and
     total-variation tolerances eta = 0.00127 (width 5, cap 3) / 0.0049 (width 8, cap 2) (A-C2)
  4  Unit-weight dual certificate (exact LP, primal attainment) and the single-column stationary relaxation
  5  Adversarial countermodels: periodic-word mixtures (binned and certified unbinned TV, A-M3) and iid mixtures
  6  Multi-scale short-arc discrepancy over ALL scales (A-C3): length > 1/8, dyadic scale s <= H via finite-prefix
     runs with uniform O(H) loss, s > H via monotonicity, circle-distance seam lemma, sharpness (A-M5), handoff (A-m2)
  7  Conditional busy-period tail table (variance observable, Cantelli domain 0 < G < (W-1)p_*+2)

Floats: none in certificate arithmetic (AST audited).  Decimal renderings of bounds are directed (decf/decc).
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


def _fmt(n, k):
    sgn = "-" if n < 0 else ""
    n = abs(n)
    return "%s%d.%0*d" % (sgn, n // (10 ** k), k, n % (10 ** k))


def dec(x, k=9):
    """Exact decimal rendering (round half up) of a Fraction, no floats.  Display of exact values only;
    certified lower/upper bounds are printed with decf/decc."""
    x = Fr(x)
    sgn = "-" if x < 0 else ""
    x = abs(x)
    n = (x.numerator * (10 ** k) * 2 + x.denominator) // (2 * x.denominator)
    return "%s%d.%0*d" % (sgn, n // (10 ** k), k, n % (10 ** k))


def decf(x, k=9):
    """Exact decimal rendering rounded DOWN (outward for lower bounds)."""
    x = Fr(x)
    return _fmt((x.numerator * (10 ** k)) // x.denominator, k)


def decc(x, k=9):
    """Exact decimal rendering rounded UP (outward for upper bounds)."""
    x = Fr(x)
    return _fmt(-((-x.numerator * (10 ** k)) // x.denominator), k)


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
    n1 = n2 = n3 = n4 = n4w1 = n5 = n6 = 0
    for W in range(1, 5):
        for cols in itertools.product(range(4), repeat=W):
            c0, d0 = carry_chain(cols, 0)
            cw = c0[0]
            V = sum(cols[i - 1] * (1 << (W - i)) for i in range(1, W + 1))
            eq(cw, V >> W, "truncated carry from initial carry 0 is floor(V_W/2^W)")
            for X in range(0, 21):
                c, d = carry_chain(cols, X)
                D = sum(d[i] * (1 << (W - 1 - i)) for i in range(W))
                # (A-C1) nested floor identity c_j = floor((V_W + c_{j+W})/2^W) and the one-sided inequality
                eq(c[0], (V + X) >> W, "A-C1 c_j = floor((V_W + c_{j+W})/2^W)")
                ok(c[0] >= (V >> W), "A-C1 c_j >= floor(S_W) for every incoming carry X >= 0")
                n5 += 1
                # (E1) exact recovery-error identity
                err = c[0] - cw
                pred = (max(0, X - D) + (1 << W) - 1) // (1 << W)
                eq(err, pred, "E1 c_j - c_j^[W] = ceil((X-D)_+/2^W)")
                n1 += 1
                # (A-M2) split estimate err <= 1[D < 2^(W-m)] + X/2^(W-m), 1 <= m <= W (integer form)
                for m in range(1, W + 1):
                    t = 1 << (W - m)
                    ok(err * t <= (t if D < t else 0) + X, "A-M2 err <= 1[D<2^(W-m)] + X/2^(W-m)")
                    n6 += 1
                # (E2) a zero carry at depth i <= W makes the truncation exact
                if any(c[i] == 0 for i in range(1, W + 1)):
                    eq(err, 0, "E2 zero carry => no recovery error")
                    n2 += 1
                # (E3) a void with incoming carry <= 1 resets
                for i in range(1, W + 1):
                    if cols[i - 1] == 0 and c[i] <= 1:
                        eq(c[i - 1], 0, "E3 void reset")
                        n3 += 1
                # (E4) busy run => raw-mass inequality  sum_{i<W} Y_i + A_W + X >= 2   (W = 1 is immediate)
                if all(c[i] >= 1 for i in range(0, W)):
                    Y = sum(cols[i - 1] - 1 - (1 if cols[i - 1] == 0 else 0) for i in range(1, W))
                    ok(Y + cols[W - 1] + X >= 2, "E4 busy-run raw-mass inequality")
                    if W == 1:
                        n4w1 += 1
                    else:
                        n4 += 1
    print("  E1 identity checked on %d configurations; E2 %d; E3 %d; E4 %d (W>=2) + %d (W=1)" % (n1, n2, n3, n4, n4w1))
    print("  A-C1 nested-floor identity and one-sided inequality: %d configurations; A-M2 split estimate: %d" % (n5, n6))
    print("  c_j - c_j^[W] = ceil((c_{j+W} - D_W)_+ / 2^W) holds exactly (D_W = completed W-bit word)")
    # W = 1: A_{j+1} + c_{j+1} = d_{j+1} + 2 c_j >= 2 whenever c_j >= 1.
    for A1 in range(0, 6):
        for c1 in range(0, 6):
            for d1 in (0, 1):
                if (A1 + c1 - d1) % 2 == 0 and (A1 + c1 - d1) // 2 >= 1:
                    ok(A1 + c1 >= 2, "W=1 busy inequality from the recurrence")


def carry_seam_checks():
    """A-C1: carry/seam hypotheses behind the tail and first-passage equalities."""
    section("2b. Carry/seam hypotheses (A-C1): recurrence alone gives only the one-sided bound")
    # A == 1: both c == 0 (d == 1) and c == 1 (d == 0) satisfy A_j + c_j = d_j + 2 c_{j-1}; T = 1 is an integer.
    ok(1 + 0 == 1 + 2 * 0, "A=1, c=0, d=1 satisfies the recurrence")
    ok(1 + 1 == 0 + 2 * 1, "A=1, c=1, d=0 satisfies the recurrence")
    for n in range(1, 65):
        lt(Fr(1) - Fr(1, 2 ** n), Fr(1), "partial sums S_n < 1 = T, so first passage never occurs although c = 1 is allowed")
    print("  A==1: c==0 and c==1 both solve the recurrence; T = 1 is an integer; S_n < 1 for every n")
    print("        => kappa = sum P(T>=t) and first passage genuinely need P(T in Z) = 0 (or the canonical carry)")
    # canonical carry floor(T) satisfies the recurrence, for every raw sequence
    n = 0
    for den in (1, 3, 7):
        for num in range(0, 20 * den):
            T = Fr(num, den)
            fl = num // den
            for a in range(0, 7):
                eq((a + fl) // 2, (a * den + num) // (2 * den), "floor((A+T)/2) = floor((A+floor T)/2)")
                dd = (a + fl) - 2 * ((a + fl) // 2)
                ok(dd in (0, 1), "canonical completed digit is a bit")
                n += 1
    print("  canonical carry c = floor(T) satisfies the recurrence: %d checks" % n)
    # first passage on periodic words with no integer T (seam excluded), all thresholds t <= 4
    words = [(0, 0, 3, 1, 1, 1), (0, 1, 1, 2), (0, 0, 1, 1, 1, 0, 4), (0, 2, 1, 1, 1, 1, 1)]
    cnt = 0
    for w in words:
        p = len(w)
        D = (1 << p) - 1
        for j in range(p):
            Nj = sum((1 << (p - i)) * w[(j + i) % p] for i in range(1, p + 1))
            ok(Nj % D != 0, "T not an integer on this rotation")
            T = Fr(Nj, D)
            for t in range(1, 5):
                reached = False
                Sx = Fr(0)
                for i in range(1, p + 6):
                    Sx += Fr(w[(j + i) % p], 2 ** i)
                    if Sx >= t:
                        reached = True
                        break
                eq(1 if reached else 0, 1 if T >= t else 0, "first passage tau_t finite iff T >= t when T is not an integer")
                cnt += 1
    print("  tau_t finite <=> floor(T) >= t on %d periodic cases with T not an integer" % cnt)
    print("  seam word (1,): T = 1, floor(T) = 1, yet S_n < 1 for every n: first passage misses T = t exactly")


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


def exp_minus_one_upper():
    """Rational upper bound for 1/e: even partial sum of the alternating series."""
    s = Fr(0)
    f = 1
    for k in range(0, 23):
        if k > 0:
            f *= k
        s += Fr((-1) ** k, f)
    return s  # last index 22 is even, so s >= 1/e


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


def poisson_upper_pmf(amax=11, scale=10 ** 9):
    """Outward upper enclosure of the Poisson(1) pmf: ceil(scale * e_hi / a!) / scale."""
    e2 = exp_minus_one_upper()
    out = []
    f = 1
    for a in range(amax + 1):
        if a > 0:
            f *= a
        val = (e2 * scale) * Fr(1, f)
        out.append(Fr(-((-val.numerator) // val.denominator), scale))
    return out


def conv_V(q, w):
    """Distribution of V_w = sum_{i<=w} 2^(w-i) A_i (so S_w = V_w/2^w) by direct weighted-sum convolution of a
    (sub-probability) pmf q.  Independent of the carry recursion."""
    dist = {0: Fr(1)}
    for _ in range(w):
        new = {}
        for v, pv in dist.items():
            for a, pa in enumerate(q):
                key = 2 * v + a
                new[key] = new.get(key, Fr(0)) + pv * pa
        dist = new
    return dist


def surv(dist, w, t):
    return sum((p for v, p in dist.items() if v >= (t << w)), Fr(0))


def ladder():
    section("3. Truncation ladder L_w = E floor(S_w) for the rational Poisson reference law")
    q = poisson_lower_pmf(11)
    qh = poisson_upper_pmf(11)
    lt(sum(q), Fr(1), "reference pmf is a sub-probability")
    le(Fr(999999, 10 ** 6), sum(q), "reference pmf retains mass >= 1 - 1e-6")
    for a in range(12):
        le(q[a], qh[a], "enclosure order")
        le(qh[a] - q[a], Fr(3, 10 ** 9), "enclosure width")
    m_ = sum(q)
    u_ = sum((a * q[a] for a in range(12)), Fr(0))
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
    # (A-M1) upper bound on the true Poisson value: the missing product measure R = P - P^lo has mass 1 - m^w and
    # E_R floor(S_w) <= E_R S_w = (1 - 2^-w)(1 - u m^(w-1)).
    print("  w   L_w (lower, rounded down)   U_w (upper, rounded up)   margin of L_w over 1/2 (rounded down)")
    first = None
    upper = {}
    for w, L, _ in table:
        Uw = L + (1 - Fr(1, 2 ** w)) * (1 - u_ * m_ ** (w - 1))
        upper[w] = Uw
        le(L, Uw, "L_w <= U_w")
        if w <= 8 or w == 16:
            print("  %2d  %s   %s   %s" % (w, decf(L), decc(Uw), decf(L - Fr(1, 2))))
        if first is None and L > Fr(1, 2):
            first = w
    eq(first, 5, "first width with L_w > 1/2 under the reference law")
    for w in (1, 2, 3, 4):
        lt(upper[w], Fr(1, 2), "certified: true Poisson E floor(S_%d) < 1/2" % w)
    lt(upper[4], Fr(491984, 10 ** 6), "A-M1: E floor(S_4) < 0.491984 for the true Poisson product")
    le(table[3][1], upper[4], "L_4 <= U_4")
    for w in range(1, 16):
        le(table[w - 1][1], table[w][1], "L_w monotone in w")
    L4 = table[3][1]
    L5 = table[4][1]
    lt(Fr(1, 2), L5, "L_5 > 1/2")
    print("  first crossing at w = %d certified on BOTH sides: U_4 = %s < 1/2 < L_5 = %s" % (first, decc(upper[4]), decf(L5)))
    # (A-M4) direct weighted-sum convolution cross-check and first-passage layers for w <= 8
    print("  direct weighted-sum convolution (V_w = 2 V_{w-1} + A_w) cross-check, survival P(S_w >= t) (rounded down):")
    dists = {w: conv_V(q, w) for w in range(0, 9)}
    for w in range(1, 9):
        total = Fr(0)
        for t in range(1, 12 * 2 + 1):
            s_t = surv(dists[w], w, t)
            total += s_t
            nu_w = table[w - 1][2]
            eq(s_t, sum((p for c, p in nu_w.items() if c >= t), Fr(0)), "survival by convolution = carry-chain survival")
        eq(total, table[w - 1][1], "sum of survival layers = E floor(S_w)")
        if w in (3, 4, 5, 6, 8):
            print("    w=%d  P(F>=1) >= %s  P(F>=2) >= %s  P(F>=3) >= %s" %
                  (w, decf(surv(dists[w], w, 1), 6), decf(surv(dists[w], w, 2), 6), decf(surv(dists[w], w, 3), 6)))
    fp = {}
    for t in (1, 2, 3):
        fp[t] = [surv(dists[i], i, t) - m_ * surv(dists[i - 1], i - 1, t) for i in range(1, 9)]
        for w in range(1, 9):
            eq(surv(dists[w], w, t), sum((m_ ** (w - i) * fp[t][i - 1] for i in range(1, w + 1)), Fr(0)),
               "survival = sum_i m^(w-i) first-passage_i  (sub-probability product measure)")
    print("  first-passage masses P(tau_1 = i), i=1..8, of the sub-probability product measure (rounded down):")
    print("    " + "  ".join(decf(v, 6) for v in fp[1]))
    # layered identity E floor(S_w) = sum_t sum_i m^(w-i) P(tau_t = i), verified for w <= 8 with all layers
    for w in range(1, 9):
        layered = Fr(0)
        for t in range(1, 25):
            if t in fp:
                layered += sum((m_ ** (w - i) * fp[t][i - 1] for i in range(1, w + 1)), Fr(0))
            else:
                ft = [surv(dists[i], i, t) - m_ * surv(dists[i - 1], i - 1, t) for i in range(1, w + 1)]
                layered += sum((m_ ** (w - i) * ft[i - 1] for i in range(1, w + 1)), Fr(0))
        eq(layered, table[w - 1][1], "E floor(S_w) = sum over layers t of first-passage masses tau_t")
    # Total-variation tolerance for the one-sided sufficient test.
    print("  TV tolerance eta*(w) = max_m (E min(F_w, m) - 1/2)/m under the reference law (outward rounded down):")
    tol = {}
    argm = {}
    Lm_best = {}
    for w, L, nu_w in table:
        best = Fr(0)
        bm = 0
        for m in range(1, 9):
            Lm = sum((min(c, m) * p for c, p in nu_w.items()), Fr(0))
            cand = fdiv(Lm - Fr(1, 2), m)
            if cand > best:
                best = cand
                bm = m
                Lm_best[w] = Lm
        tol[w] = best
        argm[w] = bm
        if w in (5, 6, 7, 8, 9, 10, 12):
            print("    w=%2d  eta* >= %s  (cap m = %d)" % (w, decf(best), bm))
    lt(Fr(0), tol[5], "positive tolerance at w=5")
    eq(tol[4], Fr(0), "no tolerance at w=4 (L_4 < 1/2 and U_4 < 1/2: the Poisson product itself fails)")
    lt(L4, Fr(1, 2), "L_4 < 1/2 under the reference law")
    # (A-C2) corrected tolerances with positive margins:  L^(m) - m*eta - 1/2 > margin
    eq(argm[5], 3, "width-5 cap m = 3")
    eq(argm[8], 2, "width-8 cap m = 2")
    eta5 = Fr(127, 10 ** 5)
    eta8 = Fr(49, 10 ** 4)
    lt(eta5, tol[5], "eta = 0.00127 < eta*(5)")
    lt(eta8, tol[8], "eta = 0.0049 < eta*(8)")
    marg5 = Lm_best[5] - 3 * eta5 - Fr(1, 2)
    marg8 = Lm_best[8] - 2 * eta8 - Fr(1, 2)
    lt(Fr(1308, 10 ** 8), marg5, "width-5 margin > 0.00001308")
    lt(Fr(7494, 10 ** 8), marg8, "width-8 margin > 0.00007494")
    # the old tolerance 0.0013 is NOT admissible at width 5
    lt(tol[5], Fr(13, 10 ** 4), "eta*(5) < 0.0013 (old claim fails)")
    print("  A-C2: eta = 0.00127 at width 5 (cap m=3): L_5^(3) - 3 eta - 1/2 > %s;  eta = 0.0049 at width 8 (cap m=2): > %s" %
          (decf(marg5, 8), decf(marg8, 8)))
    print("        (eta*(5) = %s is below the old 0.0013, so 0.0013 is not certified)" % decf(tol[5]))
    kappa_lo = table[-1][1]
    print("  rigorous model value: kappa_Poisson >= %s (L_16 under the reference law), so f_1 <= 1 - kappa < %s" %
          (decf(kappa_lo), decc(1 - kappa_lo)))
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
    # (A-M5) domain: feasible lower bounds with sum <= 1 and an available zero-cost cylinder; leftover mass goes there
    le(sum(low, Fr(0)), Fr(1), "cylinder lower bounds have total mass <= 1")
    zero = next(i for i in range(n) if F[i] == 0)
    mu = low[:]
    mu[zero] += 1 - sum(low, Fr(0))
    eq(sum(mu, Fr(0)), Fr(1), "leftover assigned to a zero-cost cylinder: mu is a probability vector")
    ok(all(mu[i] >= low[i] for i in range(n)), "mu >= lower bounds")
    eq(sum((F[i] * mu[i] for i in range(n)), Fr(0)), opt, "primal attainment: sum F mu = sum F l")
    print("  primal attainment verified by explicit mu (leftover mass %s on a zero-cost cylinder)" % dec(1 - sum(low, Fr(0)), 9))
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


def tv_enclosure_unbinned(marg, j, amax):
    """Certified upper bound on the total variation between a law marg on {0..amax}^j and the exact Poisson(1)
    product on N^j, via outward rational enclosures of the pmf and half the missing tail mass."""
    ql = poisson_lower_pmf(amax)
    qh = poisson_upper_pmf(amax)
    tot = Fr(0)
    for t in itertools.product(range(amax + 1), repeat=j):
        pl = Fr(1)
        ph = Fr(1)
        for a in t:
            pl *= ql[a]
            ph *= qh[a]
        mu = marg.get(t, Fr(0))
        tot += max(abs(mu - pl), abs(mu - ph))
    miss = 1 - sum(ql, Fr(0)) ** j          # >= P(some coordinate exceeds amax) for the exact law
    return fdiv(tot + miss, 2)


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
    # (A-M3) two distinct statements, reported separately:
    #   binned: TV of the width-j law, binned into classes {0,1,2,3,4+}, to the rational five-class product;
    #   unbinned: certified upper enclosure of the TV to the exact Poisson(1) product on N^j.
    tvs = []
    tvu = []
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
        tvu.append(tv_enclosure_unbinned(marg, j, 4))
    return items, tvs, tvu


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
    print("  K  words  binned TV (classes 0..4+) | certified UNBINNED TV upper enclosure to Poisson^j, widths 1..K")
    res = {}
    resu = {}
    for K in (1, 2, 3, 4):
        items, tvs, tvu = mixture_check(K)
        res[K] = tvs
        resu[K] = tvu
        print("  %d  %4d   %s   |   %s" % (K, len(items), "  ".join(dec(t, 6) for t in tvs),
                                          "  ".join(decc(t, 6) for t in tvu)))
    le(res[1][0], Fr(2, 1000), "K=1 binned TV small")
    le(res[2][1], Fr(3, 1000), "K=2 binned TV small")
    le(res[3][2], Fr(2, 100), "K=3 binned TV below 2%")
    for K in (1, 2, 3, 4):
        for j in range(K):
            le(res[K][j], resu[K][j], "binned TV <= unbinned TV (binning contracts total variation)")
    # report unbinned witnesses separately from the five-column sufficient regime of section 3
    lt(resu[1][0], Fr(5, 1000), "K=1 unbinned width-1 TV enclosure below 0.005")
    lt(resu[2][1], Fr(9, 1000), "K=2 unbinned width-2 TV enclosure below 0.009")
    lt(resu[3][2], Fr(27, 1000), "K=3 unbinned width-3 TV enclosure below 0.027")
    section("5b. CLT-compatible iid mixtures: every component iid with mean 1 and variance 1")
    comps = []
    for x0 in (3420, 3450):
        q = solve_pmf({0: Fr(x0, D), 4: Fr(90, D), 5: Fr(73, D), 6: Fr(5, D), 7: Fr(11, D)}, [1, 2, 3])
        ok(all(v > 0 for v in q), "pmf positive")
        eq(sum(q), Fr(1), "sum 1")
        eq(sum((a * q[a] for a in range(8)), Fr(0)), Fr(1), "mean 1")
        eq(sum((a * a * q[a] for a in range(8)), Fr(0)), Fr(2), "second moment 2 (variance 1)")
        # genuine floor carries: positive masses at 0 and 1 give an iid fair-bit subpopulation, hence a nonatomic
        # binary series (the integer seam has mass 0); repeated zeros reach carry state 0 from every state, and
        # state 0 is aperiodic (P[0][0] >= q_0 > 0), so the carry chain has a unique stationary law.
        ok(q[0] > 0 and q[1] > 0, "positive masses at 0 and 1")
        for c in range(8):
            cc = c
            while cc > 0:
                cc = cc // 2
            eq(cc, 0, "repeated zero arrivals reach carry state 0 from every state")
        comps.append((q, kappa_iid(q)))
    (qa, ka), (qb, kb) = comps
    lt(ka, Fr(1, 2), "component a has kappa < 1/2")
    lt(Fr(1, 2), kb, "component b has kappa > 1/2")
    lam = fdiv(kb - Fr(1, 2), kb - ka)
    mix = [lam * u + (1 - lam) * v for u, v in zip(qa, qb)]
    eq(lam * ka + (1 - lam) * kb, Fr(1, 2), "mixture kappa exactly 1/2")
    eq(sum((a * mix[a] for a in range(8)), Fr(0)), Fr(1), "mixture mean 1")
    # (A-M3) certified single-column TV to the exact Poisson pmf: outward enclosures on {0..7}, plus the missing tail
    marg = {(a,): mix[a] for a in range(8)}
    tvm = tv_enclosure_unbinned(marg, 1, 7)
    print("  kappa_a = %s  kappa_b = %s  weight on a = %s" % (dec(ka), dec(kb), dec(lam)))
    print("  single-column TV to the exact Poisson pmf <= %s (outward enclosure incl. half the tail mass beyond 7)" % decc(tvm, 6))
    print("  iid components have Gaussian S_W with variance W; the mixture is a witness for a class of mixtures only")
    lt(tvm, Fr(8, 100), "certified single-column TV below 0.08")
    lt(Fr(6, 100), tvm, "certified TV enclosure above 0.06 (sanity)")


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


def prefix_run_check():
    """A-C3 step 4 on FINITE PREFIXES: for a digit word d_1..d_L (L = N+H-1) let C_r(N) = #{0<=n<N: d_{n+1..n+r}
    nonconstant}, T = transitions k (d_k != d_{k+1}), m_k = k - (previous transition or 0).  Then
      S_r(N) := sum_{k<=N} min(m_k, r-1) <= C_r(N) <= S_r(N) + (r-1)       (uniform O(H) endpoint loss)
    and, for 2 <= s <= H,   (H-1) C_s(N) >= (s-1) C_H(N) - (s-1)(H-1)."""
    nchk = 0
    for H in (3, 4, 5, 6):
        for N in (3, 4, 5, 6, 7):
            L = N + H - 1
            for bits in range(1 << L):
                d = [(bits >> i) & 1 for i in range(L)]
                trans = [k for k in range(1, L) if d[k - 1] != d[k]]
                ms = {}
                prev = 0
                for k in trans:
                    ms[k] = k - prev
                    prev = k
                C = {}
                for r in range(2, H + 1):
                    c = 0
                    for n in range(N):
                        if len(set(d[n:n + r])) > 1:
                            c += 1
                    C[r] = c
                    Sr = sum(min(ms[k], r - 1) for k in trans if k <= N)
                    ok(Sr <= c <= Sr + (r - 1), "prefix run formula with one-sided O(H) endpoint loss")
                    nchk += 1
                for s in range(2, H + 1):
                    ok((H - 1) * C[s] >= (s - 1) * C[H] - (s - 1) * (H - 1), "prefix ratio inequality, uniform loss")
                    nchk += 1
    return nchk


def arc_lemma_check():
    """Circle check of the consecutive-hit lemma on Z/Q for ALL arc lengths: if some i and 2i both lie in an arc
    of ln consecutive points (grid length ln-1) then ||i|| <= ln-1 (since dist(i,2i)=||i||) and the whole arc lies
    within 2(ln-1) of 0."""
    count = 0
    for Q in (255, 100):
        for ln in range(1, Q // 2 + 1):
            for a in range(Q):
                arc = {(a + t) % Q for t in range(ln)}
                hits2 = [i for i in arc if (2 * i) % Q in arc]
                if hits2:
                    for i in hits2:
                        ok(min(i, Q - i) <= ln - 1, "dist(i, 2i) = ||i|| <= arc length")
                    for i in arc:
                        ok(min(i, Q - i) <= 2 * (ln - 1), "arc lies within 2*length of 0")
                    count += 1
    print("  consecutive-hit lemma (circle distance, all arc lengths) verified on %d arcs of Z/255 and Z/100" % count)


def scale_choice_check():
    """For 0 < l <= 1/8 the dyadic scale s = floor(log2(1/(2l))) satisfies s >= 2 and 2^(-s-2) < l <= 2^(-s-1)."""
    n = 0
    for den in (512, 1000, 997):
        for num in range(1, den // 8 + 1):
            ell = Fr(num, den)
            s = 0
            while Fr(2 ** (s + 2)) * ell <= 1:
                s += 1
            ok(Fr(2 ** (s + 1)) * ell <= 1 < Fr(2 ** (s + 2)) * ell, "s = floor(log2(1/(2 ell)))")
            ok(s >= 2, "s >= 2 for ell <= 1/8")
            lt(Fr(1, 2 ** (s + 2)), ell, "ell > 2^(-s-2)")
            le(ell, Fr(1, 2 ** (s + 1)), "ell <= 2^(-s-1)")
            n += 1
    return n


def discrepancy():
    section("6. Multi-scale short arcs: sharpened gap from the same nonconstant-word input")
    # step 4 ratio lemma: valid exactly for 2 <= s <= H
    for r in range(2, 9):
        for Hh in range(r, 13):
            for m in range(1, 80):
                ok(min(m, r - 1) * (Hh - 1) >= (r - 1) * min(m, Hh - 1), "run-budget ratio lemma (s <= H)")
    ok(not (min(1, 5 - 1) * (4 - 1) >= (5 - 1) * min(1, 4 - 1)), "ratio is FALSE beyond its domain: s = 5 > H = 4, m = 1")
    ok(not (min(1, 100) * (10 - 1) >= (100 - 1) * min(1, 10 - 1)), "ratio is FALSE beyond its domain: s = 101 > H = 10, m = 1")
    print("  ratio lemma min(m,s-1)/min(m,H-1) >= (s-1)/(H-1) verified for 2 <= s <= H and shown false for s > H (m = 1)")
    run_formula_check()
    print("  run formula (nonconstant r-windows = sum of min(m,r-1) over runs) verified on periodic words")
    nprefix = prefix_run_check()
    print("  finite-prefix run formula with uniform O(H) endpoint loss: %d exact checks over all words of length N+H-1" % nprefix)
    arc_lemma_check()
    nsc = scale_choice_check()
    print("  dyadic scale s = floor(log2(1/(2 ell))) >= 2 with 2^(-s-2) < ell <= 2^(-s-1): %d rational ell" % nsc)
    delta = Fr(28744339, 10 ** 9)
    H = 2 ** 31
    theta = fdiv(delta, H - 1)
    old = Fr(13, 10 ** 12)
    le(old, fdiv(delta, H), "stated Phase 38 gap is at most delta/H")

    def g(s):
        return (s - 1) * theta + Fr(1, 2 ** (s + 2))

    def dg(s):
        return g(s + 1) - g(s)             # = theta - 2^(-s-3), increasing in s

    for s in range(2, 34):
        lt(dg(s), Fr(0), "g strictly decreasing up to s = 34")
    for s in range(34, 200):
        lt(Fr(0), dg(s), "g strictly increasing from s = 34")
    # dg(s) = theta - 2^(-s-3) is increasing in s, so these signs persist for ALL 2 <= s (convexity): s = 34 is the
    # global minimiser over every integer scale 2 <= s <= H.
    best_s = 34
    eq(min(range(2, 200), key=g), 34, "argmin of g over 2..199")
    gup = g(best_s)
    print("  input: lower density delta = %s of nonconstant words of length H = 2^31 (and, by monotonicity, all s >= H)" % dec(delta))
    print("  Phase 38 gap: 13e-12;  delta/H = %s" % decc(fdiv(delta, H), 15))
    print("  case gaps:  l > 1/8: >= 1/8 | arcs off the seam: >= 1/2 | 2<=s<=H: g(34) = %s | s > H: >= delta = %s" %
          (decf(gup, 15), dec(delta)))
    gap_cases = [Fr(1, 8), Fr(1, 2), delta, gup]
    eq(min(gap_cases), gup, "the scale-34 gap is the minimum over all four cases")
    lt(Fr(4562, 10 ** 13), gup, "multi-scale gap exceeds 4.562e-10")
    lt(gup, Fr(4563, 10 ** 13), "multi-scale gap is below 4.563e-10")
    ratio = fdiv(gup, old)
    lt(Fr(35), ratio, "improvement factor over 13e-12 exceeds 35")
    print("  multi-scale upper bound: D+ <= 1 - %s (rounded down) at s = %d (arc half-width 2^-%d)" % (decf(gup, 15), best_s, best_s))
    print("  improvement factor over the stated 13e-12 >= %s" % decf(ratio, 2))
    # sharpness: periodic digit word 0^L 1^L with L = floor((H-1)/delta), valid for 2 <= s <= L+1
    L = ((H - 1) * delta.denominator) // delta.numerator
    h = H - 1
    le(delta, fdiv(min(L, h), L), "adversary has nonconstant-window density >= delta at H")
    for Hp in (H, 2 * H, 10 * H):
        le(delta, fdiv(min(L, Hp - 1), L), "adversary respects the input at every H' >= H")

    def excess(s):
        kap = max(Fr(0), 1 - fdiv(s - 1, L))   # constant s-windows of 0^L 1^L, exact; capped below at 0
        return kap - Fr(2, 2 ** s)             # arc [-2^-s, 2^-s) of length 2^(1-s)

    gadv = min(Fr(1) - excess(s) for s in range(2, 120))
    gadv_s = min(range(2, 120), key=lambda s: 1 - excess(s))
    print("  adversary (periodic point 0^L1^L, L = %d): D+ >= 1 - %s at s = %d" % (L, decc(gadv, 15), gadv_s))
    le(gup, gadv, "upper-bound gap <= adversary gap")
    lt(fdiv(gadv - gup, gup), Fr(1, 10), "bounds agree within 10 percent")
    print("  proof-class optimum lies in [%s, %s]; relative width <= %s" % (decf(gup, 15), decc(gadv, 15), decc(fdiv(gadv - gup, gup), 4)))
    # (A-m2) transition-floor handoff: delta_2 >= t0 gives delta_s >= max(t0, (s-1) theta) for 2 <= s <= H
    t0 = Fr(1, 10 ** 9)
    vals = [max(t0, (s - 1) * theta) + Fr(1, 2 ** (s + 2)) for s in range(2, 200)]
    vmin = min(vals)
    lt(t0, vmin, "every eligible scale exceeds t0")
    le(vmin, t0 + Fr(1, 2 ** 70), "the minimum over eligible scales exceeds t0 by less than 2^-70")
    lt(gup, vmin, "the transition-floor handoff improves the gap")
    print("  handoff: a certified delta_2 >= t0 = 1e-9 gives gap >= min_s (max(t0,(s-1)theta)+2^-(s+2)) > t0 (excess over t0 < 2^-70)")


# ---------------------------------------------------------------------------
# 7. Conditional busy-period tail
# ---------------------------------------------------------------------------
def busy_tail():
    section("7. Conditional busy-period tail from the variance observable")
    p_star = Fr(367879, 10 ** 6)
    le(p_star, exp_minus_one_lower(), "p_* = 0.367879 <= 1/e")
    phi = exp_minus_one_upper()
    V = Fr(21, 10)
    # Var(Y) = 1 + 3p - p^2 for iid Poisson(1), p = e^-1; the polynomial is increasing for p < 3/2, so use p_hi >= 1/e
    var_hi = 1 + 3 * phi - phi * phi
    lt(var_hi, V, "A-M2: Var(Y) = 1 + 3p - p^2 < 2.1 at p = 1/e (outward bound)")
    print("  inputs (reference law, NOT proven for E*(2)): P(A=0) >= %s, Var(sum_{i<=m} Y_i) <= %s m  (Var(Y) < %s)" %
          (dec(p_star, 6), dec(V, 2), decc(var_hi, 6)))
    print("  Y = A - 1 - 1[A=0]; busy window of W cuts implies sum_{i<W} Y_i + A_W + X >= 2 (E4); E[A_W + X] <= 2 since kappa <= 1")
    print("  W        best GRID bound (rounded up) on P(c_j,...,c_{j+W-1} all >= 1): Markov on A_W+X plus Cantelli, 0 < G < (W-1)p_*+2")
    for W in (10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
        best = Fr(1)
        for G in sorted(set([2 ** i for i in range(2, 40)] + [W // 4, W // 3, W // 2])):
            a = (W - 1) * p_star + 2 - G
            if G <= 0 or a <= 0:
                continue
            var = (W - 1) * V
            cand = fdiv(2, G) + fdiv(var, var + a * a)
            if cand < best:
                best = cand
        print("  %7d  %s" % (W, decc(best, 6)))


def main():
    ast_audit()
    lp_selftest()
    lemmas()
    carry_seam_checks()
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
