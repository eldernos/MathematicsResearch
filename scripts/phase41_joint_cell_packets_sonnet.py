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


def det_int(M):
    """exact integer determinant (Bareiss, fraction-free)"""
    n = len(M)
    if n == 0:
        return 1
    A = [list(r) for r in M]
    sign, prev = 1, 1
    for k in range(n - 1):
        if A[k][k] == 0:
            sw = None
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    sw = i
                    break
            if sw is None:
                return 0
            A[k], A[sw] = A[sw], A[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[n - 1][n - 1]


def minors_gcd(B):
    """gcd of all s x s minors of an s x r integer matrix B; the rows of B span a SATURATED sublattice of Z^r iff this equals 1"""
    s = len(B)
    r = len(B[0]) if B else 0
    g = 0
    for cols in itertools.combinations(range(r), s):
        g = gcd(g, det_int([[B[i][j] for j in cols] for i in range(s)]))
    return g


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
    within each cell, f(t) = f(u) + (t-u)*rate_u. The ratio f(t)/t is monotone or constant
    there, so extrema occur at integers. Returns (min, max, argmin, argmax)."""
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
    # Theorem 2.1 closed forms for EVERY single resonant run [a, a+rho) in [S, pS) (synthetic rate profiles, exact),
    # including the degenerate full run (rho = (p-1) S, a = S) where zeta is constant and f(t) <= t only weakly
    runs = 0
    for pp in (3, 5):
        for S in range(2, 7):
            for a in range(S, pp * S):
                for rho in range(1, pp * S - a + 1):
                    rates = {u: Fraction(1 if a <= u < a + rho else 0) for u in range(S, pp * S)}
                    mn, mx, _, _ = cutoff_extrema(rates, pp)
                    ok(mn == Fraction(rho, (pp - 1) * a) and mx == Fraction(pp * rho, (pp - 1) * (a + rho)),
                       "Thm 2.1 closed forms p=%d S=%d run [%d,%d)" % (pp, S, a, a + rho))
                    runs += 1
                    f = Fraction(rho, pp - 1)
                    for u in range(S, pp * S + 1):
                        ok(f <= u, "f(t) <= t (weak inequality) at integer cutoffs")
                        if u < pp * S:
                            f += rates[u]
    full = cutoff_extrema({u: Fraction(1) for u in range(2, 6)}, 3)
    ok(full[0] == 1 and full[1] == 1, "full resonant run: zeta constant 1 (weak inequality f <= t, derivative >= 0)")
    info("Theorem 2.1 closed forms verified for all %d single runs with p in {3,5}, S<=6; full resonant run gives constant zeta = 1" % runs)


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
    # exact complement-shift identity in cell 2 on the full proved range 2*3^k < j <= 3^(k+1), k = 1..8
    checked = 0
    for k in range(1, 9):
        for j in range(2 * 3 ** k + 1, 3 ** (k + 1) + 1):
            ok(T1.bit(j) + T2.bit(j + 1) == 1, "cell-2 complement identity at j=%d" % j)
            checked += 1
    info("cell 2: bit_j(T_1) + bit_{j+1}(T_2) = 1 verified at all %d positions 2*3^k < j <= 3^(k+1), k=1..8 (the proved range)" % checked)
    # proof ingredients of Theorem 3.1(iii): truncations x_k, y_k, exact denominator 3^k, exact sum 1, distance to the dyadic grid, tail bound
    for k in range(1, 7):
        xk = sum((Fraction(1, 3 ** j * 2 ** (3 ** j)) for j in range(0, k + 1)), Fraction(0))
        yk = sum((Fraction(1, 2 * 3 ** j * 2 ** (2 * 3 ** j)) for j in range(0, k + 1)), Fraction(0))
        ok(((xk + 2 * yk) * 2 ** (2 * 3 ** k)).denominator == 1, "2^(2*3^k) (x_k + 2 y_k) is an integer (LTE pairing), k=%d" % k)
        for n in (2 * 3 ** k, 2 * 3 ** k + 1, 3 ** (k + 1) - 1, 3 ** (k + 1)):
            a = frac_part(2 ** n * xk)
            c = frac_part(2 ** (n + 1) * yk)
            ok(a.denominator == 3 ** k and c.denominator == 3 ** k, "fractional parts have exact denominator 3^k, k=%d n=%d" % (k, n))
            ok(a + c == 1, "{2^n x_k} + {2^(n+1) y_k} = 1 exactly (not eps), k=%d n=%d" % (k, n))
            for L in (1, 2, 5, 9):
                # distance of a/3^k to every point of the grid 2^-L Z is at least 3^-k 2^-L
                for mm in range(0, 2 ** L + 1):
                    d = abs(a - Fraction(mm, 2 ** L))
                    ok(d >= Fraction(1, 3 ** k * 2 ** L), "grid distance >= 3^-k 2^-L, k=%d n=%d L=%d" % (k, n, L))
                if n + L <= 3 ** (k + 1):
                    # tail bound t_x < 2 * 3^-(k+1) 2^-3^(k+1); need 2^n t_x < 3^-k 2^-L, i.e. 2^(n+1+L) 3^k < 3^(k+1) 2^(3^(k+1))
                    ok(2 ** (n + 1 + L) * 3 ** k < 3 ** (k + 1) * 2 ** (3 ** (k + 1)), "scaled tail below the grid distance, k=%d n=%d L=%d" % (k, n, L))
        # consecutive-term ratio of the A_1 tail: (1/3) 2^(-2*3^j) <= 1/512 for j >= 1, so the tail is < 2 x first term
        ok(all(Fraction(1, 3 * 2 ** (2 * 3 ** j)) <= Fraction(1, 512) for j in range(k + 1, k + 8)), "tail ratio bound")
    info("Theorem 3.1(iii) proof: x_k, y_k truncations at depth k <= 6: exact denominator 3^k, {2^n x_k} + {2^(n+1) y_k} = 1, "
         "grid distance >= 3^-k 2^-L, and tail < grid distance whenever n + L <= 3^(k+1): exact")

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

    def supp_strip(L, a, c):
        """boxes that can contain a point with a x + c y in Z + (0, 2^-L): exists integer j with s <= j 2^L <= s + a + c - 1"""
        n = 1 << L
        pairs = set()
        for w1 in range(n):
            for w2 in range(n):
                s = a * w1 + c * w2
                jmin = -((-s) // n)
                if jmin * n <= s + a + c - 1:
                    pairs.add((w1, w2))
        return pairs

    S2, S3, T2s, T3s = {}, {}, {}, {}
    for L in range(1, 9):
        S2[L] = supp(L, 1, 2)
        S3[L] = supp(L, 3, 2)
        T2s[L] = supp_strip(L, 1, 2)
        T3s[L] = supp_strip(L, 3, 2)
        ok(len(S2[L]) == 2 ** (L + 1), "support of Haar on {x+2y=0}: exactly 2^(L+1) cells, L=%d" % L)
        ok(2 ** (L + 1) <= len(S3[L]) <= 5 * 2 ** L, "support of Haar on {3x+2y=0} between 2^(L+1) and 5*2^L, L=%d" % L)
        ok(S2[L] <= T2s[L] and S3[L] <= T3s[L], "line supports are inside the strip supports, L=%d" % L)
        ok(len(T2s[L]) <= 5 * 2 ** L + 9 and len(T3s[L]) <= 9 * 2 ** L + 25,
           "strip supports: |S~_2(L)| <= 5*2^L + 9 and |S~_3(L)| <= 9*2^L + 25, L=%d" % L)
    info("support sizes |supp(L)|, L=1..8: cell 2 line x+2y=0: %s ; cells 3,4,5 line 3x+2y=0: %s" %
         ([len(S2[L]) for L in range(1, 9)], [len(S3[L]) for L in range(1, 9)]))
    info("strip supports |S~(L)| (boxes meeting a x + c y in Z + (0, 2^-L)): x+2y: %s ; 3x+2y: %s  (bounds 5*2^L+9, 9*2^L+25)" %
         ([len(T2s[L]) for L in range(1, 9)], [len(T3s[L]) for L in range(1, 9)]))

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
        # tight proved margins (Theorem 3.2): windows with n + L <= 3^(k+1) (cell 2) and n + L <= 2*3^(k+1) (cells 3-5, n >= 3^(k+1)), k = 8,
        # must lie in the STRIP supports (not necessarily in the line supports)
        tight2, tight3 = set(), set()
        for n in range(2 * 3 ** 8, 3 ** 9 - L + 1):
            tight2.add((window(T1, n, L), window(T2, n, L)))
        for n in range(3 ** 9, 2 * 3 ** 9 - L + 1):
            tight3.add((window(T1, n, L), window(T2, n, L)))
        ok(tight2 <= T2s[L] and tight3 <= T3s[L], "tight-margin windows inside the strip supports, L=%d" % L)
        info("L=%d: observed distinct joint windows (margin 46): cell 2: %d (line support %d); cells 3-5: %d (line support %d); 4^L = %d; "
             "tight margin (strip supports %d, %d): observed %d, %d" %
             (L, len(seen2), len(S2[L]), len(seen3), len(S3[L]), 4 ** L, len(T2s[L]), len(T3s[L]), len(tight2), len(tight3)))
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
    torus_map_lemma()


def torus_map_lemma():
    """Box-counting lemma for the determinant -4 torus endomorphism (u,v) -> (u + 2v, 3u + 2v) mod 1 (reset pair from (T_1,T_2)):
    (i) an input box of side 2^-(L+3) meets at most 4 output boxes of side 2^-L;
    (ii) the preimage of an output L-box meets at most 24*4 = 96 input L-boxes (analytic bound; exact enumeration gives the maximum below)."""
    best_out = 0
    best_in = 0
    for L in range(1, 5):
        n = 1 << L
        m = 1 << (L + 3)
        for a in range(m):
            for b in range(m):
                x0, x1 = a + 2 * b, a + 1 + 2 * (b + 1)          # integer numerators over m
                y0, y1 = 3 * a + 2 * b, 3 * (a + 1) + 2 * (b + 1)
                # output cell index k covers [k/n, (k+1)/n); the open interval (x0/m, x1/m) meets cells floor(x0 n/m) .. ceil(x1 n/m) - 1
                cx = (x1 * n + m - 1) // m - (x0 * n) // m
                cy = (y1 * n + m - 1) // m - (y0 * n) // m
                best_out = max(best_out, cx * cy)
        ok(best_out <= 4, "an input (L+3)-box meets at most 4 output L-boxes, L=%d" % L)
        # preimage of an output box: (u,v) = M^-1 (x + kx, y + ky), M^-1 = (1/4) [[-2, 2], [3, -1]]; bounding rectangles over kx in 0..3, ky in 0..5
        for i in range(n):
            for j in range(n):
                boxes = set()
                for kx in range(0, 4):
                    for ky in range(0, 6):
                        us, vs = [], []
                        for (xx, yy) in ((i, j), (i + 1, j), (i, j + 1), (i + 1, j + 1)):
                            X = xx + kx * n
                            Y = yy + ky * n                      # coordinates scaled by n
                            us.append(Fraction(-2 * X + 2 * Y, 4))   # u * n
                            vs.append(Fraction(3 * X - Y, 4))        # v * n
                        u0, u1, v0, v1 = min(us), max(us), min(vs), max(vs)
                        if u1 <= 0 or u0 >= n or v1 <= 0 or v0 >= n:
                            continue
                        ulo, uhi, vlo, vhi = max(u0, Fraction(0)), min(u1, Fraction(n)), max(v0, Fraction(0)), min(v1, Fraction(n))
                        for a in range(ulo.numerator // ulo.denominator, -((-uhi.numerator) // uhi.denominator)):
                            for b in range(vlo.numerator // vlo.denominator, -((-vhi.numerator) // vhi.denominator)):
                                boxes.add((a, b))
                best_in = max(best_in, len(boxes))
        ok(best_in <= 96, "a preimage meets at most 96 input L-boxes (analytic), L=%d" % L)
    info("torus map (u,v) -> (u+2v, 3u+2v), det -4: max output L-boxes per input (L+3)-box = %d (<= 4); max input L-boxes per output-box preimage "
         "(bounding rectangles, L<=4) = %d (<= 96 analytic)" % (best_out, best_in))
    ok(best_out == 4 and best_in <= 16, "exact constants 4 and <= 16 on L <= 4")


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
        icols = [[int(x * den) for x in v] for v in vecs]
        K = int_kernel(icols, len(rays))
        rk = rank_Q(vecs)
        ok(len(K) == len(rays) - rk, "kernel lattice rank = r - rank")
        for kv in K:
            for row in range(len(icols[0])):
                ok(sum(kv[j] * icols[j][row] for j in range(len(rays))) == 0, "kernel vector annihilates the cell vectors")
        if K:
            ok(minors_gcd(K) == 1, "kernel basis is SATURATED (gcd of maximal minors = 1): it is a Z-basis of the full integral kernel")
        cells[u] = (rk, sum(1 for v in vecs if any(x != 0 for x in v)), sorted(normalize_vec(k) for k in K))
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
        ok(dj[0] == dj[1] == expect, "the cutoff rank bound is constant")
    info("pure-ray rank is cell-independent and equals rank_Q{zeta^m}: (T_1,T_2,T_3) at b=2: p=5 -> 2, p=7 -> 2; "
         "(T_1..T_5) p=11 -> 4; (T_1,T_15) p=5 -> 1 (zeta_4^15 = -zeta_4)")
    # the two Phase 40 resets as a tuple
    cells, dj, dmi = joint_summary([{1: 1, 2: 2}, {1: 3, 2: 2}], 3, 2)
    ok([cells[u][0] for u in sorted(cells)] == [1, 1, 1, 1], "(T_1+2T_2, 3T_1+2T_2): rank 1 in every cell")
    ok([cells[u][1] for u in sorted(cells)] == [1, 1, 1, 1], "exactly one nonresonant member per cell")
    ok(dj[0] == 1 and dj[1] == 1, "cell-rank upper bound of the reset pair: Dim_J <= 1 (the value 1 itself follows from the torus-map lemma, not from ranks)")
    ok(dmi[0] == 0 and dmi[1] == 0, "per-cell (nonresonant members - rank) = 0 for the reset pair")
    info("(T_1+2T_2, 3T_1+2T_2): marginal dimensions (1/2,3/4) and (1/4,1/2); cell-rank bound Dim_J <= 1 (equality by the det -4 torus-map lemma); "
         "per-cell excess (#nonresonant - rank) = 0, i.e. in every cell one marginal is the constant zero window (cutoff-normalized MI -> 0)")
    # saturation: the kernel routine uses unimodular column operations, so it returns a Z-basis of the FULL integral kernel;
    # contrast with a naive rational basis with cleared denominators
    Kc = int_kernel([[2], [1], [1]], 3)
    ok(len(Kc) == 2 and minors_gcd(Kc) == 1, "int_kernel of 2x+y+z=0 is saturated")
    naive = [[-1, 2, 0], [-1, 0, 2]]
    ok(minors_gcd(naive) == 2, "the naive basis (-1,2,0),(-1,0,2) of the same rational kernel is NOT saturated (gcd of minors 2): it misses (-1,1,1)")
    ok(all(2 * v[0] + v[1] + v[2] == 0 for v in Kc), "basis vectors lie in the kernel")
    info("saturation test (gcd of maximal minors = 1) passes for every lattice computed by this verifier; naive basis of 2x+y+z=0 has gcd 2")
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
    # C-03: finite coprime parts do NOT imply a finite phase set.  E_l = l(l+1), coefficient b^-l at position E_l:
    # packet Pi_l = b^(E_l - E_l) b^-l ... = b^-l, so N_l = 0, delta_l = b^-l, Phi_l = b^-l  (the previous phase scales by b^L_l, an integer multiple)
    for bb in (2, 3, 5):
        Es = [l * (l + 1) for l in range(1, 9)]
        coef_c3 = {Es[l - 1]: Fraction(1, bb ** l) for l in range(1, 9)}
        res = phase_recursion(coef_c3, bb, Es)
        for l, (Phi, delta, N) in enumerate(res, start=1):
            ok(N == 0 and delta == Fraction(1, bb ** l), "C-03 counterexample: packet l=%d has N_l = 0, delta_l = b^-l (b=%d)" % (l, bb))
            ok(Phi == Fraction(1, bb ** l), "C-03 counterexample: Phi_l = b^-l exactly (b=%d, l=%d)" % (bb, l))
            ok(bfree(Phi.denominator, bb) == 1, "C-03 counterexample: coprime part of the denominator of Phi_l is 1")
        ok(len(set(x[0] for x in res)) == len(res), "C-03 counterexample: all eight phases are distinct (b=%d)" % bb)
    info("C-03: E_l = l(l+1), coefficient b^-l at E_l (b = 2,3,5): N_l = 0, Phi_l = b^-l pairwise distinct while every coprime part is 1; "
         "a finite coprime part set does not give a finite phase set")
    # unbounded radix-adic transients, bounded coprime part: the digit sequence of Phi_l = b^-l is 0^(l-1) 1 0 ..., windows of length L: <= L+1 words
    for bb in (2, 3):
        # words of b^-l (terminating): the digit string 0^(l-1) 1 0^infinity; windows of length 6 seen over l <= 59
        W6 = set()
        for l in range(1, 60):
            digs = [0] * (l - 1) + [1] + [0] * 80
            for s0 in range(0, l + 1):
                W6.add(tuple(digs[s0:s0 + 6]))
        ok(len(W6) <= 6 + 1, "terminating phases b^-l: at most L+1 windows of length L=6 (b=%d)" % bb)
    info("(window complexity) the terminating phases b^-l have at most L+1 windows of length L: bounded transients are not needed for a complexity hypothesis")
    # Mersenne union window bound, s <= 40, L <= 10:  s >= L gives <= L+1 words (at most one 1); s < L gives <= s words each
    mers = {}
    for L in range(1, 11):
        Wm = set()
        for s in range(2, 41):
            Wm.update(period_words(1, 2 ** s - 1, L))
        mers[L] = len(Wm)
        ok(len(Wm) <= (L * L + L + 2) // 2 + L, "Mersenne union window bound at L=%d" % L)
        # analytic count: s >= L: windows with at most one 1: L+1 words; s < L: at most s cyclic shifts
        ana = (L + 1) + sum(s for s in range(2, L))
        ok(len(Wm) <= ana, "analytic count (L+1) + sum_{s<L} s bounds the union at L=%d" % L)
    info("Mersenne phases {1/(2^s-1): 2<=s<=40}: union window counts L=1..10: %s; analytic bound (L+1) + sum_{2<=s<L} s "
         "holds at every L" % [mers[L] for L in range(1, 11)])
    # carry lemma (Theorem 4.2): if tau < b^-(s+r+1) and r is the longest run of digits b-1 of the (purely periodic) phase Phi,
    # then the first s digits of Phi + tau are those of Phi; equivalent to frac(b^s Phi) <= 1 - b^-(r+1)
    nchk = 0
    for bb in (2, 3, 10):
        for q in (5, 7, 9, 11, 13, 17, 31, 63, 127):
            if gcd(q, bb) != 1:
                continue
            for a in range(1, q):
                digs = [w[0] for w in period_words(a, q, 1, bb)]
                per = len(digs)
                r = 0
                for st in range(per):
                    run = 0
                    while run < per and digs[(st + run) % per] == bb - 1:
                        run += 1
                    r = max(r, run)
                for sft in range(per):
                    x = Fraction(a * bb ** sft % q, q)
                    ok(x <= 1 - Fraction(1, bb ** (r + 1)), "carry lemma: frac(b^s Phi) <= 1 - b^-(r+1), b=%d q=%d a=%d" % (bb, q, a))
                    nchk += 1
    info("carry lemma frac(b^s Phi) <= 1 - b^-(r+1) (r = longest run of digits b-1) checked at %d (b,q,a,s) cases" % nchk)
    # endpoint charge densities for T_1 + 2T_2 at the stage ends E_k = 2*3^k (Theorem 4.2): charge ell_k = bitlen(N_k) per window length 4*3^(k-1)
    ends = [2 * 3 ** k for k in range(0, 9)]
    resz = phase_recursion(ray_coefficients({1: 1, 2: 2}, 3, 2 * 3 ** 8), 2, ends)
    chg = []
    cum_l, cum_len = 0, 0
    for k in range(1, 9):
        Nk = resz[k][2]
        ell = bitlen(Nk)
        Lk = ends[k] - ends[k - 1]
        cum_l += ell
        cum_len += Lk
        chg.append((k, ell, Lk, Fraction(cum_l, ends[k])))
    ok(all(abs(c[3] - Fraction(3, 4)) < Fraction(1, 5) for c in chg[3:]), "T_1+2T_2: cumulative footprint charge ratio near 3/4 at endpoints (k>=4)")
    info("T_1+2T_2 stage ends E_k = 2*3^k: (k, ell_k, L_k, cumulative charge / E_k) = %s" % [(k, e, l, str(c)) for k, e, l, c in chg])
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
    info("polynomial-complexity example: Phi_l = 1/(2^(2l+3)-1): innovation delta_l denominators have bit-lengths %s, and the "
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
    I3 = intervals(r3, 3, 2, nmax, 0)      # kmin = 0: the full sequence of resonant intervals from scale 0 (first interval [2,3))
    I5 = intervals(r5, 5, 2, nmax, 0)
    pts = []
    N = 10 ** 6
    while N < nmax // 10:
        pts.append(N)
        N = N * 7 // 5 + 1
    dens = [Fraction(inter_count(I3, I5, N), N) for N in pts]
    ok(min(dens) > 0, "joint resonant density positive on the sample")
    info("(finite measurement) joint resonant density over %d cutoffs N in [10^6, 10^59]: min %s, max %s" %
         (len(pts), min(dens), max(dens)))

    # intersections of the resonant interval sequences (full sequence from scale 0)
    Jl = []
    for (a1, b1) in I3:
        for (a2, b2) in I5:
            lo, hi = max(a1, a2), min(b1, b2)
            if lo < hi and hi <= 10 ** 4:
                Jl.append((lo, hi))
    ok(Jl[:4] == [(2, 3), (18, 25), (54, 81), (486, 625)], "first intersections of the resonant interval sequences: [2,3), [18,25), [54,81), [486,625): %s" % Jl[:6])
    info("intersections J = I_3 cap I_5 (positions up to 10^4): %s" % Jl)

    def digits14(parts, N, tail):
        """first N base-14 digits with a rigorous tail enclosure: value in [tot, tot + 4*14^-(N+tail)] and the floors agree."""
        tot = Fraction(0)
        for p, cf in parts:
            for m, a in cf.items():
                j = 0
                while m * p ** j <= N + tail:
                    n = m * p ** j
                    tot += Fraction(a) * Fraction(1, m * p ** j * 14 ** n)
                    j += 1
        top = tot + Fraction(4, 14 ** (N + tail))
        lo = (tot.numerator * 14 ** N) // tot.denominator
        hi = (top.numerator * 14 ** N) // top.denominator
        ok(lo == hi, "base-14 digit enclosure: partial sum and partial sum + 4*14^-(N+tail) have the same %d-digit floor" % N)
        ds = []
        X = lo
        for _ in range(N):
            ds.append(X % 14)
            X //= 14
        return ds[::-1]

    ds = digits14([(3, {1: 1, 2: 2}), (5, {1: 1, 2: 2})], 700, 60)
    for (a1, b1) in Jl:
        if b1 <= 700:
            ok(all(ds[j - 1] == 0 for j in range(a1 + 1, b1)), "digits on (a, b) of J = [a,b) vanish, [a,b)=[%d,%d)" % (a1, b1))
            ok(a1 == 2 or ds[a1 - 1] != 0, "the left end position a is a nonzero digit (a = %d)" % a1)
    bad = [j for j in range(490, 617) if ds[j - 1] != 0]
    ok(not bad, "base-14 digits 490..616 of the p=3 plus p=5 sum vanish: %s" % bad[:5])
    nz = [j for j in range(1, 486) if ds[j - 1] != 0]
    ok(len(nz) == 418, "418 nonzero digits among positions 1..485")
    ok(sum(1 for j in range(490, 617) if ds[j - 1] == 0) == 127, "127 zeros among positions 490..616")
    info("base-14 digits (enclosed) of (T_1+2T_2)^(3) + (T_1+2T_2)^(5): zero on (a,b) for J = [2,3),[18,25),[54,81),[486,625) (n <= 700); "
         "127 zeros in 490..616; %d nonzero digits among positions 1..485" % len(nz))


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
    # C-05: the pole argument covers DOUBLING blocks (K, K'] with K' >= 2K (Bertrand prime q in (K'/2, K'] is a unique multiple) -- not every consecutive block
    nblk, nres = 0, []
    for K in range(2, 61):
        for Kp in range(2 * K, 2 * K + 7):
            qs = [q for q in primes_upto(Kp) if 2 * q > Kp and q % 2 == 1 and q > K]
            ok(qs, "doubling block (%d,%d] has an odd prime in (K'/2, K'] and above K" % (K, Kp))
            qq = qs[-1]
            blk = sum((Fraction(1, n * 2 ** n) for n in range(K + 1, Kp + 1)), Fraction(0))
            ok(vfrac(blk, qq) == -1, "doubling ln 2 block (%d,%d]: simple pole at q=%d" % (K, Kp, qq))
            nblk += 1
    # blocks with K' < 2K can have no unique pole at all: single terms 1/(n 2^n) with n a power of 2 are dyadic (the scan for ln 2 on every block (K,K'])
    resets = []
    for K in range(0, 64):
        for Kp in range(K + 1, 65):
            blk = sum((Fraction(1, n * 2 ** n) for n in range(K + 1, Kp + 1)), Fraction(0))
            if bfree(blk.denominator, 2) == 1:
                resets.append((K, Kp))
    ok(all(Kp < 2 * K for (K, Kp) in resets if K >= 2), "every dyadic block (K,K'] of ln 2 with 2 <= K <= 63, K' <= 64 has K' < 2K (consistent with the doubling barrier)")
    ok((7, 8) in resets and (15, 16) in resets and (31, 32) in resets and (63, 64) in resets, "the single terms n = 8, 16, 32, 64 are dyadic resets of ln 2")
    pw = [(K, Kp) for (K, Kp) in resets if Kp == K + 1 and K >= 1]
    ok(pw == [(K, K + 1) for K in (1, 3, 7, 15, 31, 63)], "single-term dyadic resets (K,K+1] <=> K+1 a power of two: %s" % pw)
    info("doubling blocks (K,K'] with 2<=K<=60, 2K<=K'<=2K+6: %d exact checks of the unique pole -1 at an odd prime in (K'/2,K']; "
         "every dyadic block of ln 2 with 2<=K, K'<=64 has K'<2K; single-term resets (K,K+1] exactly at K+1 = 2^a: %s" % (nblk, pw))
    # BBP slot argument: block K < n <= 2K, denominators 8n+1, 8n+4, 8n+5, 8n+6 lie in [8K+9, 16K+6]; a prime q = 1 mod 4 in [8K+9, 16K+5] divides exactly one slot
    missing = []
    for K in range(1, 301):
        qs = [q for q in primes_upto(16 * K + 5) if q % 4 == 1 and q >= 8 * K + 9]
        if not qs:
            missing.append(K)
            continue
        for q in qs:
            hits = [(n, d) for n in range(K + 1, 2 * K + 1) for d in (8 * n + 1, 8 * n + 4, 8 * n + 5, 8 * n + 6) if d % q == 0]
            ok(len(hits) == 1 and hits[0][1] == q and hits[0][1] % 8 in (1, 5), "BBP block K=%d: prime q=%d = 1 mod 4 divides exactly one slot (itself, 8n+1 or 8n+5)" % (K, q))
    ok(all(vfrac(sum((Fraction(4, 8 * k + 1) - Fraction(2, 8 * k + 4) - Fraction(1, 8 * k + 5) - Fraction(1, 8 * k + 6)) * Fraction(1, 16 ** k)
                     for k in range(K + 1, 2 * K + 1)), min(q for q in primes_upto(16 * K + 5) if q % 4 == 1 and q >= 8 * K + 9)) == -1
           for K in range(5, 41) if K not in missing), "BBP block pole -1 at the least admissible prime, 5 <= K <= 40")
    info("BBP slot argument: for every K <= 300 outside %s the interval [8K+9,16K+5] contains a prime q = 1 (mod 4), which divides exactly one denominator slot "
         "(q itself); existence for all large K is the fixed-modulus prime number theorem (an External input)" % missing)
    # M-11: integer packet positions for sqrt 3, sqrt 5, phi: positions 4n+1, 4n+1, 4n+2 (b=2), exact prefix denominators, exact value sandwiches
    c3 = {4 * n + 1: Fraction(3 * central_binom(n)) for n in range(0, 61)}                   # sqrt 3 = sum 3 C(2n,n) 2^-(4n+1)
    c5 = {4 * n + 1: Fraction(5 * (-1) ** n * central_binom(n)) for n in range(0, 61)}        # sqrt 5 = sum 5 (-1)^n C(2n,n) 2^-(4n+1)
    cphi = {1: Fraction(1)}                                                                   # phi = 1/2 + sum 5 (-1)^n C(2n,n) 2^-(4n+2)
    for n in range(0, 61):
        cphi[4 * n + 2] = Fraction(5 * (-1) ** n * central_binom(n))
    for nm, cf in (("sqrt 3 at 4n+1", c3), ("sqrt 5 at 4n+1", c5), ("phi at 1 and 4n+2", cphi)):
        z = Fraction(0)
        for E in range(1, max(cf) + 1):
            if E in cf:
                z += cf[E] * Fraction(1, 2 ** E)
            ok(bfree(z.denominator, 2) == 1, "%s: every prefix has b-free denominator 1 (E=%d)" % (nm, E))
    for n in range(1, 61):
        S3 = sum((Fraction(3 * central_binom(k), 2 ** (4 * k + 1)) for k in range(0, n + 1)), Fraction(0))
        t3 = Fraction(3 * central_binom(n + 1), 2 ** (4 * n + 5))
        ok(S3 * S3 < 3 < (S3 + 2 * t3) ** 2, "sqrt 3 sandwich S_n < sqrt 3 < S_n + (4/3)t_{n+1} < S_n + 2 t_{n+1}, n=%d" % n)
        S5 = sum((Fraction(5 * (-1) ** k * central_binom(k), 2 ** (4 * k + 1)) for k in range(0, n + 1)), Fraction(0))
        S5n = S5 + Fraction(5 * (-1) ** (n + 1) * central_binom(n + 1), 2 ** (4 * n + 5))
        lo5, hi5 = min(S5, S5n), max(S5, S5n)
        ok(lo5 * lo5 < 5 < hi5 * hi5, "sqrt 5 between consecutive partial sums, n=%d" % n)
        Sphi = Fraction(1, 2) + sum((Fraction(5 * (-1) ** k * central_binom(k), 2 ** (4 * k + 2)) for k in range(0, n + 1)), Fraction(0))
        Sphin = Sphi + Fraction(5 * (-1) ** (n + 1) * central_binom(n + 1), 2 ** (4 * n + 6))
        lo_, hi_ = min(Sphi, Sphin), max(Sphi, Sphin)
        ok(lo_ * lo_ - lo_ - 1 < 0 < hi_ * hi_ - hi_ - 1, "phi between consecutive partial sums (x^2 - x - 1 changes sign), n=%d" % n)
    info("sqrt 3 = sum 3 C(2n,n) 2^-(4n+1), sqrt 5 = sum 5 (-1)^n C(2n,n) 2^-(4n+1), phi = 1/2 + sum 5 (-1)^n C(2n,n) 2^-(4n+2): integer coefficients at "
         "positions 4n+1, 4n+1, 4n+2; every prefix (E <= 242) has b-free denominator 1; exact value sandwiches n <= 60. SIGNED packets for sqrt 5 and phi: "
         "the nonnegative-coefficient compression theorem does not apply to them")
    # cube root of 2: coefficient (1/3)_n / n! = prod(3k-2)/(3^n n!) -- exponent of 3 is exactly -(n + v_3(n!)); other primes: nonnegative
    prodk = 1
    fct = 1
    for n in range(1, 70):
        prodk *= (3 * n - 2)
        fct *= n
        ok(val(prodk, 3) == 0, "prod (3k-2) is prime to 3, n=%d" % n)
        for q in primes_upto(70):
            if q != 3:
                ok(val(prodk, q) - val(fct, q) >= 0, "binom(-1/3,n) is integral at every prime q != 3, q=%d n=%d" % (q, n))
        ok(-(val(prodk, 3) - val(fct, 3) - n) == n + v3fact(n), "exact 3-adic pole of the n-th term of 2^(1/3) is n + v_3(n!), n=%d" % n)
    info("2^(1/3) = sum (1/3)_n/n! 2^-n: the n-th term is prod(3k-2)/(n! 6^n); at base 6 the coefficient 6^{E_n} prod(3k-2)/(n! 6^n), E_n = n + v_3(n!), is an integer "
         "(exact 3-adic pole n + v_3(n!); integrality at every other prime; n <= 69)")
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
        ok(n <= t <= n + 8, "(checked sample only) 0 < sqrt2 - S_n < 2^-t_n with n <= t_n <= n + 8 (n=%d)" % n)
        # asymptotic bracket: u = c_{n+1}/8^(n+1); u < sqrt2 - S_n < 2u (consecutive term ratio < 1/2) hence
        # 4^(t_n - n + 1) > 3(n+1)  and  4^(t_n - n - 2) < n+1, i.e. t_n = n + (1/2) log2 n + O(1)
        u = Fraction(central_binom(n + 1), 8 ** (n + 1))
        ok((Sn + u) ** 2 < 2 < (Sn + 2 * u) ** 2, "u < sqrt 2 - S_n < 2u, n=%d" % n)
        ok(4 ** (t - n + 1) > 3 * (n + 1) and 4 ** (t - n - 2) < n + 1, "t_n = n + (1/2) log2 n + O(1) bracket, n=%d" % n)
    info("error exponents t_n (0 < sqrt2 - S_n < 2^-t_n, maximal): %s" % {n: horizon[n] for n in (10, 50, 100, 150, 200)})
    for n in range(0, Nm + 1):
        Mn = M[n]
        ok(bitlen(Mn) == 3 * n + 1, "M_n has exactly 3n+1 binary digits (S_n in [1, sqrt 2)), n=%d" % n)
    for n in range(1, Nm):
        ok(central_binom(n + 1) * (n + 1) == 2 * (2 * n + 1) * central_binom(n), "c_{n+1} (n+1) = 2(2n+1) c_n, n=%d" % n)
        ok(central_binom(n + 1) < 4 * central_binom(n), "term ratio c_{n+1}/(8 c_n) < 1/2, n=%d" % n)
    info("exact: M_n has 3n+1 bits for n <= %d; c_{n+1}(n+1) = 2(2n+1)c_n so the consecutive term ratio is < 1/2; bracket 4^(t_n-n+1) > 3(n+1), 4^(t_n-n-2) < n+1 "
         "on the sample n = 10, 20, ..., 200: t_n = n + (1/2) log2 n + O(1)" % Nm)
    ratios = {n: Fraction(horizon[n], 3 * n + 1) for n in (50, 100, 150, 200)}
    ok(all(r < Fraction(2, 5) for r in ratios.values()), "logarithmic approximation efficiency < 2/5 in the sample")
    info("logarithmic approximation efficiency t_n/(3n+1) = %s (limit 1/3)" % {n: str(r) for n, r in ratios.items()})
    prev_nl, prev_interval = 0, None
    rows = []
    for l in range(1, 6):
        nl = 3 ** l
        Nl = sum(central_binom(n) * 8 ** (nl - n) for n in range(prev_nl + 1, nl + 1))
        El = 3 * nl
        interval = (El - bitlen(Nl) + 1, El)
        ov = 0 if prev_interval is None else max(0, prev_interval[1] - interval[0] + 1)
        rows.append((l, nl, bitlen(Nl), interval, ov))
        if prev_interval is None:
            ok(Nl == 196 and El - val(Nl, 2) == 7 and El == 9, "(0,3]: packet 196, last set bit 7, allocated endpoint 9")
        else:
            ok(interval[0] <= prev_interval[1], "allocated packet intervals overlap (group %d)" % l)
        prev_interval, prev_nl = interval, nl
    info("groups (0,3], (3,9], ..., (3^(l-1), 3^l]: (l, n_l, bitlen N_l, allocated interval, overlap with previous) = %s" % rows)
    # C-04: overflow is NOT universal: exhaustive check of every consecutive group (a, b'] with 0 <= a < b' <= 60:
    # footprint length = bitlen(N) with N = sum c_n 8^(b'-n), window length 3(b'-a)
    nonover = []
    cache = {}
    for a in range(0, 61):
        for bp in range(a + 1, 61):
            Nn = sum(central_binom(n) * 8 ** (bp - n) for n in range(a + 1, bp + 1))
            Lw = 3 * (bp - a)
            if bitlen(Nn) <= Lw:
                nonover.append((a, bp, bitlen(Nn), Lw))
            if a >= 2:
                ok(central_binom(a + 1) > 8 and Nn > 8 ** (bp - a) and bitlen(Nn) > Lw, "group (%d,%d]: c_{a+1} > 8 forces overflow" % (a, bp))
            if a == 1 and bp >= 3:
                ok(bitlen(Nn) > Lw, "group (1,%d] overflows" % bp)
    ok(sorted(x for x in nonover if x[0] >= 1) == [(1, 2, 3, 3)], "the only non-overflowing group with a >= 1 is (1,2] (bit length 3 = window length 3)")
    ok(all(x[0] == 0 and x[2] == x[3] - 1 for x in nonover if x[0] == 0), "every group (0,b'] has bit length 3b'-1 < 3b' (no overflow)")
    ok((0, 1, 2, 3) in nonover, "(0,1]: bit length 2 versus window length 3")
    info("overflow (bitlen N > window length) of consecutive groups (a,b'], 0<=a<b'<=60: fails for every group (0,b'] (bit length 3b'-1 < 3b') and for (1,2] (3 = 3); "
         "holds for all a >= 1 otherwise; for a >= 2 it is forced by c_{a+1} > 8; (1,b'] for b' >= 3 by 6*8^(k-1)+20*8^(k-2) > 8^k")
    P2 = 8000
    r = isqrt(2 * 4 ** P2)
    bits = [(r >> (P2 - j)) & 1 for j in range(1, P2 + 1)]
    for L in (1, 2, 3, 4, 5, 6):
        cnt = {}
        for i in range(0, P2 - L + 1):
            w = tuple(bits[i:i + L])
            cnt[w] = cnt.get(w, 0) + 1
        ok(len(cnt) == 2 ** L, "all %d-windows occur among the first %d bits of sqrt2" % (L, P2))
        info("L=%d: min count %d, max count %d (uniform %s; %d complete windows)   [finite measurement]" % (L, min(cnt.values()), max(cnt.values()), Fraction(P2 - L + 1, 2 ** L), P2 - L + 1))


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
    # M-12: Theorem 6.1 corrected.  Only the NEGATIVE parts of the odd-prime valuations are conserved: min(0, v_p(A_N)) = min(0, v_p(S_N)) for odd p;
    # nonnegative valuations can differ (example A_1 = 0, S_1 = 1/2)
    ok(groups[0][1] == [1] and groups[0][2] == Fraction(1, 2), "stage X=1 is the group {1} with sum 1/2")
    ok(sum((S for X, G, S in groups if max(G) <= 1), Fraction(0)) == Fraction(1, 2), "A_1 = S_1 - 1/2 = 0 (the group {1} closes at N=1)")
    ok(Fraction(1, 2) - Fraction(1, 2) == 0 and vfrac(Fraction(1, 2), 3) == 0, "v_3(S_1) = 0 while A_1 = 0 has valuation +infinity: nonnegative valuations disagree")
    ndiff = 0
    for N in range(1, 129):
        SN = sum((Fraction(1, n * 2 ** n) for n in range(1, N + 1)), Fraction(0))
        closed = sum((S for X, G, S in groups if max(G) <= N), Fraction(0))
        AN = SN - closed
        for pp in primes_upto(max(N, 3)):
            if pp % 2 == 1:
                if AN == 0:
                    vA = None
                else:
                    vA = vfrac(AN, pp)
                vS = vfrac(SN, pp)
                negA = 0 if (vA is None or vA >= 0) else vA
                negS = 0 if vS >= 0 else vS
                ok(negA == negS, "negative parts of v_p(A_N) and v_p(S_N) agree, p=%d N=%d" % (pp, N))
                if vA is None or vA != vS:
                    ndiff += 1
    ok(ndiff >= 1, "nonnegative valuations differ at least once (A_1 = 0)")
    info("conservation: negative parts of the odd-prime valuations of A_N and S_N agree for all N <= 128; (N,p) pairs with v_p(A_N) != v_p(S_N) (nonnegative range): %d" % ndiff)
    # min G_X = X/2 + 1 (stage X >= 4: earlier helpers are even and all smaller indices are taken)
    for X, G, S in groups:
        if X >= 4:
            ok(min(G) == X // 2 + 1, "min G_X = X/2 + 1, X=%d" % X)
            # e_X >= X^2 - O(X): A0 = unused-base sum, D its odd denominator, positive helper sum < 2^-X^2
            A0 = sum((Fraction(1, n * 2 ** n) for n in G if n <= X), Fraction(0))
            Hs = sum((Fraction(1, m * 2 ** m) for m in G if m > X * X), Fraction(0))
            ok(A0 + Hs == S and all(m > X * X for m in G if m > X), "G_X = unused base indices <= X plus helpers > X^2, X=%d" % X)
            ok(0 < Hs < Fraction(1, 2 ** (X * X)), "0 < helper sum < 2^-X^2, X=%d" % X)
            Dodd = bfree(A0.denominator, 2)
            ok(val(A0.denominator, 2) <= X + bitlen(X) - 1, "den(A0) has 2-part at most 2^(X + floor(log2 X)), X=%d" % X)
            e_X = S.denominator.bit_length() - 1
            ok(e_X + bitlen(Dodd) >= X * X, "e_X + log2(D) >= X^2: e_X >= X^2 - O(X), X=%d" % X)
            ok(e_X >= X * X - bitlen(Dodd), "e_X >= X^2 - bitlen(D_X), X=%d" % X)
    info("min G_X = X/2 + 1 for X = 4,...,128; e_X + bitlen(odd part of den(A0)) >= X^2 with positive helper sum < 2^-X^2 (the proof ingredients of e_X >= X^2 - O(X))")
    # open-group lower bound for the ORIGINAL stages: every power of two X in [sqrt N, N], X >= 4, has min G_X <= N < X^2 < max G_X
    for N in range(4, 129):
        cnt_open = sum(1 for X, G, S in groups if X >= 4 and min(G) <= N < max(G))
        cnt_pred = sum(1 for X, G, S in groups if X >= 4 and X <= N and X * X >= N)
        ok(cnt_open >= cnt_pred, "open groups at N=%d: at least the stages with sqrt N <= X <= N (%d)" % (N, cnt_pred))
        ok(cnt_pred >= bitlen(N) // 2 - 2 or N < 16, "stage count >= log2(N)/2 - 1 up to rounding, N=%d" % N)
    info("number of open groups at N is >= the number of powers of two X with 4 <= X, sqrt N <= X <= N, which is about (1/2) log2 N - 1 (exact count verified N <= 128)")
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
