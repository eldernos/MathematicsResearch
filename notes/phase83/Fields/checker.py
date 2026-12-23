"""Phase 83, Package A (fields with a specified normality law):
exact checker for notes/phase83/Fields/README.md.

Standard library only.  Every quantity that bears on a pass/fail decision is an
integer or a fractions.Fraction.  No float is created: a self-check parses this
file and fails if it contains an assert statement, a float literal, a call to
float() or an import of a floating-point or random module.  Every check is an
explicit call to check(), so `python3 -O` performs the same checks.  There are
no inputs other than this file.

The statements tested are finite.  No probability is estimated, and no finite
computation here establishes the transcendence, the algebraic independence or
the normality of any real number.  The symbol L below is a formal
indeterminate standing for ln 2 inside the ground field F; it is never given a
numerical value.

Sections
  A  Self-check of the source (no assert, no float, no random)
  B  Prefix-path witnesses: breadth-first labels, the explicit d+1 witness
     labels at the least admissible depth, columns e_j and 0, root column all
     ones, full difference rank; controls: repeated path, W_0 adjoined (rank
     d+1), the exhaustive pair (no spare column, rank 1), complements are not
     path sets
  C  Rational left inverse: basis of differences, nonsingular row minor,
     B0 U = I, U B0 (v_i - v_0) = v_i - v_0 for every column, integer scaling
     of the affine coordinates, fixtures of ranks 0..3
  D  Rational functions and restriction to A: formal constancy versus
     constancy on A; removable pole; identically vanishing denominator;
     the exhaustive pair, x1 + x2 (constant L) versus x1 x2 and x1 - x2
  E  Return lattices: Lambda = {h : sum h_j x_j constant on A}, a saturated
     integer basis (gcd of maximal minors 1) and the returned constants;
     K_0 fixtures (returned constants rational) and K_1 fixtures (returned
     constants in F, e.g. L and L^2)
  F  Denominator clearing for relations with 1; the simple-normality control
     (a rational number simply normal in base 10 is not normal)
  G  Covering counts: the block law at small widths, labels below 3N inside
     [0, wbar_r), at most 2^wbar distinct truncated union sums and
     (2H+1)^wbar pattern sums, tail <= (9/8) a_(3N), products; contrast: the
     unpartitioned achievement set has 2^n distinct sums on n slots
  H  Covering exponents at scale: the (S) envelope for C = {0}, w_r <= 1 + r/12,
     the exact integer inequality d w_r q e + p e' <= p 3^r (3^e >= 2H+1,
     3^e' >= H, exponent p/q = 1/1000) at r in {24, 40, 80, 200, 400};
     control w_r = 3^r; interval-trace countercheck
  I  Lipschitz bound off the poles: exact difference identity and the
     explicit constant (L_P M_Q + M_P L_Q)/rho^2 on a rational grid
Finite computations certify only their finite statements.
"""

import ast
import sys
from fractions import Fraction as Fr
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path

CHECKS = 0
FAILS = 0
LINES = []


def out(s):
    LINES.append(s)
    sys.stdout.write(s + "\n")


def check(cond, label):
    global CHECKS, FAILS
    CHECKS += 1
    if cond:
        out("  ok   " + label)
    else:
        FAILS += 1
        out("  FAIL " + label)


# ---------------------------------------------------------------- linear algebra
def rank(rows):
    m = [[Fr(x) for x in r] for r in rows]
    if not m:
        return 0
    ncol = len(m[0])
    rk = 0
    for c in range(ncol):
        piv = None
        for i in range(rk, len(m)):
            if m[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        for i in range(len(m)):
            if i != rk and m[i][c] != 0:
                f = m[i][c] / m[rk][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[rk])]
        rk += 1
    return rk


def det(mat):
    m = [[Fr(x) for x in r] for r in mat]
    n = len(m)
    d = Fr(1)
    for c in range(n):
        piv = None
        for i in range(c, n):
            if m[i][c] != 0:
                piv = i
                break
        if piv is None:
            return Fr(0)
        if piv != c:
            m[c], m[piv] = m[piv], m[c]
            d = -d
        d *= m[c][c]
        for i in range(c + 1, n):
            f = m[i][c] / m[c][c]
            m[i] = [a - f * b for a, b in zip(m[i], m[c])]
    return d


def inverse(mat):
    n = len(mat)
    m = [[Fr(x) for x in r] + [Fr(1 if i == j else 0) for j in range(n)] for i, r in enumerate(mat)]
    for c in range(n):
        piv = next(i for i in range(c, n) if m[i][c] != 0)
        m[c], m[piv] = m[piv], m[c]
        p = m[c][c]
        m[c] = [a / p for a in m[c]]
        for i in range(n):
            if i != c and m[i][c] != 0:
                f = m[i][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[c])]
    return [r[n:] for r in m]


