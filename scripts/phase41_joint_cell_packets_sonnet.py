#!/usr/bin/env python3
"""Phase 41 / Wave I / Tracks I and J (Sonnet): exact verifier for notes/phase41/w1-joint-cell-packets-sonnet.md.

Standard library only.  Exact arithmetic only (int and Fraction): no floating point, no true division,
no math/random/decimal.  Section 0 is an AST audit of this very file (float/complex literals, float(),
eval(), true division, negative constant exponents, forbidden imports, exactly one self-read open()).

Scope of the audit: it is script-local.  It does NOT cover the transitive standard-library import closure;
in particular fractions.py contains floating-point fallbacks.  Only int/Fraction operands are used, which
never reach those paths; that is an observation about this run and not part of the audit.

Every printed check is a FINITE computation for the stated sample.  Nothing here certifies a dimension, an
entropy rate or the normality of any real number: the asymptotic statements of the note are paper proofs,
external inputs or open problems and are only ILLUSTRATED here.  Cross-model review is not independent
human peer review.

Sections:  A cell engine and exact (dim_FS, Dim_FS) of the Phase 40 resets (reconciliation with GF-177/190),
B joint cell law of (T_1, T_2) on actual digits, C annihilator lattices and ranks of cyclotomic tuples,
D defect calculus (primary invariance, complexity, prime-power amplification, dirty packets),
E two-prime joint resets, F roster-wide reset scan and Bertrand barriers, G the binomial sqrt(2) packets,
H GF-232-type positive dyadic groups: conservation of odd-denominator information and footprint overflow.

Run:  python -B scripts/phase41_joint_cell_packets_sonnet.py
"""
import ast
import itertools
import sys
from fractions import Fraction

COUNT = {"exact": 0}


def ok(cond, msg):
    COUNT["exact"] += 1
    if not cond:
        print("FAIL: %s" % msg)
        sys.exit(1)


def banner(s):
    print("\n== %s ==" % s)


def info(s):
    print("   " + s)


# --------------------------------------------------------------------------------------------
# 0. AST audit
# --------------------------------------------------------------------------------------------