def matvec(M, v):
    return [sum((Fr(a) * Fr(b) for a, b in zip(row, v)), Fr(0)) for row in M]


def kernel(rows, m):
    """Rational basis of {h in Q^m : rows . h = 0} via reduced row echelon form."""
    M = [[Fr(x) for x in r] for r in rows]
    pivots = []
    rk = 0
    for c in range(m):
        piv = None
        for i in range(rk, len(M)):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        p = M[rk][c]
        M[rk] = [a / p for a in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        pivots.append(c)
        rk += 1
    free = [c for c in range(m) if c not in pivots]
    basis = []
    for f in free:
        h = [Fr(0)] * m
        h[f] = Fr(1)
        for i, pc in enumerate(pivots):
            h[pc] = -M[i][f]
        basis.append(h)
    return basis


def primitive(h):
    den = 1
    for x in h:
        den = lcm(den, x.denominator)
    v = [int(x * den) for x in h]
    g = 0
    for x in v:
        g = gcd(g, abs(x))
    v = [x // g for x in v]
    for x in v:
        if x != 0:
            if x < 0:
                v = [-y for y in v]
            break
    return v


def gcd_maximal_minors(B):
    s = len(B)
    if s == 0:
        return 1
    m = len(B[0])
    g = 0
    for cols in combinations(range(m), s):
        g = gcd(g, abs(int(det([[B[i][c] for c in cols] for i in range(s)]))))
    return g


# ---------------------------------------------------------------- polynomials
# A polynomial is a dict {exponent tuple: Fraction}; all share one variable count.
def pclean(p):
    return {e: c for e, c in p.items() if c != 0}


def padd(p, q):
    r = dict(p)
    for e, c in q.items():
        r[e] = r.get(e, Fr(0)) + c
    return pclean(r)


def pscale(p, a):
    return pclean({e: c * Fr(a) for e, c in p.items()})


def psub(p, q):
    return padd(p, pscale(q, -1))


def pmul(p, q):
    r = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            r[e] = r.get(e, Fr(0)) + c1 * c2
    return pclean(r)


def pconst(c, nv):
    return pclean({tuple([0] * nv): Fr(c)})


def pvar(i, nv):
    return {tuple(1 if j == i else 0 for j in range(nv)): Fr(1)}


def ppow(p, k, nv):
    r = pconst(1, nv)
    for _ in range(k):
        r = pmul(r, p)
    return r


def pderiv(p, i):
    r = {}
    for e, c in p.items():
        if e[i] > 0:
            e2 = list(e)
            e2[i] -= 1
            r[tuple(e2)] = r.get(tuple(e2), Fr(0)) + c * e[i]
    return pclean(r)


def pcompose(p, subs, nv_out):
    """Substitute variable j of p by the polynomial subs[j] (in nv_out variables)."""
    r = {}
    for e, c in p.items():
        term = pconst(c, nv_out)
        for j, k in enumerate(e):
            if k:
                term = pmul(term, ppow(subs[j], k, nv_out))
        r = padd(r, term)
    return r


def peval(p, pt):
    s = Fr(0)
    for e, c in p.items():
        t = c
        for x, k in zip(pt, e):
            t *= Fr(x) ** k
        s += t
    return s


def depends_on(p, idx):
    return any(any(e[i] > 0 for i in idx) for e in p)


def rational_constant(P, Q, idx):
    """P/Q (Q nonzero) is constant in the variables idx iff P dQ - Q dP = 0 for each."""
    return all(not psub(pmul(P, pderiv(Q, i)), pmul(Q, pderiv(P, i))) for i in idx)


# ---------------------------------------------------------------- the series
def a(m):
    return Fr(2, m * 3 ** m)


# ================================================================ A. self-check
out("Phase 83 A (Fields) exact checker")
out("")
out("A. Self-check of the source")
src = Path(__file__).read_text(encoding="utf-8")
tree = ast.parse(src)
has_assert = any(isinstance(n, ast.Assert) for n in ast.walk(tree))
has_float = any(isinstance(n, ast.Constant) and isinstance(n.value, float) for n in ast.walk(tree))
has_float_call = any(isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
                     for n in ast.walk(tree))
bad_imports = set()
for n in ast.walk(tree):
    if isinstance(n, ast.Import):
        bad_imports |= {x.name for x in n.names if x.name in ("random", "cmath", "decimal", "statistics")}
    if isinstance(n, ast.ImportFrom) and n.module in ("random", "cmath", "decimal", "statistics"):
        bad_imports.add(n.module)
math_names = set()
for n in ast.walk(tree):
    if isinstance(n, ast.ImportFrom) and n.module == "math":
        math_names |= {x.name for x in n.names}
check(not has_assert, "A.1 no assert statement (checks survive python -O)")
check(not has_float and not has_float_call, "A.2 no float literal and no float() call")
check(not bad_imports and math_names <= {"gcd", "lcm"}, "A.3 no random/cmath/decimal import; only integer math.gcd, math.lcm")
check("\r" not in src, "A.4 source has LF line endings only")

# ================================================================ B. path witnesses
out("")
out("B. Prefix-path witnesses (Independence 6.2 convention: the empty prefix is included)")
DEPTH = 12


def label_of(s):
    return (1 << len(s)) - 1 + (int(s, 2) if s else 0)


strings = [""] + ["".join(t) for L in range(1, DEPTH + 1) for t in product("01", repeat=L)]
check(sorted(label_of(s) for s in strings) == list(range(len(strings))),
      "B.1 breadth-first labels are a bijection onto 0..%d" % (len(strings) - 1))


def column(sigma, fam):
    return [1 if p.startswith(sigma) else 0 for p in fam]


def witness(fam):
    d = len(fam)
    for n in range(DEPTH + 1):
        prefs = [p[:n] for p in fam]
        if len(set(prefs)) == d and (1 << n) > d:
            spare = next("".join(t) for t in product("01", repeat=n) if "".join(t) not in prefs)
            return n, prefs, spare
    return None


FAMILIES = [
    ["000000000000"],
    ["000000000000", "000000000001"],
    ["010101010101", "010101010100", "110000000000"],
    ["111111111111", "111111111110", "111111111101", "111111111011"],
    ["001011010110", "001011010111", "101100101101", "011010011001", "000000000000"],
    ["100000000000", "010000000000", "001000000000", "000100000000", "000010000000", "000001000000"],
]
okB = True
for fam in FAMILIES:
    d = len(fam)
    w = witness(fam)
    n, prefs, spare = w
    wl = [label_of(s) for s in prefs] + [label_of(spare)]
    cols = [column(s, fam) for s in prefs] + [column(spare, fam)]
    unit = all(cols[j] == [1 if jj == j else 0 for jj in range(d)] for j in range(d))
    zero = cols[d] == [0] * d
    root = column("", fam) == [1] * d
    diffs = [[x - y for x, y in zip(cols[j], cols[d])] for j in range(d)]
    full_wit = rank(diffs) == d
    allcols = [column(s, fam) for s in strings]
    v0 = allcols[0]
    full_all = rank([[x - y for x, y in zip(c, v0)] for c in allcols]) == d
    okB = okB and unit and zero and root and full_wit and full_all
    out("    d = %d: depth n = %d, witness labels %s (last = spare), witness rank %d, root column all ones: %s"
        % (d, n, wl, rank(diffs), root))
check(okB, "B.2 every family: columns e_1..e_d and 0 at d+1 explicit labels, difference rank d, root column 1")
fam = ["000000000000", "000000000000", "101010101010"]
allcols = [column(s, fam) for s in strings]
rk_rep = rank([[x - y for x, y in zip(c, allcols[0])] for c in allcols])
check(rk_rep == 2, "B.3 control: a repeated path gives difference rank 2 < 3 (x1 - x2 vanishes)")
fam = FAMILIES[3]
allcols = [[1 if s == "" else 0] + column(s, fam) for s in strings]
rk_w0 = rank([[x - y for x, y in zip(c, allcols[0])] for c in allcols])
check(rk_w0 == len(fam) + 1, "B.4 W_0 adjoined to 4 paths: difference rank 5, so W_0 is independent of the paths")
labs = list(range(16))
S = {0, 2, 5, 7, 11}
excols = [[1 if i in S else 0, 0 if i in S else 1] for i in labs]
check(rank([[x - y for x, y in zip(c, excols[0])] for c in excols]) == 1 and [0, 0] not in excols,
      "B.5 control: the exhaustive pair (W_S, W_S^c) has no zero column and difference rank 1")
pathsets = [frozenset(label_of(p[:L]) for L in range(DEPTH + 1)) for p in FAMILIES[5]]
allp = frozenset(range(len(strings)))
check(all(0 in ps and 0 not in (allp - ps) for ps in pathsets),
      "B.6 every path set contains the root label 0, its complement never does: no complement is a path set")
lvl = [sum(1 for s in strings if len(s) == L and label_of(s) in pathsets[0]) for L in range(DEPTH + 1)]
check(lvl == [1] * (DEPTH + 1), "B.7 a path set has exactly one label at each level (complements have 2^n - 1)")

# ================================================================ C. left inverse
out("")
out("C. Rational left inverse for affine coordinates X = l v_0 + U t")


def left_inverse(cols):
    d = len(cols[0])
    v0 = cols[0]
    diffs = [[x - y for x, y in zip(c, v0)] for c in cols]
    basis = []
    for i, df in enumerate(diffs):
        if rank([diffs[j] for j in basis] + [df]) > len(basis):
            basis.append(i)
    k = len(basis)
    U = [[diffs[j][r] for j in basis] for r in range(d)]
    if k == 0:
        return basis, U, [], [], 1
    rows = []
    for r in range(d):
        if rank([U[x] for x in rows] + [U[r]]) > len(rows):
            rows.append(r)
    minor = [U[r] for r in rows]
    inv = inverse(minor)
    B0 = [[Fr(0)] * d for _ in range(k)]
    for i in range(k):
        for jj, r in enumerate(rows):
            B0[i][r] = inv[i][jj]
    u = [matvec(B0, df) for df in diffs]
    s = 1
    for ui in u:
        for x in ui:
            s = lcm(s, x.denominator)
    return basis, U, B0, u, s


FIX = {
    "rank 0 (constant patterns)": [[2, -1]] * 5,
    "exhaustive pair": [[1 if i in S else 0, 0 if i in S else 1] for i in labs],
    "x and 2x": [[c, 2 * c] for c in [1, 0, 1, 1, 0, 0, 1, 0]],
    "W_0, W_1, W_0 + W_1": [[1, 0, 1], [0, 1, 1]] + [[0, 0, 0]] * 4,
    "rank 3 mixed": [[1, 0, 2], [0, 1, -1], [3, 3, 0], [-2, 1, 1], [0, 0, 0], [1, 1, 1]],
    "rank 2 in Z^3 with v_0 outside V": [[1, 1, 1], [2, 1, 3], [1, 2, 0], [3, 2, 4]],
}
okC = True
for name, cols in FIX.items():
    basis, U, B0, u, s = left_inverse(cols)
    k = len(basis)
    d = len(cols[0])
    v0 = cols[0]
    dV = rank([[x - y for x, y in zip(c, v0)] for c in cols])
    good = (k == dV)
    if k:
        BU = [[sum((B0[i][r] * U[r][j] for r in range(d)), Fr(0)) for j in range(k)] for i in range(k)]
        good = good and BU == [[Fr(1 if i == j else 0) for j in range(k)] for i in range(k)]
        for c, ui in zip(cols, u):
            good = good and matvec(U, ui) == [Fr(x - y) for x, y in zip(c, v0)]
            good = good and all((s * x).denominator == 1 for x in ui)
        good = good and rank(u) == k and u[0] == [Fr(0)] * k
    okC = okC and good
    out("    %-34s d = %d, dim V = %d, basis labels %s, scale s = %d" % (name, d, dV, basis, s))
check(okC, "C.1 B0 U = I, U u_i = v_i - v_0 for every column, s u_i integral, u_0 = 0, span u_i = Q^k")

# ================================================================ D. rational functions on A
out("")
out("D. Rational functions: formal constancy versus constancy on A (variable 0 = L = ln 2 in F)")


def restrict(P, cols):
    """Compose P(x_1..x_d) with x = L v_0 + U T' ; result in variables (L, T'_1..T'_k)."""
    basis, U, B0, u, s = left_inverse(cols)
    k = len(basis)
    d = len(cols[0])
    nv = 1 + k
    subs = []
    for j in range(d):
        q = pscale(pvar(0, nv), cols[0][j])
        for t in range(k):
            q = padd(q, pscale(pvar(1 + t, nv), U[j][t]))
        subs.append(q)
    return pcompose(P, subs, nv), nv, k


def X(j, d):
    return pvar(j, d)


ex = FIX["exhaustive pair"]
d2 = 2
one2 = pconst(1, d2)
sumP = padd(X(0, d2), X(1, d2))
prodP = pmul(X(0, d2), X(1, d2))
diffP = psub(X(0, d2), X(1, d2))
rs, nv, k = restrict(sumP, ex)
rp, _, _ = restrict(prodP, ex)
rd, _, _ = restrict(diffP, ex)
check(k == 1 and rs == pvar(0, nv), "D.1 exhaustive pair: x1 + x2 restricts to the constant L = ln 2 (lies in F)")
check(depends_on(rp, [1]) and depends_on(rd, [1]), "D.2 exhaustive pair: x1 x2 and x1 - x2 restrict nonconstantly")
num = psub(pmul(X(0, d2), X(0, d2)), pmul(X(1, d2), X(1, d2)))
den = diffP
rn, _, _ = restrict(num, ex)
rdn, _, _ = restrict(den, ex)
formal_nc = not rational_constant(num, den, [0, 1])
check(formal_nc and rdn != {} and rational_constant(rn, rdn, [1]),
      "D.3 (x1^2 - x2^2)/(x1 - x2) on the exhaustive pair: formally nonconstant, denominator nonzero on A, constant on A")
# the denominator x1 + x2 - L needs L: variables (x1, x2, L); on A substitute
# x = L v_0 + U T' with v_0 = (1, 0), U = (-1, 1)^T, in the variables (L, T')
d3 = 3
den3 = psub(padd(pvar(0, d3), pvar(1, d3)), pvar(2, d3))
subsA = [padd(pvar(0, 2), pscale(pvar(1, 2), -1)), pvar(1, 2), pvar(0, 2)]
check(pcompose(den3, subsA, 2) == {}, "D.4 control: denominator x1 + x2 - L vanishes identically on A (not an element)")
y1, y2 = X(0, d2), X(1, d2)
remov_num = psub(pmul(y1, y1), pmul(y1, y2))
check(remov_num == pmul(y1, diffP), "D.5 removable pole: (y1^2 - y1 y2) = y1 (y1 - y2) exactly, so the quotient is y1")
check(rational_constant(pmul(y1, y2), pmul(y2, y1), [0, 1]) and not rational_constant(y1, padd(one2, y2), [0, 1]),
      "D.6 y1 y2 / (y2 y1) is the constant 1; y1/(1 + y2) is nonconstant")
pathcols = [column(s, FAMILIES[1]) for s in strings]
rq, nvq, kq = restrict(pmul(y1, y2), pathcols)
check(kq == 2 and depends_on(rq, [1, 2]), "D.7 two paths: A = R^2 and y1 y2 restricts nonconstantly")

# ================================================================ E. return lattices
out("")
out("E. Return lattices Lambda = {h in Z^m : sum h_j x_j is constant on A}")


def return_lattice(elems, cols):
    """elems: list of polynomials in the pattern coordinates (variable count d) with
    coefficients possibly involving L, written as polynomials in (x_1..x_d, L)."""
    d = len(cols[0])
    basis, U, B0, u, s = left_inverse(cols)
    k = len(basis)
    nv = 1 + k
    subs = []
    for j in range(d):
        q = pscale(pvar(0, nv), cols[0][j])
        for t in range(k):
            q = padd(q, pscale(pvar(1 + t, nv), U[j][t]))
        subs.append(q)
    subs.append(pvar(0, nv))  # L itself
    g = [pcompose(e, subs, nv) for e in elems]
    monos = sorted({e for gi in g for e in gi if any(e[1:])})
    rows = [[gi.get(mo, Fr(0)) for gi in g] for mo in monos]
    kb = kernel(rows, len(elems)) if monos else [[Fr(1 if i == j else 0) for j in range(len(elems))]
                                                 for i in range(len(elems))]
    B = [primitive(h) for h in kb]
    gam = []
    for h in B:
        c = {}
        for hj, gi in zip(h, g):
            c = padd(c, pscale(gi, hj))
        gam.append(c)
    return B, gam, g, nv


def show_poly_L(p, nv):
    if not p:
        return "0"
    parts = []
    for e in sorted(p):
        c = p[e]
        mon = "" if e[0] == 0 else ("L" if e[0] == 1 else "L^%d" % e[0])
        parts.append(("%s" % c) + ("*" + mon if mon else ""))
    return " + ".join(parts)


def with_L(p_d, d):
    """lift a polynomial in d variables to d + 1 variables (last = L)."""
    return {e + (0,): c for e, c in p_d.items()}


def Lpoly(d, k=1):
    return {tuple([0] * d) + (k,): Fr(1)}


two = FAMILIES[1]
pc = [column(s, two) for s in strings]
d = 2
Y1 = with_L(X(0, d), d)
Y2 = with_L(X(1, d), d)
C1 = {tuple([0] * (d + 1)): Fr(1)}
K0_CASES = [
    ("(y1, y1^2)", [Y1, pmul(Y1, Y1)], 0, None),
    ("(y1, y2, y1 y2)", [Y1, Y2, pmul(Y1, Y2)], 0, None),
    ("(y1, 2 y1)  [proportional]", [Y1, pscale(Y1, 2)], 1, [Fr(0)]),
    ("(y1, y1 + 1/2)  [rational translate]", [Y1, padd(Y1, pscale(C1, Fr(1, 2)))], 1, [Fr(-1, 2)]),
    ("(y1, y2, y1 + y2 + 3)", [Y1, Y2, padd(padd(Y1, Y2), pscale(C1, 3))], 1, [Fr(-3)]),
    ("(y1, y1)  [repeated coordinate]", [Y1, Y1], 1, [Fr(0)]),
]
okE = True
for name, elems, rk_exp, consts in K0_CASES:
    B, gam, g, nv = return_lattice(elems, pc)
    sat = gcd_maximal_minors(B) == 1
    noL = all(not depends_on(c, [0]) and not depends_on(c, list(range(1, nv))) for c in gam)
    vals = [c.get(tuple([0] * nv), Fr(0)) for c in gam]
    good = len(B) == rk_exp and sat and noL and (consts is None or sorted(vals) == sorted(consts))
    okE = okE and good
    out("    K_0 %-38s rank Lambda = %d, basis %s, returned %s" % (name, len(B), B, [str(v) for v in vals]))
check(okE, "E.1 K_0 fixtures: Lambda saturated, returned constants rational (so Lambda != 0 kills joint normality)")
d = 2
pc01 = [[1, 0], [0, 1]] + [[0, 0]] * 6  # W_0, W_1 as a 2-tuple of distinct class sums, spare label 2
Z1 = with_L(X(0, d), d)
Z2 = with_L(X(1, d), d)
K1_CASES = [
    ("(z, L - z)", pc01, [Z1, psub(Lpoly(d), Z1)], [[1, 1, ]], ["1*L"]),
    ("(z1, L - z1, z2, L^2 - z2)", pc01, [Z1, psub(Lpoly(d), Z1), Z2, psub(Lpoly(d, 2), Z2)],
     None, ["1*L", "1*L^2"]),
    ("(z1, z2, z1 z2 + L z1)", pc01, [Z1, Z2, padd(pmul(Z1, Z2), pmul(Lpoly(d), Z1))], [], []),
    ("exhaustive pair (x1, x2)", ex, [with_L(X(0, 2), 2), with_L(X(1, 2), 2)], [[1, 1]], ["1*L"]),
    ("exhaustive pair (x1, x1 x2)", ex, [with_L(X(0, 2), 2), with_L(pmul(X(0, 2), X(1, 2)), 2)], [], []),
]
okE2 = True
for name, cols, elems, Bexp, gexp in K1_CASES:
    B, gam, g, nv = return_lattice(elems, cols)
    sat = gcd_maximal_minors(B) == 1
    const_ok = all(not depends_on(c, list(range(1, nv))) for c in gam)
    shown = sorted(show_poly_L(c, nv) for c in gam)
    good = sat and const_ok and shown == sorted(gexp) and (Bexp is None or B == Bexp)
    okE2 = okE2 and good
    out("    K_1 %-38s rank Lambda = %d, basis %s, returned %s" % (name, len(B), B, shown))
check(okE2, "E.2 K_1 fixtures: Lambda saturated; returned constants in F = Q(L) (L, L^2), not rational")

# ================================================================ F. clearing denominators
out("")
out("F. Denominator clearing and the simple-normality control")
RELS = [
    (Fr(1, 2), [Fr(-1), Fr(1)]),
    (Fr(-3, 4), [Fr(2, 3), Fr(-5, 6), Fr(0)]),
    (Fr(7), [Fr(1, 9), Fr(0), Fr(1, 6)]),
]
okF = True
for q0, q in RELS:
    s = 1
    for x in [q0] + q:
        s = lcm(s, x.denominator)
    h = [int(x * s) for x in q]
    p = -int(q0 * s)
    good = all((x * s).denominator == 1 for x in [q0] + q) and any(h) and all(
        (Fr(b) ** n * p).denominator == 1 for b in (2, 3, 10) for n in range(6))
    okF = okF and good
    out("    relation q0 + q.x = 0 with q0 = %s, q = %s -> integer row h = %s, sum h_j x_j = %d" %
        (q0, [str(x) for x in q], h, p))
check(okF, "F.1 every relation with 1 gives a nonzero integer row h with sum h_j x_j in Z; e(b^n p) = 1 for all n")
r = Fr(1234567890, 9999999999)
digs = []
x = r
for _ in range(40):
    x *= 10
    dg = x.numerator // x.denominator
    digs.append(dg)
    x -= dg
check(digs[:10] == [1, 2, 3, 4, 5, 6, 7, 8, 9, 0] and digs[10:20] == digs[:10] and digs[20:] == digs[:20],
      "F.2 1234567890/9999999999 = 0.(1234567890): purely periodic of period 10")
check(all(digs[:10].count(dd) == 1 for dd in range(10)), "F.3 control: it is simply normal in base 10 (each digit once per period)")
pairs = {(digs[i], digs[i + 1]) for i in range(30)}
check((1, 1) not in pairs and len(pairs) == 10, "F.4 but the word 11 never occurs (10 of 100 pairs): rational, not normal")

# ================================================================ G. covering counts
out("")
out("G. Covering counts for union and pattern sums (deterministic in the outcome)")
WID = [1, 2, 2, 3, 3]  # w_1..w_5 (nondecreasing); artificial small widths


def build_labels(R, wid):
    lam = {1: 0}
    for r in range(1, R + 1):
        N = 3 ** r
        w = wid[r - 1]
        q = N // w
        for j in range(q):
            # a fixed bijection of block j: rotation by (j*r) mod w, then reversal on odd j
            perm = [(i + j * r) % w for i in range(w)]
            if j % 2:
                perm = perm[::-1]
            for i in range(w):
                lam[N + 2 * (j * w + i)] = perm[i]
        for kk in range(N - q * w):
            lam[N + 2 * (q * w + kk)] = kk
    return lam


R = 5
lam = build_labels(R, WID)
okG1 = True
for r in range(1, R):
    N = 3 ** r
    wbar = max(min(WID[t - 1], 3 ** t) for t in range(1, r + 1))
    below = {lam[m] for m in range(1, 3 * N, 2)}
    okG1 = okG1 and below == set(range(wbar))
check(okG1 and sorted(lam) == list(range(1, 3 ** (R + 1), 2)),
      "G.1 the law labels every odd m < 3^(R+1); labels below 3N are exactly 0..wbar_r - 1")
r = 3
N = 3 ** r
wbar = 2
Mbig = 3 ** (R + 1)
tau = Fr(9, 8) * a(3 * N)
tr = {}
full = {}
for Sset in range(1 << wbar):
    tr[Sset] = sum((a(m) for m in range(1, 3 * N, 2) if (Sset >> lam[m]) & 1), Fr(0))
    full[Sset] = sum((a(m) for m in range(1, Mbig, 2) if lam[m] < wbar and (Sset >> lam[m]) & 1), Fr(0))
check(len(set(tr.values())) <= 2 ** wbar, "G.2 r = 3: at most 2^wbar = %d distinct truncated union sums of labels < wbar" % (2 ** wbar))
# general unions S of all labels: the tail beyond 3N is a subsum of a_m (m >= 3N)
tailmax = sum((a(m) for m in range(3 * N, Mbig, 2)), Fr(0))
check(tailmax <= tau and all(Fr(0) <= full[s] - tr[s] <= tau for s in tr),
      "G.3 every union sum lies in [T_S, T_S + tau_r], tau_r = (9/8) a_(3N) (partial tail to 3^6 checked)")
H = 2
pat_tr = set()
for c in product(range(-H, H + 1), repeat=wbar):
    pat_tr.add(sum((c[lam[m]] * a(m) for m in range(1, 3 * N, 2)), Fr(0)))
check(len(pat_tr) <= (2 * H + 1) ** wbar, "G.4 patterns |c| <= %d: at most (2H+1)^wbar = %d truncations; tail <= H tau_r" % (H, (2 * H + 1) ** wbar))
prod_count = len({(tr[s1], tr[s2], tr[s3]) for s1 in tr for s2 in tr for s3 in tr})
check(prod_count <= 2 ** (3 * wbar), "G.5 products: the cube P^3 needs at most 2^(3 wbar) = %d cubes of side tau_r" % (2 ** (3 * wbar)))
nslots = 10
sums = set()
for Ebits in range(1 << nslots):
    sums.add(sum((a(2 * i + 1) for i in range(nslots) if (Ebits >> i) & 1), Fr(0)))
check(len(sums) == 1 << nslots, "G.6 contrast: unpartitioned subsums of the first 10 odd terms take all 1024 values")
okG7 = all(a(m + 2) * 9 < a(m) for m in range(1, 4001, 2))
check(okG7, "G.7 a_(m+2) < a_m / 9 for odd m < 4001 (so the tail after a_M is < a_M / 8)")

# ================================================================ H. exponents at scale
out("")
out("H. Covering exponents at scale under (S)")


def K_env(r):
    # Phase 80 envelope for C = {0}: max(3, floor(inf_{s >= r} min(s/4, sqrt(3^s/(s+1)))))
    return max(3, r // 4)


okH1 = all(r * r * (r + 1) <= 16 * 3 ** r for r in range(1, 401)) and all(
    3 * (s + 1) >= s + 2 for s in range(1, 401))
check(okH1, "H.1 for C = {0}: (r/4)^2 <= 3^r/(r+1) and both terms increase, so K_r = max(3, floor(r/4))")
okH2 = all(max(1, K_env(r) // 3) <= 1 + r // 12 for r in range(1, 401))
check(okH2, "H.2 w_r = max(1, floor(K_r/3)) <= 1 + floor(r/12): only O(r) labels below 3^(r+1)")


def ceil_log3(x):
    e = 0
    while 3 ** e < x:
        e += 1
    return e


# delta_{r-1} = 2 H tau_{r-1} = 2H (9/8) a(3^r) = 9H / (2 * 3^r * 3^(3^r)) >= ... so 1/delta_{r-1} >= 3^(3^r) / H.
# Exponent bound log N(delta) / log(1/delta) <= p/q follows from (2H+1)^(d w_r q) <= (3^(3^r)/H)^p,
# implied by  d w_r q e + p e' <= p 3^r  with 3^e >= 2H+1, 3^e' >= H.
p_eps, q_eps = 1, 1000
okH3 = True
rows = []
for r in (24, 40, 80, 200, 400):
    w = max(1, K_env(r) // 3)
    for dd in range(1, 6):
        for HH in (1, 10, 100):
            e = ceil_log3(2 * HH + 1)
            e2 = ceil_log3(HH)
            okH3 = okH3 and dd * w * q_eps * e + p_eps * e2 <= p_eps * 3 ** r
    rows.append((r, w))
check(okH3, "H.3 at r in {24,40,80,200,400}, d <= 5, H <= 100: covering exponent <= 1/1000 at every scale in [delta_r, delta_(r-1))")
out("    (r, w_r) = %s" % rows)
okH3b = True
for r in (2, 3, 4):
    for HH in (1, 7, 100):
        delta_prev = 2 * HH * Fr(9, 8) * a(3 ** r)
        okH3b = okH3b and delta_prev == Fr(9 * HH, 2 * 3 ** r * 3 ** (3 ** r)) and 1 / delta_prev >= Fr(3 ** (3 ** r), HH)
check(okH3b, "H.4 delta_(r-1) = 2H (9/8) a(3^r) = 9H/(2 3^r 3^(3^r)), so 1/delta_(r-1) >= 3^(3^r)/H (r = 2, 3, 4)")
# control: one block per shell (w_r = 3^r) gives exponent log 2 / log 3, not 0
r = 6
wbad = 3 ** r
e_bin = ceil_log3(2)
check(not (1 * wbad * 2 * e_bin <= 1 * 3 ** r),
      "H.5 control w_r = 3^r (binary, d = 1): the sufficient inequality fails already for exponent 1/2")
Mm = 10 ** 6
check((Mm + 1) ** 10 >= (2 * Mm) ** 9 and Fr(1, Mm) > Fr(1, 2 * Mm),
      "H.6 countercheck: {j/M} in [0,1] needs M+1 intervals of length 1/(2M); exponent >= 9/10 at M = 10^6")

# ================================================================ I. Lipschitz off poles
out("")
out("I. Lipschitz bound for f = P/Q on {|Q| >= rho} inside [0,1]^2")
d = 2
P = padd(padd(pmul(pmul(X(0, d), X(0, d)), X(1, d)), pscale(X(0, d), 3)), pconst(-2, d))
Q = padd(padd(pconst(1, d), pscale(pmul(X(0, d), X(1, d)), -3)), pscale(X(1, d), 1))
rho = Fr(1, 4)


def sup1(p):
    return sum((abs(c) for c in p.values()), Fr(0))


def lip1(p):
    return sum((abs(c) * sum(e) for e, c in p.items()), Fr(0))


Lip = (lip1(P) * sup1(Q) + sup1(P) * lip1(Q)) / rho ** 2
grid = [(Fr(i, 6), Fr(j, 6)) for i in range(7) for j in range(7)]
good_pts = [g for g in grid if abs(peval(Q, g)) >= rho]
okI = True
maxratio = Fr(0)
for y, yp in combinations(good_pts, 2):
    Py, Qy, Pp, Qp = peval(P, y), peval(Q, y), peval(P, yp), peval(Q, yp)
    lhs = Py / Qy - Pp / Qp
    ident = ((Py - Pp) * Qp - Pp * (Qy - Qp)) / (Qy * Qp)
    dist = max(abs(y[0] - yp[0]), abs(y[1] - yp[1]))
    okI = okI and lhs == ident and abs(lhs) <= Lip * dist
    if abs(lhs) / dist > maxratio:
        maxratio = abs(lhs) / dist
check(okI and len(good_pts) >= 20,
      "I.1 on %d grid points with |Q| >= 1/4: exact difference identity and |f(y)-f(y')| <= %s |y-y'|_inf" % (len(good_pts), Lip))
out("    largest observed ratio %s <= constant %s" % (maxratio, Lip))

out("")
out("checks: %d  failures: %d" % (CHECKS, FAILS))
if FAILS:
    out("SOME CHECKS FAILED")
    sys.exit(1)
out("ALL CHECKS PASSED")