def audit_source():
    banner("0. AST audit")
    src = open(__file__, encoding="utf-8").read()
    tree = ast.parse(src)
    bad = []
    opens = 0
    forbidden_calls = ("float", "complex", "eval", "exec", "compile", "__import__", "input",
                       "breakpoint", "exit", "quit")
    allowed_imports = ("ast", "itertools", "sys", "fractions")
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append("float/complex literal line %d" % node.lineno)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_calls:
                bad.append("forbidden call %s line %d" % (node.func.id, node.lineno))
            if node.func.id == "open":
                opens += 1
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if node.func.attr in ("system", "popen", "run", "check_output", "Popen", "urlopen"):
                bad.append("forbidden attribute call %s line %d" % (node.func.attr, node.lineno))
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            if isinstance(node, ast.ImportFrom):
                names = [node.module or ""]
            else:
                names = [a.name for a in node.names]
            for nm in names:
                if nm.split(".")[0] not in allowed_imports:
                    bad.append("import %s line %d" % (nm, node.lineno))
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            bad.append("true division line %d" % node.lineno)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            bad.append("true division (augassign) line %d" % node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            r = node.right
            if isinstance(r, ast.UnaryOp) and isinstance(r.op, ast.USub):
                bad.append("negative exponent line %d" % node.lineno)
    if opens != 1:
        bad.append("open() used %d times (exactly one self-read allowed)" % opens)
    ok(not bad, "AST audit: %s" % bad)
    print("AST audit passed (script-local; the transitive stdlib closure, e.g. fractions.py's float fallbacks, "
          "is NOT audited): no float/complex literal, no float()/eval()/exec(), no '/', only "
          "ast/itertools/sys/fractions imports, exactly one open() (self-read)")


# --------------------------------------------------------------------------------------------
# exact utilities (no '/' anywhere)
# --------------------------------------------------------------------------------------------

def fq(x, y):
    """exact quotient of two rationals."""
    y = Fraction(y)
    return Fraction(x) * Fraction(y.denominator, y.numerator)


def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    return a // gcd(a, b) * b


def val(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def vfrac(x, p):
    return val(x.numerator, p) - val(x.denominator, p)


def primes_upto(n):
    if n < 2:
        return []
    s = [True] * (n + 1)
    s[0] = s[1] = False
    for i in range(2, n + 1):
        if s[i]:
            for j in range(i * i, n + 1, i):
                s[j] = False
    return [i for i in range(2, n + 1) if s[i]]


def order_mod(b, n):
    if n == 1:
        return 1
    ok(gcd(b, n) == 1, "order_mod needs gcd(b,n)=1")
    x, k = b % n, 1
    while x != 1:
        x = x * b % n
        k += 1
    return k


def euler_phi(n):
    r, m, q = n, n, 2
    while q * q <= m:
        if m % q == 0:
            while m % q == 0:
                m //= q
            r -= r // q
        q += 1
    if m > 1:
        r -= r // m
    return r


def bitlen(n):
    return n.bit_length()


def bfree(n, b):
    """part of the positive integer n coprime to b."""
    g = gcd(n, b)
    while g > 1:
        while n % g == 0:
            n //= g
        g = gcd(n, b)
    return n


def isqrt(n):
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


def frac_part(x):
    return x - (x.numerator // x.denominator)


def pow_inv(a, p):
    return pow(a % p, p - 2, p)


def central_binom(n):
    r = 1
    for i in range(1, n + 1):
        r = r * (n + i) // i
    return r


def s2(n):
    return bin(n).count("1")


# ---- cyclotomic polynomials over Z (coefficients low -> high) ---------------------------------

def pdiv_monic(num, den):
    num = num[:]
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(num) - len(den), -1, -1):
        c = num[i + len(den) - 1]
        q[i] = c
        if c:
            for j, y in enumerate(den):
                num[i + j] -= c * y
    ok(all(x == 0 for x in num[:len(den) - 1]), "exact polynomial division")
    return q


_CYC = {}


def cyclotomic(d):
    if d in _CYC:
        return _CYC[d]
    poly = [-1] + [0] * (d - 1) + [1]
    for e in range(1, d):
        if d % e == 0:
            poly = pdiv_monic(poly, cyclotomic(e))
    _CYC[d] = poly
    return poly


def zeta_vectors(o, maxm):
    """x^m mod Phi_o as coefficient lists of length phi(o), 0 <= m <= maxm."""
    Phi = cyclotomic(o)
    phi = len(Phi) - 1
    vecs = [[1] + [0] * (phi - 1)]
    for _ in range(maxm):
        shifted = [0] + vecs[-1][:]
        top = shifted[phi]
        shifted = shifted[:phi]
        if top:
            for i in range(phi):
                shifted[i] -= top * Phi[i]
        vecs.append(shifted)
    return vecs


def rank_Q(rows):
    rows = [[Fraction(x) for x in r] for r in rows]
    rk, ncols = 0, (len(rows[0]) if rows else 0)
    for c in range(ncols):
        piv = None
        for i in range(rk, len(rows)):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                f = fq(rows[i][c], rows[rk][c])
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def int_kernel(cols_in, r):
    """Z-basis of {lambda in Z^r : sum_j lambda_j col_j = 0}; cols_in = r integer column vectors."""
    cols = [list(c) for c in cols_in]
    nrows = len(cols[0])
    U = [[1 if i == j else 0 for i in range(r)] for j in range(r)]
    piv = 0
    for i in range(nrows):
        while True:
            nz = [j for j in range(piv, r) if cols[j][i] != 0]
            if len(nz) <= 1:
                break
            jm = min(nz, key=lambda j: abs(cols[j][i]))
            for j in nz:
                if j != jm:
                    q = cols[j][i] // cols[jm][i]
                    cols[j] = [a - q * b for a, b in zip(cols[j], cols[jm])]
                    U[j] = [a - q * b for a, b in zip(U[j], U[jm])]
        nz = [j for j in range(piv, r) if cols[j][i] != 0]
        if nz:
            j = nz[0]
            cols[piv], cols[j] = cols[j], cols[piv]
            U[piv], U[j] = U[j], U[piv]
            piv += 1
    return [U[j] for j in range(piv, r)]


def normalize_vec(v):
    g = 0
    for x in v:
        g = gcd(g, x)
    if g > 1:
        v = [x // g for x in v]
    for x in v:
        if x != 0:
            if x < 0:
                v = [-y for y in v]
            break
    return tuple(v)


def period_words(a, q, L, b=2):
    """L-windows of the purely periodic b-ary expansion of a/q (gcd(q,b)=1) over one full period."""
    words = []
    x = a % q
    start = x
    while True:
        y = x
        w = []
        for _ in range(L):
            y *= b
            w.append(y // q)
            y %= q
        words.append(tuple(w))
        x = x * b % q
        if x == start:
            return words


# --------------------------------------------------------------------------------------------
# A. cell engine (GF-177 / Phase 40 Thm 3.1 resonance) and exact (dim_FS, Dim_FS)
# --------------------------------------------------------------------------------------------

def depth(m, p, u):
    d = 0
    while m * p ** (d + 1) <= u:
        d += 1
    return d


def ray_to_weights(ray):
    """ray: dict m -> a_m for F = sum a_m T_m.  Weights on A_m = m T_m are a_m / m."""
    return {m: fq(a, m) for m, a in ray.items() if a != 0}


def cell_vector_for(weights, p, zv, phi, u):
    vec = [Fraction(0)] * phi
    for m, w in weights.items():
        d = depth(m, p, u)
        coef = Fraction(w) * Fraction(1, p ** d)
        for i in range(phi):
            vec[i] += coef * zv[m][i]
    return vec


def cell_vectors(weights, p, b):
    """u -> v_u = sum_m w_m p^(-d_m(u)) zeta^m in Q^phi(o), o = ord_p(b), cells u in [S, pS)."""
    o = order_mod(b, p)
    phi = euler_phi(o)
    S = max(weights)
    zv = zeta_vectors(o, S)
    return {u: cell_vector_for(weights, p, zv, phi, u) for u in range(S, p * S)}


def cutoff_extrema(rates, p):
    """rates: dict u -> Fraction rate, u in [S, pS).  f(S) = sum rates / (p-1), f(u+1) = f(u) + rate_u;
    extrema of f(t)/t over t in [S, pS] occur at integers.  Returns (min, max, argmin, argmax)."""
    S = min(rates)
    ok(sorted(rates) == list(range(S, p * S)), "cell range")
    total = sum(rates.values())
    f = fq(total, p - 1)
    ratios = {}
    for u in range(S, p * S + 1):
        ratios[u] = fq(f, u)
        if u < p * S:
            f += rates[u]
    ok(ratios[p * S] == ratios[S], "scale invariance f(pS)/(pS) = f(S)/S")
    mn = min(ratios.values())
    mx = max(ratios.values())
    return mn, mx, [u for u in ratios if ratios[u] == mn][0], [u for u in ratios if ratios[u] == mx][0]


def exact_dims(ray, p, b):
    """(dim_FS, Dim_FS) = (1 - max zeta, 1 - min zeta) with zeta = resonant-mass ratio (GF-177 H2)."""
    cv = cell_vectors(ray_to_weights(ray), p, b)
    res_ind = {u: Fraction(1 if all(x == 0 for x in v) else 0) for u, v in cv.items()}
    mn, mx, _, _ = cutoff_extrema(res_ind, p)
    resonant = [u for u, v in cv.items() if all(x == 0 for x in v)]
    return 1 - mx, 1 - mn, resonant


def theta(x):
    return fq(x, 1 - x)


def section_A():
    banner("A. exact (dim_FS, Dim_FS) of the Phase 40 resets from GF-177 Theorem H2/H4 (reconciliation)")
    p, b = 3, 2
    cases = [
        ("T_1 + 2 T_2", {1: 1, 2: 2}, (Fraction(1, 2), Fraction(3, 4)), [2]),
        ("3 T_1 + 2 T_2", {1: 3, 2: 2}, (Fraction(1, 4), Fraction(1, 2)), [3, 4, 5]),
        ("T_1 + (2/3) T_2", {1: 1, 2: Fraction(2, 3)}, (Fraction(1, 4), Fraction(1, 2)), [3, 4, 5]),
        ("T_20 + T_28 + T_35", {20: 1, 28: 1, 35: 1}, (Fraction(7, 10), Fraction(7, 8)), list(range(84, 105))),
    ]
    for name, ray, expect, res in cases:
        dim, Dim, resonant = exact_dims(ray, p, b)
        ok((dim, Dim) == expect, "%s exact dims %s vs %s" % (name, (dim, Dim), expect))
        ok(resonant == res, "%s resonant cells" % name)
        ok(theta(Dim) == p * theta(dim), "%s single cyclic run: theta(Dim) = p theta(dim)" % name)
        info("%-22s resonant cells %s  (dim_FS, Dim_FS) = (%s, %s)" %
             (name, res if len(res) < 6 else "%d..%d" % (res[0], res[-1]), dim, Dim))
    # Phase 40 Thm 3.1 closed forms coincide with the exact values
    u, cmin = 2, 1
    ok(Fraction(p * (u - cmin), (p - 1) * u) == Fraction(3, 4) and Fraction(u - cmin, (p - 1) * cmin) == Fraction(1, 2),
       "Thm 3.1 closed forms for T_1+2T_2 are exactly the GF-177 values")
    u, cmin = 84, 35
    ok(Fraction(p * (u - cmin), (p - 1) * u) == Fraction(7, 8) and Fraction(u - cmin, (p - 1) * cmin) == Fraction(7, 10),
       "Thm 3.1 closed forms for T_20+T_28+T_35 are exactly the GF-177 values")
    info("Phase 40 one-sided bounds p(u-c)/((p-1)u) and (u-c)/((p-1)c) equal the exact (Dim_FS, dim_FS) in all three cases")
    # GF-177 registry examples
    dim, Dim, res = exact_dims({2: 6, 3: 3}, 3, 2)
    ok((dim, Dim) == (Fraction(1, 2), Fraction(3, 4)) and res == [6, 7, 8],
       "GF-177 Phase 35 triple (weights 3,1 on A_2,A_3): (1/2, 3/4), cells 6,7,8")
    info("engine reproduces the GF-177 Phase 35 triple: weights (3,1) on A_2, A_3 -> resonant cells 6,7,8, (1/2, 3/4)")
    # exactness of a single cyclic run: all rational two-term resets on a grid
    cnt = 0
    for num in range(1, 13):
        for den in range(1, 13):
            if gcd(num, den) != 1:
                continue
            a = Fraction(num, den)
            _, _, res = exact_dims({1: 1, 2: a}, 3, 2)
            if res:
                cnt += 1
                dim, Dim, _ = exact_dims({1: 1, 2: a}, 3, 2)
                ok(theta(Dim) == 3 * theta(dim), "single run %s" % a)
                info("T_1 + (%s) T_2 resonant at cells %s -> (dim, Dim) = (%s, %s)" % (a, res, dim, Dim))
    ok(cnt == 2, "only a in {2/3, 2} reset on the grid (CR-02)")
    ok(Fraction(1, 3) < Fraction(1, 2) and Fraction(3, 5) < Fraction(3, 4), "Phase 40 Cor 3.2 lower bounds are not sharp")
    info("Phase 40 Cor 3.2 lower bounds (1/3, 3/5) for T_1+2T_2 are strictly below the exact (1/2, 3/4)")


# --------------------------------------------------------------------------------------------
# B. joint cell law of (T_1, T_2) on actual digits
# --------------------------------------------------------------------------------------------

def ray_partial(coefs, p, nmax):
    """sum over terms n = m p^j <= nmax of a_m / (m p^j 2^n), exact Fraction."""
    tot = Fraction(0)
    for m, a in coefs.items():
        j = 0
        while m * p ** j <= nmax:
            n = m * p ** j
            tot += Fraction(a) * Fraction(1, m * p ** j * 2 ** n)
            j += 1
    return tot


class Bits:
    """first B binary digits of F = sum a_m T_m (positive coefficients), certified by interval arithmetic."""

    def __init__(self, coefs, p, B, G=64):
        N = B + G
        part = ray_partial(coefs, p, N)
        eps = Fraction(sum(abs(Fraction(a)) for a in coefs.values()), 2 ** N)
        top = part + eps
        lo = (part.numerator << B) // part.denominator
        hi = (top.numerator << B) // top.denominator
        ok(lo == hi, "first %d bits certified (value in [partial, partial+eps])" % B)
        self.X, self.B = lo, B

    def bit(self, j):
        return (self.X >> (self.B - j)) & 1


def section_B():
    banner("B. joint cell law of (T_1, T_2) on actual digits: exact complement identity, support counts")
    p = 3
    B = 40000
    T1 = Bits({1: 1}, p, B)
    T2 = Bits({2: 1}, p, B)
    Z1 = Bits({1: 1, 2: 2}, p, B)      # T_1 + 2 T_2 = A_1 + A_2
    Z2 = Bits({1: 3, 2: 2}, p, B)      # 3 T_1 + 2 T_2 = 3 A_1 + A_2
    for k in range(1, 9):
        for j in range(2 * 3 ** k + 1, 3 ** (k + 1) + 1):
            ok(Z1.bit(j) == 0, "z1 gap bit %d" % j)
    for k in range(0, 9):
        for j in range(3 ** (k + 1) + 1, 2 * 3 ** (k + 1) + 1):
            ok(Z2.bit(j) == 0, "z2 gap bit %d" % j)
    info("z1 = T_1+2T_2 has binary digits 0 on (2*3^k, 3^(k+1)], k=1..8; z2 = 3T_1+2T_2 on (3^(k+1), 2*3^(k+1)], k=0..8 "
         "(first 40000 digits, certified)")
    # exact complement-shift identity in cell 2
    checked = 0
    for k in range(3, 9):
        for j in range(2 * 3 ** k + 1, 3 ** (k + 1) - 40):
            ok(T1.bit(j) + T2.bit(j + 1) == 1, "cell-2 complement identity at j=%d" % j)
            checked += 1
    info("cell 2: bit_j(T_1) + bit_{j+1}(T_2) = 1 verified at %d positions (k=3..8): x = 1 - 2y digitwise" % checked)

    # support counts of the limit measures (open dyadic cell meets the line a x + c y in Z)
    def supp(L, a, c):
        n = 1 << L
        pairs = set()
        for w1 in range(n):
            for w2 in range(n):
                lo = a * w1 + c * w2
                jmin = lo // n + 1
                if jmin * n < lo + a + c:
                    pairs.add((w1, w2))
        return pairs

    S2, S3 = {}, {}
    for L in range(1, 8):
        S2[L] = supp(L, 1, 2)
        S3[L] = supp(L, 3, 2)
        ok(len(S2[L]) == 2 ** (L + 1), "support of Haar on {x+2y=0}: exactly 2^(L+1) cells, L=%d" % L)
        ok(2 ** (L + 1) <= len(S3[L]) <= 5 * 2 ** L, "support of Haar on {3x+2y=0} between 2^(L+1) and 5*2^L, L=%d" % L)
    info("support sizes |supp(L)|: cell 2 (x+2y=0): %s ; cells 3,4,5 (3x+2y=0): %s" %
         ([len(S2[L]) for L in range(1, 8)], [len(S3[L]) for L in range(1, 8)]))

    def window(T, n, L):
        w = 0
        for i in range(1, L + 1):
            w = (w << 1) | T.bit(n + i)
        return w

    for L in range(1, 6):
        seen2, seen3 = set(), set()
        for n in range(2 * 3 ** 8, 3 ** 9 - L - 46):
            seen2.add((window(T1, n, L), window(T2, n, L)))
        for n in range(3 ** 9 + 46, 2 * 3 ** 9 - L - 46):
            seen3.add((window(T1, n, L), window(T2, n, L)))
        ok(seen2 <= S2[L], "observed cell-2 joint windows inside predicted support, L=%d" % L)
        ok(seen3 <= S3[L], "observed cells-3..5 joint windows inside predicted support, L=%d" % L)
        ok(len(seen2) == len(S2[L]), "cell-2 support filled on the sample, L=%d" % L)
        info("L=%d: observed distinct joint windows: cell 2: %d (support %d); cells 3-5: %d (support %d); 4^L = %d" %
             (L, len(seen2), len(S2[L]), len(seen3), len(S3[L]), 4 ** L))
        if L >= 4:
            ok(len(seen2 | seen3) < 4 ** L, "the pair is not jointly uniform at scale 3^8..3^9, L=%d" % L)
        m1 = set(w for w, _ in seen2 | seen3)
        ok(len(m1) == 2 ** L, "x-marginal window set full at L=%d" % L)
        m2 = set(w for _, w in seen2 | seen3)
        ok(len(m2) == 2 ** L, "y-marginal window set full at L=%d" % L)
    info("(finite measurement) the marginal window sets of T_1 and T_2 are full for L<=5 on this scale; "
         "the joint windows lie in a thin subset of the 4^L pairs")
    # annihilator lattices of (T_1, T_2)
    _, tcells = tuple_data([{1: 1}, {2: 1}], 3, 2)
    lat = {u: c[2] for u, c in tcells.items()}
    ok(lat[2] == [(1, 2)] and lat[3] == [(3, 2)] and lat[4] == [(3, 2)] and lat[5] == [(3, 2)],
       "annihilator lattices: Lambda_2 = Z(1,2), Lambda_3 = Lambda_4 = Lambda_5 = Z(3,2): %s" % lat)
    ok(abs(1 * 2 - 2 * 3) == 4, "index of Lambda_2 + Lambda_3 in Z^2 is |det| = 4")
    pts = set()
    for a in range(4):
        for c in range(4):
            x, y = Fraction(a, 4), Fraction(c, 4)
            if (x + 2 * y).denominator == 1 and (3 * x + 2 * y).denominator == 1:
                pts.add((x, y))
    ok(len(pts) == 4, "the two annihilator subgroups meet in exactly 4 points")
    info("Lambda_2 = Z(1,2) (cell 2), Lambda_u = Z(3,2) (cells 3,4,5); the two annihilator circles meet in 4 points")


# --------------------------------------------------------------------------------------------
# C. annihilator lattices, ranks, joint dimension and mutual information of cyclotomic tuples
# --------------------------------------------------------------------------------------------

def tuple_data(rays, p, b):
    """Per cell u: (rank rho_u, number n_u of nonresonant members, Z-basis of the annihilator lattice)."""
    S = max(max(r) for r in rays)
    o = order_mod(b, p)
    phi = euler_phi(o)
    zv = zeta_vectors(o, S)
    cells = {}
    for u in range(S, p * S):
        vecs = [cell_vector_for(ray_to_weights(r), p, zv, phi, u) for r in rays]
        den = 1
        for v in vecs:
            for x in v:
                den = lcm(den, x.denominator)
        K = int_kernel([[int(x * den) for x in v] for v in vecs], len(rays))
        cells[u] = (rank_Q(vecs), sum(1 for v in vecs if any(x != 0 for x in v)), sorted(normalize_vec(k) for k in K))
    return S, cells


def joint_summary(rays, p, b):
    S, cells = tuple_data(rays, p, b)
    rho = {u: Fraction(c[0]) for u, c in cells.items()}
    mi = {u: Fraction(c[1] - c[0]) for u, c in cells.items()}
    return cells, cutoff_extrema(rho, p), cutoff_extrema(mi, p)


def section_C():
    banner("C. cell law of cyclotomic tuples: rank, joint dimension, mutual information, annihilator lattices")
    cells, dj, dmi = joint_summary([{1: 1}, {2: 1}], 3, 2)
    ok(all(c[0] == 1 and c[1] == 2 for c in cells.values()), "(T_1,T_2): rank 1, both rays nonresonant in every cell")
    ok(dj[0] == 1 and dj[1] == 1, "dim_J = Dim_J = 1 for (T_1,T_2)")
    ok(dmi[0] == 1 and dmi[1] == 1, "mutual information rate = 1 for (T_1,T_2)")
    info("(T_1,T_2) b=2 p=3: rank 1 in all %d cells; dim_J = Dim_J = %s (of a possible 2); mutual information rate %s" %
         (len(cells), dj[0], dmi[0]))
    for (b, p, ms) in [(2, 3, (1, 2, 4, 5, 7)), (4, 3, (1, 2, 3, 5)), (4, 5, (1, 2, 3)), (8, 7, (1, 2, 3, 4)), (2, 3, (3, 6, 9))]:
        cells, dj, dmi = joint_summary([{m: 1} for m in ms], p, b)
        ok(euler_phi(order_mod(b, p)) == 1, "phi(d) = 1")
        ok(dj[0] == 1 and dj[1] == 1, "pure rays %s b=%d p=%d: dim_J = 1" % (ms, b, p))
        ok(dmi[0] == len(ms) - 1 and dmi[1] == len(ms) - 1, "MI rate r-1")
    info("pure ray tuples with phi(ord_p b) = 1, e.g. (T_1,T_2,T_4,T_5,T_7) at b=2, p=3: dim_J = Dim_J = 1, MI rate r-1")
    for (b, p, ms, expect) in [(2, 5, (1, 2, 3), 2), (2, 5, (1, 2), 2), (2, 7, (1, 2, 3), 2), (2, 7, (1, 2), 2),
                               (2, 5, (1, 15), 1), (2, 11, (1, 2, 3, 4, 5), 4)]:
        cells, dj, dmi = joint_summary([{m: 1} for m in ms], p, b)
        rk = set(c[0] for c in cells.values())
        ok(rk == {expect}, "pure-ray rank is u-independent: %s vs %d (b=%d p=%d ms=%s)" % (rk, expect, b, p, ms))
        ok(dj[0] == dj[1] == expect, "joint dimension of pure rays equals the rank")
    info("pure-ray rank is cell-independent and equals rank_Q{zeta^m}: (T_1,T_2,T_3) at b=2: p=5 -> 2, p=7 -> 2; "
         "(T_1..T_5) p=11 -> 4; (T_1,T_15) p=5 -> 1 (zeta_4^15 = -zeta_4)")
    # the two Phase 40 resets as a tuple
    cells, dj, dmi = joint_summary([{1: 1, 2: 2}, {1: 3, 2: 2}], 3, 2)
    ok([cells[u][0] for u in sorted(cells)] == [1, 1, 1, 1], "(T_1+2T_2, 3T_1+2T_2): rank 1 in every cell")
    ok([cells[u][1] for u in sorted(cells)] == [1, 1, 1, 1], "exactly one nonresonant member per cell")
    ok(dj[0] == 1 and dj[1] == 1, "dim_J of the reset pair = 1")
    ok(dmi[0] == 0 and dmi[1] == 0, "MI rate 0 for the reset pair")
    info("(T_1+2T_2, 3T_1+2T_2): marginal dimensions (1/2,3/4) and (1/4,1/2), but dim_J = Dim_J = 1 and mutual information rate 0")
    cells, dj, dmi = joint_summary([{1: 1}, {2: 1}, {3: 1}], 3, 2)
    ok(all(len(c[2]) == 2 for c in cells.values()), "(T_1,T_2,T_3): kernel lattice of rank 2 in each cell")
    ok(dj[0] == 1 and dmi[0] == 2, "(T_1,T_2,T_3): dim_J = 1, MI rate 2")
    info("(T_1,T_2,T_3) b=2 p=3: rank 1, kernel lattice of rank 2 in every cell, MI rate 2")
    cells, dj, dmi = joint_summary([{1: 1, 2: 2}, {2: 1}], 3, 2)
    info("(T_1+2T_2, T_2): per-cell (rank, #nonresonant, lattice basis) = %s; dim_J in [%s,%s], MI rate in [%s,%s]" %
         ({u: cells[u] for u in sorted(cells)}, dj[0], dj[1], dmi[0], dmi[1]))


# --------------------------------------------------------------------------------------------
# D. defect calculus: primary invariance, complexity, prime-power amplification, dirty packets
# --------------------------------------------------------------------------------------------

def phase_recursion(coef, b, ends):
    out = []
    Phi = Fraction(0)
    prev = 0
    for E in ends:
        Pi = sum((Fraction(c) * b ** (E - n) for n, c in coef.items() if prev < n <= E), Fraction(0))
        N = Pi.numerator // Pi.denominator
        delta = Pi - N
        Phi = frac_part(b ** (E - prev) * Phi + delta)
        out.append((Phi, delta, N))
        prev = E
    return out


def direct_phase(coef, b, ends):
    res = []
    for E in ends:
        z = sum((Fraction(c) * Fraction(1, b ** n) for n, c in coef.items() if n <= E), Fraction(0))
        res.append((frac_part(b ** E * z), z))
    return res


def ray_coefficients(ray, p, nmax):
    """c_n of sum_m a_m T_m = sum_n c_n b^-n:  c_{m p^j} = a_m / (m p^j)."""
    coef = {}
    for m, a in ray.items():
        j = 0
        while m * p ** j <= nmax:
            coef[m * p ** j] = coef.get(m * p ** j, 0) + fq(a, m * p ** j)
            j += 1
    return coef


def window_set(phases, L):
    """union of L-windows over full orbits of the purely periodic phases a/q (q odd)."""
    W = set()
    for (a, q) in phases:
        W.update(period_words(a, q, L))
    return W


def section_D():
    banner("D. defect calculus: primary invariance, complexity criterion, prime-power amplification, dirty packets")
    b = 2
    fams = [
        ("log 2, E_l = l^2", {n: Fraction(1, n) for n in range(1, 145)}, [l * l for l in range(1, 13)]),
        ("T_1+2T_2, E_k = 2*3^k", ray_coefficients({1: 1, 2: 2}, 3, 2 * 3 ** 6), [2 * 3 ** k for k in range(0, 6)]),
        ("T_20+T_28+T_35, E = 84, 252", ray_coefficients({20: 1, 28: 1, 35: 1}, 3, 315), [84, 252]),
    ]
    for name, coef, ends in fams:
        a = phase_recursion(coef, b, ends)
        d = direct_phase(coef, b, ends)
        for (Phi, delta, N), (Phid, z) in zip(a, d):
            ok(Phi == Phid, "%s: recursion = direct phase" % name)
            ok(bfree(Phi.denominator, b) == bfree(z.denominator, b), "%s: den'(Phi_l) = den'(z_E)" % name)
        info("%-30s den'(Phi_l) bit-lengths: %s" % (name, [bitlen(bfree(x[0].denominator, b)) for x in a]))
    # complexity counts
    cnt1, cnt3 = [], []
    P1 = [(1, 2 ** s - 1) for s in range(2, 24)]
    P3 = [(1, 3 ** k) for k in range(1, 11)]
    for L in range(1, 9):
        w1 = window_set(P1, L)
        cnt1.append(len(w1))
        ok(len(w1) <= L * (L + 1) // 2 + L + 2, "{1/(2^s-1)}: polynomial window complexity at L=%d" % L)
        w3 = window_set(P3, L)
        cnt3.append(len(w3))
        ok(len(w3) == 2 ** L, "{3^-k : k<=10} realises all 2^L words at L=%d" % L)
    info("window complexity |W_X(L)|, L=1..8: X={1/(2^s-1)}: %s (<= L(L+1)/2+L+2);  X={3^-k}: %s (= 2^L)" % (cnt1, cnt3))
    # full-period near-uniformity of prime-power phases
    worst = Fraction(0)
    for k in range(2, 9):
        q = 3 ** k
        for a in (1, 2, 4, 5, 7):
            for L in range(1, 7):
                if q < 2 ** L * 8:
                    continue
                cnt = {}
                for w in period_words(a, q, L):
                    cnt[w] = cnt.get(w, 0) + 1
                ok(len(cnt) == 2 ** L, "all words occur: 3^k=%d, L=%d" % (q, L))
                exp = Fraction(2 * q, 3 * 2 ** L)
                for c in cnt.values():
                    dev = abs(c - exp)
                    ok(dev < 2, "count within 2 of (2/3)3^k/2^L: k=%d a=%d L=%d" % (k, a, L))
                    worst = max(worst, dev)
    info("prime-power phases a/3^k over a full period: every L-word count is within 2 of (2/3)3^k/2^L "
         "(worst deviation observed %s)" % worst)
    # amplification countermodel C2: z = (2/3)(T_1 - 1/2), phase Phi_i = unit/3^(i+1)
    tot = Fraction(0)
    for i in range(1, 12):
        tot += Fraction(1, 3 ** (i + 1) * 2 ** (3 ** i - 1))
    zz = Fraction(2, 3) * (ray_partial({1: 1}, 3, 3 ** 11) - Fraction(1, 2))
    ok(tot == zz, "z = (2/3)(T_1 - 1/2): the amplification model is exactly the affine image of T_1")
    Bz = 3 ** 8 + 60
    zbits = (tot.numerator << Bz) // tot.denominator

    def zbit(j):
        return (zbits >> (Bz - j)) & 1

    for i in range(4, 7):
        Ei, Ei1 = 3 ** i - 1, 3 ** (i + 1) - 1
        Phi = Fraction(0)
        prev = 0
        for t in range(1, i + 1):
            Et = 3 ** t - 1
            Phi = frac_part(2 ** (Et - prev) * Phi + Fraction(1, 3 ** (t + 1)))
            prev = Et
        ok(Phi.denominator == 3 ** (i + 1), "Phi_i = unit / 3^(i+1)")
        words = period_words(Phi.numerator, Phi.denominator, 4)
        ok(len(words) == Ei1 - Ei, "gap length = full period of 2 mod 3^(i+1)")
        ok(all(tuple(zbit(Ei + 1 + s + t) for t in range(4)) == words[s] for s in range(len(words) - 24)),
           "gap windows of z are the orbit windows of Phi_i, i=%d" % i)
        cnt = {}
        for w in words:
            cnt[w] = cnt.get(w, 0) + 1
        exp = Fraction(2 * 3 ** (i + 1), 3 * 16)
        ok(len(cnt) == 16 and all(abs(c - exp) < 2 for c in cnt.values()), "gap %d: 4-windows near-uniform" % i)
        info("gap %d (length %d, denominator 3^%d): 4-window counts min %d max %d, uniform value %s" %
             (i, Ei1 - Ei, i + 1, min(cnt.values()), max(cnt.values()), exp))
    # dirty-packet charge for exact consecutive telescoping
    for th in (2, 3, 5):
        res = {}
        for lstar in (20, 21):
            num = sum(th ** l - th ** (l - 1) for l in range(1, lstar + 1) if l % 2 == 1)
            res[lstar] = Fraction(num, th ** lstar)
        ok(abs(res[21] - Fraction(th, th + 1)) < Fraction(1, 10 ** 6) and abs(res[20] - Fraction(1, th + 1)) < Fraction(1, 10 ** 6),
           "dirty fraction oscillates between 1/(theta+1) and theta/(theta+1), theta=%d" % th)
    info("telescoped pairs (dirty odd packets, E_l = theta^l): charged density oscillates in [1/(theta+1), theta/(theta+1)] "
         "(theta=3: [1/4, 3/4])")
    # polynomial-complexity phases with unbounded coprime defects
    ph = [Fraction(1, 2 ** (2 * l + 3) - 1) for l in range(1, 9)]
    deltas = []
    prevPhi = Fraction(0)
    for l, P in enumerate(ph, start=1):
        Ll = 6 * (2 * l + 3)
        deltas.append(frac_part(P - 2 ** Ll * prevPhi))
        prevPhi = P
    ok(len(set(bfree(d.denominator, 2) for d in deltas)) == len(deltas),
       "defects have distinct, unbounded coprime denominators")
    for L in range(1, 9):
        W = window_set([(P.numerator, P.denominator) for P in ph], L)
        ok(len(W) <= L * (L + 1) // 2 + L + 2, "complexity of {1/(2^(2l+3)-1)} at L=%d" % L)
    info("polynomial-complexity example: Phi_l = 1/(2^(2l+3)-1): defect denominators have bit-lengths %s, yet the "
         "window set has <= L(L+1)/2+L+2 words" % [bitlen(d.denominator) for d in deltas])


# --------------------------------------------------------------------------------------------
# E. two-prime joint resets (Kronecker)
# --------------------------------------------------------------------------------------------

def intervals(cells, p, S, nmax, kmin):
    out = []
    k = kmin
    while S * p ** k <= nmax:
        for u in cells:
            lo, hi = u * p ** k, (u + 1) * p ** k
            if lo < nmax:
                out.append((lo, min(hi, nmax)))
        k += 1
    out.sort()
    merged = []
    for lo, hi in out:
        if merged and lo <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))
    return merged


def inter_count(A, B, N):
    i = j = 0
    tot = 0
    while i < len(A) and j < len(B):
        lo = max(A[i][0], B[j][0])
        hi = min(A[i][1], B[j][1], N)
        if lo < hi:
            tot += hi - lo
        if A[i][1] < B[j][1]:
            i += 1
        else:
            j += 1
    return tot


def section_E():
    banner("E. two-prime joint resets (base 14, p = 3 and p = 5): density of joint resonance")
    b = 14
    ray = {1: 1, 2: 2}
    d3 = exact_dims(ray, 3, b)
    d5 = exact_dims(ray, 5, b)
    r3, r5 = d3[2], d5[2]
    ok(r3 == [2] and r5 == [2, 3, 4], "resonant cells of T_1+2T_2 in base 14: p=3 -> {2}, p=5 -> {2,3,4}: %s %s" % (r3, r5))
    ok(d3[:2] == (Fraction(1, 2), Fraction(3, 4)) and d5[:2] == (Fraction(1, 4), Fraction(5, 8)),
       "single-prime dims %s %s" % (d3[:2], d5[:2]))
    info("single-prime exact dimensions in base 14: p=3 (1/2, 3/4), p=5 (1/4, 5/8)")
    nmax = 10 ** 60
    I3 = intervals(r3, 3, 2, nmax, 2)
    I5 = intervals(r5, 5, 2, nmax, 2)
    pts = []
    N = 10 ** 6
    while N < nmax // 10:
        pts.append(N)
        N = N * 7 // 5 + 1
    dens = [Fraction(inter_count(I3, I5, N), N) for N in pts]
    ok(min(dens) > 0, "joint resonant density positive on the sample")
    info("(finite measurement) joint resonant density over %d cutoffs N in [10^6, 10^59]: min %s, max %s" %
         (len(pts), min(dens), max(dens)))

    def digits14(parts, N):
        tot = Fraction(0)
        for p, cf in parts:
            for m, a in cf.items():
                j = 0
                while m * p ** j <= N + 40:
                    n = m * p ** j
                    tot += Fraction(a) * Fraction(1, m * p ** j * 14 ** n)
                    j += 1
        X = (tot.numerator * 14 ** N) // tot.denominator
        ds = []
        for _ in range(N):
            ds.append(X % 14)
            X //= 14
        return ds[::-1]

    ds = digits14([(3, {1: 1, 2: 2}), (5, {1: 1, 2: 2})], 700)
    bad = [j for j in range(490, 617) if ds[j - 1] != 0]
    ok(not bad, "base-14 digits 490..616 of the p=3 plus p=5 sum vanish: %s" % bad[:5])
    nz = [j for j in range(1, 486) if ds[j - 1] != 0]
    ok(len(nz) > 100, "digits before the joint stretch are not zero (sanity)")
    info("base-14 digits 490..616 of (T_1+2T_2)^(3) + (T_1+2T_2)^(5) are all 0 (jointly resonant stretch [486,625)): exact; "
         "%d nonzero digits among positions 1..485" % len(nz))


# --------------------------------------------------------------------------------------------
# F. roster-wide reset scan and Bertrand barriers
# --------------------------------------------------------------------------------------------

def running_denominators(coef, b, emax):
    z = Fraction(0)
    out = [0]
    for E in range(1, emax + 1):
        if E in coef:
            z += Fraction(coef[E]) * Fraction(1, b ** E)
        out.append(bitlen(bfree(z.denominator, b)))
    return out


def scan_family(name, coef, b, emax, window):
    bl = running_denominators(coef, b, emax)
    reset_count = sum(1 for E in range(1, emax + 1) if bl[E] <= 1)
    tail = [Fraction(bl[E], E) for E in range(emax - window, emax + 1)]
    return name, bl, reset_count, min(tail), max(tail)


def v3fact(i):
    s, q = 0, 3
    while q <= i:
        s += i // q
        q *= 3
    return s


def section_F():
    banner("F. roster-wide natural-reset scan (b-free denominator information of the prefixes z_E) and Bertrand barriers")
    rows = []
    Em = 160
    rows.append(scan_family("ln 2 = sum 1/(n 2^n)", {n: Fraction(1, n) for n in range(1, Em + 1)}, 2, Em, 20))
    rows.append(scan_family("ln 3 = 2 artanh(1/2)", {n: Fraction(2, n) for n in range(1, Em + 1, 2)}, 2, Em, 20))
    rows.append(scan_family("arctan(1/2)", {n: Fraction((-1) ** ((n - 1) // 2), n) for n in range(1, Em + 1, 2)}, 2, Em, 20))
    rows.append(scan_family("Li_3(1/2) = sum 1/(n^3 2^n)", {n: Fraction(1, n ** 3) for n in range(1, Em + 1)}, 2, Em, 20))
    fact = 1
    ec = {}
    for n in range(1, 91):
        fact *= n
        ec[n] = Fraction(2 ** n, fact)
    rows.append(scan_family("e = sum 1/n! (b = 2)", ec, 2, 90, 15))
    bbp = {}
    for k in range(1, 101):
        bbp[k] = Fraction(4, 8 * k + 1) - Fraction(2, 8 * k + 4) - Fraction(1, 8 * k + 5) - Fraction(1, 8 * k + 6)
    rows.append(scan_family("pi (BBP, b = 16)", bbp, 16, 100, 15))

    def binom_family(blk, sign):
        return {blk * n: Fraction(sign ** n * central_binom(n)) for n in range(1, 61)}

    rows.append(scan_family("sqrt 2 = sum C(2n,n)/8^n (b=2)", binom_family(3, 1), 2, 3 * 60, 30))
    rows.append(scan_family("2/sqrt 3 = sum C(2n,n)/16^n (b=2)", binom_family(4, 1), 2, 4 * 60, 30))
    rows.append(scan_family("2/sqrt 5 = sum (-1)^n C(2n,n)/16^n (b=2)", binom_family(4, -1), 2, 4 * 60, 30))
    # cube root of 2 in base 6 at positions E_i = i + v_3(i!)
    c = {}
    prod = Fraction(1)
    for i in range(1, 70):
        prod = prod * Fraction(3 * (i - 1) + 1, i)
        Ei = i + v3fact(i)
        Nn = prod * 6 ** (Ei - i)
        ok(Nn.denominator == 1, "2^(1/3) packet %d is an integer in base 6 at E_i = i + v_3(i!)" % i)
        c[Ei] = Nn
    rows.append(scan_family("2^(1/3) = sum (1/3)_n/n! 2^-n (b=6)", c, 6, max(c), 20))
    print("   %-44s %5s %11s %9s %9s" % ("series", "E_max", "E with D=1", "min b/E", "max b/E"))
    for name, bl, rc, mn, mx in rows:
        print("   %-44s %5d %11d %9s %9s" % (name, len(bl) - 1, rc, mn, mx))
    d = {r[0]: r for r in rows}
    for nm in ("sqrt 2 = sum C(2n,n)/8^n (b=2)", "2/sqrt 3 = sum C(2n,n)/16^n (b=2)",
               "2/sqrt 5 = sum (-1)^n C(2n,n)/16^n (b=2)", "2^(1/3) = sum (1/3)_n/n! 2^-n (b=6)"):
        ok(d[nm][2] == len(d[nm][1]) - 1, "%s: every prefix has b-free denominator 1" % nm)
    for nm in ("ln 2 = sum 1/(n 2^n)", "ln 3 = 2 artanh(1/2)", "arctan(1/2)", "Li_3(1/2) = sum 1/(n^3 2^n)"):
        ok(d[nm][3] > Fraction(3, 5), "%s: coprime denominator information grows linearly, bits/E > 3/5" % nm)
    ok(d["e = sum 1/n! (b = 2)"][3] > 2, "e: bits/E > 2 at E ~ 90")
    ok(d["pi (BBP, b = 16)"][3] > 4, "BBP pi in base 16: bits per base-16 digit > 4")
    # Bertrand barriers: prime in (K, 2K] has a pole of exact order r in the block
    tot = 0
    for (b, K) in [(2, 5), (2, 9), (3, 7), (2, 20), (4, 12), (10, 11)]:
        Kp = 2 * K
        q = max(pp for pp in primes_upto(Kp) if pp > K)
        s = sum((Fraction(1, n) * Fraction(1, b ** n) for n in range(K + 1, Kp + 1)), Fraction(0))
        ok(vfrac(s, q) == -1, "ln-type block (%d,%d] b=%d: v_q = -1 for q=%d" % (K, Kp, b, q))
        s3 = sum((Fraction(1, n ** 3) * Fraction(1, b ** n) for n in range(K + 1, Kp + 1)), Fraction(0))
        ok(vfrac(s3, q) == -3, "Li_3 block: pole order 3")
        sa = sum((Fraction((-1) ** ((n - 1) // 2), n) * Fraction(1, b ** n) for n in range(K + 1, Kp + 1) if n % 2), Fraction(0))
        ok(3 * q > Kp and vfrac(sa, q) == -1, "arctan block pole at q=%d" % q)
        tot += 3
    for (K, Kp) in [(5, 10), (10, 20), (20, 40), (30, 60), (50, 100)]:
        cands = [q for q in primes_upto(8 * Kp + 5) if q % 4 == 1 and 2 * q > 8 * Kp + 6 and q >= 8 * (K + 1) + 1]
        ok(cands, "Breusch-type prime q = 1 mod 4 in the BBP block (%d,%d]" % (K, Kp))
        q = cands[0]
        sblock = Fraction(0)
        for k in range(K + 1, Kp + 1):
            term = Fraction(4, 8 * k + 1) - Fraction(2, 8 * k + 4) - Fraction(1, 8 * k + 5) - Fraction(1, 8 * k + 6)
            sblock += term * Fraction(1, 16 ** k)
        ok(vfrac(sblock, q) == -1, "BBP pi block (%d,%d] has a simple pole at q=%d" % (K, Kp, q))
        tot += 1
    info("Bertrand barrier checked on %d exact blocks (ln-type, Li_3 pole order 3, arctan, BBP pi)" % tot)
    # integer-coefficient (Lambert / partition) series: exact resets are trivial, footprints overflow
    Nd = 20000
    dcount = [0] * (Nd + 1)
    for dd in range(1, Nd + 1):
        for mult in range(dd, Nd + 1, dd):
            dcount[mult] += 1
    fp_d = Fraction(sum(bitlen(dcount[n]) for n in range(1, Nd + 1)), Nd)
    ok(fp_d > 2, "Lambert series sum d(n)/2^n: mean footprint bitlen(d(n)) > 2 bits per position")
    Np = 1500
    part = [1] + [0] * Np
    for n in range(1, Np + 1):
        tt, kk = 0, 1
        while kk * (3 * kk - 1) // 2 <= n:
            sg = 1 if kk % 2 == 1 else -1
            tt += sg * part[n - kk * (3 * kk - 1) // 2]
            if kk * (3 * kk + 1) // 2 <= n:
                tt += sg * part[n - kk * (3 * kk + 1) // 2]
            kk += 1
        part[n] = tt
    ok(part[10] == 42 and part[100] == 190569292, "partition recurrence sanity p(10)=42, p(100)=190569292")
    fp_p = Fraction(sum(bitlen(part[n]) for n in range(1, Np + 1)), Np)
    ok(fp_p > 20, "partition series sum p(n)/2^n: mean footprint > 20 bits per position at N=1500")
    info("(finite measurement) mean footprint bits per position: Lambert sum d(n)/2^n up to N=%d: %s; partition sum p(n)/2^n up to N=%d: %s "
         "(integer coefficients give trivial exact resets, but footprints exceed the unit budget: no compression certificate)" %
         (Nd, str(fp_d), Np, str(fp_p)))
    # Cahen's constant: partial sums of sum (-1)^k/(s_k - 1), Sylvester s_0=2, s_{k+1} = s_k^2 - s_k + 1
    sv = [2]
    for _ in range(11):
        sv.append(sv[-1] * sv[-1] - sv[-1] + 1)
    zc = Fraction(0)
    cah = []
    for K in range(1, 11):
        zc += Fraction((-1) ** (K - 1), sv[K - 1] - 1)
        cah.append((K, bitlen(bfree(zc.denominator, 2)), bitlen(sv[K] - 1)))
    ok(all(abs(3 * a - b) <= 3 for (K, a, b) in cah if K >= 5), "Cahen: odd-part denominator bits = (1/3) * bitlen(s_K - 1) + O(1) for 5 <= K <= 10")
    info("Cahen constant prefixes z_K (b=2): (K, bitlen of odd part of denominator, bitlen(s_K-1) ~ position where the next term enters) = %s" % cah)


# --------------------------------------------------------------------------------------------
# G. the binomial sqrt(2) packets
# --------------------------------------------------------------------------------------------

def section_G():
    banner("G. binomial sqrt(2) = sum C(2n,n)/8^n: exact reset, footprint, overflow, tail, grouping")
    Nm = 700
    M = [1]
    for n in range(1, Nm + 1):
        M.append(8 * M[-1] + central_binom(n))
    for n in range(0, Nm + 1):
        ok(val(M[n], 2) == s2(n) == val(central_binom(n), 2), "v_2(M_n) = s_2(n) = v_2(C(2n,n))")
    info("M_n = 8 M_{n-1} + C(2n,n) (so S_n = M_n/8^n), v_2(M_n) = v_2(C(2n,n)) = s_2(n) for n<=%d: phase Phi_n = 0, label count 1" % Nm)
    h, e = {}, {}
    for n in range(1, Nm + 1):
        c = central_binom(n)
        e[n] = 3 * n - s2(n)
        h[n] = 3 * n - bitlen(c) + 1
        ok(3 * n * c * c <= 16 ** n and 4 * n * c * c >= 16 ** n, "4^n/(2 sqrt n) <= C(2n,n) <= 4^n/sqrt(3n), n=%d" % n)
    for n in range(2, Nm):
        ok(e[n + 1] - e[n] == 2 + val(n + 1, 2), "e_n increments by 2 + v_2(n+1)")
        if n >= 3:
            ok(h[n + 1] <= e[n], "consecutive footprints overlap for n >= 3")
    ks = {}
    for j in (60, 120, 180, 240, 300, 450, 600):
        ks[j] = sum(1 for n in range(1, Nm + 1) if h[n] <= j <= e[n])
        ok(abs(3 * ks[j] - 2 * j) <= 6 * bitlen(j), "concurrency kappa(j) = 2j/3 + O(log j) at j=%d" % j)
    info("number of overlapping term footprints kappa(j) at binary position j: %s  (compare 2j/3: %s)" %
         (ks, {j: str(Fraction(2 * j, 3)) for j in ks}))
    horizon = {}
    for n in range(10, 201, 10):
        Sn = Fraction(M[n], 8 ** n)
        ok(Sn * Sn < 2, "S_n < sqrt 2")
        t = n
        while (Sn + Fraction(1, 2 ** (t + 1))) ** 2 > 2:
            t += 1
        ok((Sn + Fraction(1, 2 ** t)) ** 2 > 2 and (Sn + Fraction(1, 2 ** (t + 1))) ** 2 <= 2, "error exponent t_n found")
        horizon[n] = t
        ok(n <= t <= n + 8, "0 < sqrt2 - S_n < 2^-t_n with n <= t_n <= n + 8 (n=%d)" % n)
    info("error exponents t_n (0 < sqrt2 - S_n < 2^-t_n, maximal): %s" % {n: horizon[n] for n in (10, 50, 100, 150, 200)})
    ratios = {n: Fraction(horizon[n], 3 * n) for n in (50, 100, 150, 200)}
    ok(all(r < Fraction(2, 5) for r in ratios.values()), "efficiency (correct digits)/(bits of M_n) < 2/5")
    info("efficiency t_n/(3n) = %s -> 1/3" % {n: str(r) for n, r in ratios.items()})
    prev_nl, prev_foot = 0, None
    rows = []
    for l in range(1, 6):
        nl = 3 ** l
        Nl = sum(central_binom(n) * 8 ** (nl - n) for n in range(prev_nl + 1, nl + 1))
        El = 3 * nl
        foot = (El - bitlen(Nl) + 1, El)
        ov = 0 if prev_foot is None else max(0, prev_foot[1] - foot[0] + 1)
        rows.append((l, nl, bitlen(Nl), foot, ov))
        if prev_foot is not None:
            ok(foot[0] <= prev_foot[1], "group footprints overlap (group %d)" % l)
        prev_foot, prev_nl = foot, nl
    info("groups n in (3^(l-1), 3^l]: (l, n_l, bitlen N_l, footprint, overlap with previous) = %s" % rows)
    P2 = 8000
    r = isqrt(2 * 4 ** P2)
    bits = [(r >> (P2 - j)) & 1 for j in range(1, P2 + 1)]
    for L in (1, 2, 3, 4, 5, 6):
        cnt = {}
        for i in range(0, P2 - L):
            w = tuple(bits[i:i + L])
            cnt[w] = cnt.get(w, 0) + 1
        ok(len(cnt) == 2 ** L, "all %d-windows occur among the first %d bits of sqrt2" % (L, P2))
        info("L=%d: min count %d, max count %d (uniform %s)   [finite measurement]" % (L, min(cnt.values()), max(cnt.values()), Fraction(P2 - L, 2 ** L)))


# --------------------------------------------------------------------------------------------
# H. GF-232-type positive dyadic groups
# --------------------------------------------------------------------------------------------

def build_groups(xmax):
    used = set()
    groups = []
    X = 1
    while X <= xmax:
        A = [n for n in range(1, X + 1) if n not in used]
        if A:
            S = sum((Fraction(1, n * 2 ** n) for n in A), Fraction(0))
            helpers = []
            for p in sorted((q for q in primes_upto(X) if q % 2 == 1), reverse=True):
                emax = 0
                while p ** (emax + 1) <= X:
                    emax += 1
                for e in range(emax, 0, -1):
                    q = p ** e
                    qS = q * S
                    ok(qS.denominator % p != 0, "q S is p-integral before processing (p=%d, e=%d, X=%d)" % (p, e, X))
                    r = (qS.numerator * pow_inv(qS.denominator, p)) % p
                    units = []
                    for k in range(1, p - 1, 2):
                        m = q * k
                        while m <= X * X:
                            m *= 2
                        for mm in (m, 2 * m):
                            ok(val(mm, p) == e, "offered index has p-valuation exactly e")
                            units.append((mm, pow_inv((mm // q) * pow(2, mm, p), p)))
                    best = {0: []}
                    for idx, (mm, u) in enumerate(units):
                        new = dict(best)
                        for res, lst in best.items():
                            r2 = (res + u) % p
                            if r2 not in new:
                                new[r2] = lst + [idx]
                        best = new
                    pick = best.get((-r) % p)
                    ok(pick is not None, "subset sums of p-1 units fill Z/p (p=%d)" % p)
                    for idx in pick:
                        S += Fraction(1, units[idx][0] * 2 ** units[idx][0])
                        helpers.append(units[idx][0])
            ok(S.denominator & (S.denominator - 1) == 0, "group sum is dyadic (X=%d)" % X)
            group = sorted(A + helpers)
            ok(len(set(group)) == len(group) and not (set(group) & used), "group disjoint from earlier groups")
            ok(all(X * X < m <= 4 * X * X for m in helpers), "helpers lie in (X^2, 4X^2]")
            used |= set(group)
            groups.append((X, group, S))
        X *= 2
    return groups


def section_H():
    banner("H. GF-232-type positive dyadic groups: independent construction, odd-denominator information, footprints")
    groups = build_groups(128)
    table = []
    for X, G, S in groups:
        e_ = S.denominator.bit_length() - 1
        Nn = S.numerator
        hbit = e_ - bitlen(Nn) + 1
        table.append((X, len(G), min(G), max(G), e_, hbit))
        ok(Nn % 2 == 1 or e_ == 0, "numerator odd (last set bit at e)")
        ok(min(G) + bitlen(min(G)) - 2 <= hbit <= min(G) + bitlen(min(G)) + 2, "top bit at min index + log2(min) (+-2)")
        if X >= 4:
            ok(max(G) > X * X, "group G_X has an index > X^2 (helpers are forced)")
    print("   (stage X, size, min index, max index, e = last set bit, h = first set bit)")
    for row in table:
        print("   %s" % (row,))
    cover = sorted(n for X, G, S in groups for n in G)
    ok(cover == sorted(set(cover)), "groups pairwise disjoint")
    ok(all(n in cover for n in range(1, 129)), "every index <= 128 is covered")
    for X, G, S in groups:
        if X >= 4:
            for p in primes_upto(X):
                if X // 2 < p <= X and p % 2 == 1:
                    ok(p in G, "prime %d in (X/2, X] lies in the stage-%d group" % (p, X))
    conc = {}
    for N in (3, 5, 9, 17, 33, 65, 100, 128):
        conc[N] = sum(1 for X, G, S in groups if min(G) <= N < max(G))
    info("number of groups open at index time N (started, not closed): %s" % conc)
    for N in range(1, 129):
        SN = sum((Fraction(1, n * 2 ** n) for n in range(1, N + 1)), Fraction(0))
        closed = sum((S for X, G, S in groups if max(G) <= N), Fraction(0))
        AN = SN - closed
        ok(bfree(AN.denominator, 2) == bfree(SN.denominator, 2), "den_odd(A_N) = den_odd(S_N), N=%d" % N)
        for pp in primes_upto(N):
            if pp % 2 == 1 and 2 * pp > N:
                ok(vfrac(AN, pp) == -1, "prime %d in (N/2, N] has a simple pole in the unfinished aggregate A_%d" % (pp, N))
    info("invariance den_odd(A_N) = den_odd(S_N) and simple poles at every odd prime in (N/2, N] verified for N <= 128")
    cheb = {}
    for N in (32, 64, 128, 256, 512, 1024):
        Pn = 1
        for pp in primes_upto(N):
            if pp % 2 == 1 and 2 * pp > N:
                Pn *= pp
        cheb[N] = bitlen(Pn)
        ok(2 * bitlen(Pn) >= N, "unfinished aggregate carries >= N/2 bits of odd-denominator information at N=%d" % N)
    info("bitlen of prod{odd primes in (N/2, N]} (lower bound for den_odd(A_N), conserved under regrouping): %s" % cheb)
    foot = [(row[5], row[4]) for row in table]
    for i in range(1, len(foot)):
        if table[i][0] >= 8:
            ok(foot[i][0] < foot[i - 1][1], "footprint of stage %d overlaps the previous stage" % table[i][0])
    cum = 0
    ovf = []
    for i, (hb, eb) in enumerate(foot):
        cum += eb - hb + 1
        ovf.append((table[i][0], Fraction(cum, eb)))
    info("overflow ratio (sum of footprint lengths up to stage)/(e_stage): %s" % [(x, str(y)) for x, y in ovf])
    ok(all(r > 1 for x, r in ovf if x >= 16), "overflow ratio exceeds 1 from stage 16 on")


def main():
    audit_source()
    section_A()
    section_B()
    section_C()
    section_D()
    section_E()
    section_F()
    section_G()
    section_H()
    print("\nSUMMARY: %d [exact] checks passed; zero floats; exit 0" % COUNT["exact"])


if __name__ == "__main__":
    main()
