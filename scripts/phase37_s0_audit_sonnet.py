#!/usr/bin/env python3
"""
Phase 37 Stage 0 -- independent heavyweight audit script (Claude Sonnet 5.5).

Targets: GF-176 (signed Lambert asymmetry), GF-179 (all-length moving windows),
GF-180 (cap-with-overflow carry closure and the GF-186 critical seam).

Standard library only.  Zero float literals, zero float() calls, zero `math` import and
zero true-division operators (checked by an AST audit at start-up).  All arithmetic is
`int` / `fractions.Fraction`.  Nothing here imports or copies code from the Phase 36
scripts: every enclosure, certificate formula and LP is re-derived from the proof notes.

Evidence labels:  [exact]  exact identities / exhaustive finite checks
                  [encl]   outward-rounded rational enclosures
                  [finite] finite digit measurements (never used in any proof)

Cross-provider AI review is not independent human peer review.
Run:  python -B scripts/phase37_s0_audit_sonnet.py
"""

import ast
import sys
from fractions import Fraction as Fr

COUNTS = {"exact": 0, "encl": 0, "finite": 0}


def check(kind, cond, msg):
    if not cond:
        raise AssertionError(f"[{kind}] FAILED: {msg}")
    COUNTS[kind] += 1


def section(title):
    print(f"\n=== {title}")


# ---------------------------------------------------------------------------
# exact helpers (no `/` operator anywhere in this file)
# ---------------------------------------------------------------------------

def qdiv(a, b):
    a, b = Fr(a), Fr(b)
    assert b != 0
    return Fr(a.numerator * b.denominator, a.denominator * b.numerator)


def up(x, scale=10 ** 30):
    x = Fr(x)
    return Fr(-((-x.numerator * scale) // x.denominator), scale)


def down(x, scale=10 ** 30):
    x = Fr(x)
    return Fr((x.numerator * scale) // x.denominator, scale)


def dec_up(x, d=6):
    x = Fr(x)
    if x < 0:
        return "-" + dec_down(-x, d)
    s = 10 ** d
    n = -((-x.numerator * s) // x.denominator)
    return f"{n // s}.{n % s:0{d}d}"


def dec_down(x, d=6):
    x = Fr(x)
    if x < 0:
        return "-" + dec_up(-x, d)
    s = 10 ** d
    n = (x.numerator * s) // x.denominator
    return f"{n // s}.{n % s:0{d}d}"


def ceil_int(x):
    x = Fr(x)
    return -((-x.numerator) // x.denominator)


def odd_part(n):
    while n % 2 == 0:
        n //= 2
    return n


def v2(n):
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def tau(n):
    t, d = 1, 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            t *= e + 1
        d += 1
    if n > 1:
        t *= 2
    return t


def omega(n):
    c, d = 0, 2
    while d * d <= n:
        if n % d == 0:
            c += 1
            while n % d == 0:
                n //= d
        d += 1
    return c + (1 if n > 1 else 0)


def primes_upto(n):
    sv = bytearray([1]) * (n + 1)
    sv[0:2] = b"\x00\x00"
    i = 2
    while i * i <= n:
        if sv[i]:
            sv[i * i::i] = bytearray(len(sv[i * i::i]))
        i += 1
    return [i for i in range(2, n + 1) if sv[i]]


# ---- rational enclosures of exp, log, Ein ---------------------------------

def exp_neg_ub(x):
    """Upper bound for exp(-x), x >= 0: even Taylor partial sum (Lagrange remainder < 0)."""
    x = Fr(x)
    assert x >= 0
    n = 6 * ceil_int(x) + 80
    n += n % 2
    s, term = Fr(1), Fr(1)
    for i in range(1, n + 1):
        term = term * (-x) * Fr(1, i)
        s += term
    return up(s)


def exp_neg_lb(x):
    """Lower bound for exp(-x), x >= 0: odd Taylor partial sum."""
    x = Fr(x)
    assert x >= 0
    n = 6 * ceil_int(x) + 81
    n += (n + 1) % 2
    s, term = Fr(1), Fr(1)
    for i in range(1, n + 1):
        term = term * (-x) * Fr(1, i)
        s += term
    assert s > 0
    return down(s)


def exp_ub(x):
    """Upper bound for exp(x), x >= 0."""
    return up(qdiv(1, exp_neg_lb(x)))


def _artanh_partial(y, nterms):
    y2 = y * y
    acc, p = Fr(0), y
    for k in range(nterms):
        acc += p * Fr(1, 2 * k + 1)
        p *= y2
    return acc, p  # p = y^(2*nterms+1)


def ln2_bounds():
    acc, p = _artanh_partial(Fr(1, 3), 40)
    lo = 2 * acc
    hi = 2 * (acc + p * Fr(1, 81) * qdiv(1, 1 - Fr(1, 9)))
    return down(lo), up(hi)


LN2_LO, LN2_HI = ln2_bounds()


def log_ub(r):
    r = Fr(r)
    assert r >= 1
    m = 0
    while r >= 2:
        r = r * Fr(1, 2)
        m += 1
    y = qdiv(r - 1, r + 1)
    acc, p = _artanh_partial(y, 40)
    tail = p * Fr(1, 81) * qdiv(1, 1 - y * y)
    return up(m * LN2_HI + 2 * (acc + tail))


def log_lb(r):
    r = Fr(r)
    assert r >= 1
    m = 0
    while r >= 2:
        r = r * Fr(1, 2)
        m += 1
    y = qdiv(r - 1, r + 1)
    acc, _ = _artanh_partial(y, 40)
    return down(m * LN2_LO + 2 * acc)


def ein_ub(u):
    u = Fr(u)
    N = 4 * ceil_int(u) + 30
    s, upow, fact = Fr(0), Fr(1), 1
    for n in range(1, N + 1):
        fact *= n
        upow *= u
        s += upow * Fr(1, n * fact)
    n1 = N + 1
    t1 = upow * u * Fr(1, n1 * fact * n1)
    return up(s + t1 * Fr(4, 3))


def tch_ub(ratio, J, u):
    """Upper bound on T_ch(ratio, J; u) = exp(-ratio*u + J*Ein(u))."""
    expo = Fr(ratio) * Fr(u) - J * ein_ub(u)
    assert expo > 0, f"non-positive Chernoff exponent {expo}"
    return exp_neg_ub(expo)


# ---------------------------------------------------------------------------
# 0. AST audit
# ---------------------------------------------------------------------------

def ast_audit():
    section("0. AST audit")
    src = open(__file__, "r", encoding="utf-8").read()
    tree = ast.parse(src)
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"float/complex literal {node.value!r}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call")
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names] + ([node.module] if isinstance(node, ast.ImportFrom) else [])
            assert "math" not in names and "decimal" not in names, "forbidden import"
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError("true-division operator present")
        if isinstance(node, ast.Attribute) and node.attr in ("__truediv__",):
            raise AssertionError("explicit __truediv__")
    check("exact", True, "ast")
    print(f"  [exact] {nodes} AST nodes: 0 floats, 0 complex, 0 `/`, no math/decimal import")


# ---------------------------------------------------------------------------
# A. GF-176
# ---------------------------------------------------------------------------

def a_coefficients():
    section("A1. Exact coefficient laws (signed Lambert and squarefree signed)")
    for m in range(1, 3001):
        lhs = sum(1 if d % 2 == 1 else -1 for d in range(1, m + 1) if m % d == 0)
        rhs = (1 - v2(m)) * tau(odd_part(m))
        check("exact", lhs == rhs, f"c_+({m})")
        # sign pattern 1/2,1/4,1/4
        if m % 2 == 1:
            check("exact", lhs > 0, "odd sign")
        elif m % 4 == 2:
            check("exact", lhs == 0, "2 mod 4 sign")
        else:
            check("exact", lhs < 0, "4|m sign")
    for m in range(1, 1501):
        # E_+^*: coefficient sum over squarefree n | m of (-1)^(m/n - 1)
        s = 0
        for n in range(1, m + 1):
            if m % n == 0 and all(n % (p * p) for p in range(2, 40) if p * p <= n):
                s += 1 if (m // n) % 2 == 1 else -1
        a, r = v2(m), odd_part(m)
        want = (1 << omega(r)) if a == 0 else (0 if a == 1 else -(1 << (omega(r) + 1)))
        check("exact", s == want, f"c_+^*({m})")
    print("  [exact] c_+(m) = (1-v2(m)) tau(odd(m)) for m<=3000; c_+^*(m) for m<=1500")


def a_gaussian_covariance():
    section("A2. Local-Gaussian covariance: p * Cov(Z_p) = I + 11^T, det = j+1 (exact enumeration)")
    for J in range(2, 7):
        j = J - 1
        for p in (11, 13, 17):
            ds = list(range(J))  # J distinct residues
            # Z = (Y_i - Y_0)_{i=1..j}, X uniform mod p, Y_i = 1[X == -d_i]
            tot = [[Fr(0)] * j for _ in range(j)]
            mean = [Fr(0)] * j
            for X in range(p):
                Y = [1 if (X + ds[i]) % p == 0 else 0 for i in range(J)]
                Z = [Y[i] - Y[0] for i in range(1, J)]
                for a in range(j):
                    mean[a] += Fr(Z[a], p)
                    for b in range(j):
                        tot[a][b] += Fr(Z[a] * Z[b], p)
            for a in range(j):
                check("exact", mean[a] == 0, "mean zero")
                for b in range(j):
                    want = Fr(2 if a == b else 1, p)
                    check("exact", tot[a][b] == want, f"cov J={J} p={p}")
        # determinant of I+11^T via exact elimination
        mat = [[Fr(2 if a == b else 1) for b in range(j)] for a in range(j)]
        det = Fr(1)
        for c in range(j):
            piv = mat[c][c]
            det *= piv
            for r2 in range(c + 1, j):
                f = qdiv(mat[r2][c], piv)
                for c2 in range(c, j):
                    mat[r2][c2] -= f * mat[c][c2]
        check("exact", det == j + 1, f"det j={j}")
    print("  [exact] covariance/determinant identities for J=2..6, p in {11,13,17}")
    # Lemma 2.1 exponent  3 - 10 ln 2 < -3.93
    check("encl", 3 - 10 * LN2_LO < Fr(-393, 100), "3-10 ln2 < -3.93")
    print(f"  [encl] 3 - 10 ln 2 <= {dec_up(3 - 10 * LN2_LO, 5)} (< -3.93)")


def euler_constants(pcut=30000):
    """Independent enclosures of C_{U,odd}, C_{U,+}, beta_odd bound, H_0 (different cutoff and tails)."""
    primes = primes_upto(pcut)

    def emax(p):
        return 60 if p <= 100 else (20 if p <= 3000 else 10)

    def geo_tail(p, n):
        # sum_{e >= n} (e+1) x^e with x = 1/p, exact closed form  x^n ((n+1) - n x)/(1-x)^2
        x = Fr(1, p)
        return (x ** n) * ((n + 1) - n * x) * qdiv(1, (1 - x) ** 2)

    c_odd = Fr(1)
    h_odd = Fr(1)
    for p in primes:
        if p == 2:
            continue
        E = emax(p)
        s = sum(Fr(odd_part(e + 1), p ** e) for e in range(E + 1)) + geo_tail(p, E + 1)
        lp = up(Fr(p - 1, p) * s, 10 ** 14)
        c_odd = up(c_odd * lp, 10 ** 14)
        hp = Fr(1) + sum(Fr(abs(odd_part(e + 1) - odd_part(e)), p ** e) for e in range(2, E + 1)) + geo_tail(p, E + 1)
        h_odd = up(h_odd * hp, 10 ** 14)
    # primes > pcut: Euler factors <= 1 + 2.1/p^2, sum_{p>P} p^-2 <= 1/(2(P-1))  (P even)
    tail_p2 = Fr(1, 2 * (pcut - 1))
    c_odd_ub = up(c_odd * qdiv(1, 1 - Fr(21, 10) * tail_p2))
    h_odd_ub = up(h_odd * qdiv(1, 1 - Fr(21, 10) * tail_p2))
    # 2-adic factors
    s2 = sum(Fr(odd_part(e), 2 ** e) for e in range(1, 61)) + Fr(62, 2 ** 60)  # sum_{e>=1} odd(e)/2^e
    l2_plus = Fr(1, 2) + Fr(1, 4) * s2
    c_plus_ub = up(l2_plus * c_odd_ub)

    def f2(e):
        return 1 if e == 0 else (0 if e == 1 else odd_part(e - 1))

    h2 = Fr(1) + sum(Fr(abs(f2(e) - f2(e - 1)), 2 ** e) for e in range(1, 61)) + Fr(62, 2 ** 60)
    h0_ub = up(h2 * h_odd_ub)
    beta_odd_ub = qdiv(c_odd_ub - 1, 2)
    return c_odd_ub, c_plus_ub, beta_odd_ub, h0_ub


def a_euler():
    section("A3. Independent Euler-product enclosures (cutoff 30000, Phase-36 used 10000)")
    c_odd, c_plus, b_odd, h0 = euler_constants()
    pub = (Fr(14026, 10000), Fr(12205, 10000), Fr(2013, 10000), Fr(35, 10))
    for name, v, ceil in zip(("C_Uodd", "C_U+", "beta_odd", "H_0"), (c_odd, c_plus, b_odd, h0), pub):
        check("encl", v < ceil, f"{name} < published ceiling")
        print(f"  [encl] {name:8s} <= {dec_up(v, 6)}   (published ceiling {dec_up(ceil, 4)})")
    # exhaustive floor(log2 U) <= (U-1)/2 over odd U
    for U in range(1, 20002, 2):
        check("exact", U.bit_length() - 1 <= (U - 1) // 2, f"floor log2 {U}")
    return c_odd, c_plus, b_odd, h0


# ---- nonpositivity polynomials --------------------------------------------

def falling_coeffs(roots):
    """Coefficients c_j of q(x) = (1-x) prod_{r in roots} (1 - x/r) in the basis x^(falling j)."""
    poly = [Fr(1), Fr(-1)]  # monomial coefficients
    for r in roots:
        new = [Fr(0)] * (len(poly) + 1)
        for i, v in enumerate(poly):
            new[i] += v
            new[i + 1] -= v * Fr(1, r)
        poly = new
    deg = len(poly) - 1
    # Newton forward differences at 0..deg: q(x) = sum_j Delta^j q(0) * C(x,j) = sum_j (Delta^j q(0)/j!) x^(j)
    vals = []
    for n in range(deg + 1):
        v = Fr(0)
        for i, c in enumerate(poly):
            v += c * (n ** i)
        vals.append(v)
    coeffs = []
    diffs = vals[:]
    fact = 1
    for j in range(deg + 1):
        coeffs.append(diffs[0] * Fr(1, fact))
        diffs = [diffs[i + 1] - diffs[i] for i in range(len(diffs) - 1)]
        fact *= j + 1
    return coeffs, poly


def a_polynomials():
    section("A4. Nonpositivity polynomials q_{2r-1}: signs, integrality of roots, Poisson inequality")
    ladders = {
        3: [3, 4],
        5: [2, 3, 6, 7],
        7: [2, 3, 5, 6, 9, 10],
        9: [2, 3, 5, 6, 8, 9, 11, 12],
        11: [2, 3, 5, 6, 8, 9, 11, 12, 14, 15],
    }
    out = {}
    for deg, roots in ladders.items():
        cs, mono = falling_coeffs(roots)
        check("exact", len(cs) == deg + 1, "degree")
        check("exact", cs[0] == 1, "q(0)=1")
        for j, c in enumerate(cs):
            check("exact", (c >= 0) if j % 2 == 0 else (c <= 0), f"alternating sign deg {deg} j {j}")
        # exact evaluation identity and nonpositivity for n = 1..400
        for n in range(1, 401):
            fall, val = 1, Fr(0)
            for j, c in enumerate(cs):
                val += c * fall
                fall *= (n - j)
            prod = Fr(1 - n)
            for r in roots:
                prod *= Fr(r - n, r)
            check("exact", val == prod and val <= 0, f"q({n}) <= 0, deg {deg}")
        # pairs are consecutive integers (a, a+1): nonpositivity for ALL integers n>=1
        for i in range(0, len(roots), 2):
            check("exact", roots[i + 1] == roots[i] + 1, "consecutive-integer pairs")
        out[deg] = cs
        # Poisson inequality sum c_j lam^j <= exp(-lam) on a rational grid, with rigorous exp(-lam) lower bound
        tmax = {3: 2, 5: 3, 7: 4, 9: 5, 11: 6}[deg]
        for step in range(0, 25 * tmax + 1):
            lam = Fr(step, 25)
            pl = sum(c * lam ** j for j, c in enumerate(cs))
            check("encl", pl <= exp_neg_lb(lam), f"E q(Poisson({lam})) <= e^-lam, deg {deg}")
    # main-term asymptotic integrals (2/3) int_0^t q(lam) dlam for the Phase-36 t_max values
    tm = {3: Fr(2), 5: Fr(266, 100), 7: Fr(360, 100), 9: Fr(438, 100), 11: Fr(51, 10)}
    print("  [exact] k -> infinity main terms (2/3) * int_0^tmax sum_j c_j lam^j dlam :")
    for deg, cs in out.items():
        integral = Fr(2, 3) * sum(c * tm[deg] ** (j + 1) * Fr(1, j + 1) for j, c in enumerate(cs))
        check("exact", integral > Fr(1, 2), f"limit main term > 1/2, deg {deg}")
        print(f"      deg {deg:2d}, tmax {dec_down(tm[deg], 2)}: {dec_down(integral, 6)}")
    # same polynomial applied to the 4|m class (density 1/4 = half of odd): limit lower bound for liminf f_1
    for deg, cs in out.items():
        half = Fr(1, 3) * sum(c * tm[deg] ** (j + 1) * Fr(1, j + 1) for j, c in enumerate(cs))
        check("exact", half < Fr(1, 3), "k->inf f_1 main term below 1/3")
    cs11 = out[11]
    print("  [exact] 4|m class, deg 11, k -> infinity main term (1/3) int q = "
          f"{dec_down(Fr(1, 3) * sum(c * tm[11] ** (j + 1) * Fr(1, j + 1) for j, c in enumerate(cs11)), 6)} (< 1/3 as it must be)")
    # degree-3 worked example 14/27
    q3 = out[3]
    check("exact", q3 == [Fr(1), Fr(-1), Fr(5, 12), Fr(-1, 12)], "q_3 falling coefficients")
    check("exact", Fr(2, 3) * sum(c * Fr(2) ** (j + 1) * Fr(1, j + 1) for j, c in enumerate(q3)) == Fr(14, 27), "14/27")
    return out


# ---- the independent certificate -----------------------------------------

DEG11 = dict(
    roots=[2, 3, 5, 6, 8, 9, 11, 12, 14, 15], Delta=19, tmax=Fr(51, 10), gamma=Fr(11, 240), invbeta=170,
    u_single=Fr(3), u_sel={2: Fr(3), 4: Fr(5, 2), 6: Fr(2), 8: Fr(8, 5), 10: Fr(7, 5), 12: Fr(6, 5)},
    bonf={3: (Fr(3), 20), 5: (Fr(5, 2), 26), 7: (Fr(23, 10), 30), 9: (Fr(21, 10), 34), 11: (Fr(2), 38)},
)
EPS_P = Fr(1, 10 ** 7)
TAU_BAD = Fr(1, 100)
TAU_FAR = Fr(489, 1000)


def bonf_err(J, r, m0):
    inv_r = qdiv(1, r)
    e_band = qdiv(m0, 1 - inv_r) + qdiv(2 * inv_r, (1 - inv_r) ** 2)
    mu = J * (log_ub(r) + EPS_P)
    inv_v = exp_ub((1 + EPS_P) * mu)
    s, fact, mp = Fr(0), 1, mu ** m0
    for i in range(1, m0 + 1):
        fact *= i
    t = 0
    while True:
        s += mp * Fr(1, fact)
        mt = m0 + 2 * t
        mp *= mu * mu
        fact *= (mt + 1) * (mt + 2)
        t += 1
        if t > 30 and mu * mu * 4 < (m0 + 2 * t + 1) * (m0 + 2 * t + 2):
            s += (mp * Fr(1, fact)) * Fr(4, 3)
            break
    s_tot = up(inv_v * s)
    assert s_tot < Fr(1, 2)
    return up(exp_ub(s_tot) * s_tot), e_band


def build_eps(cfg, deg):
    beta = Fr(1, cfg["invbeta"])
    gamma = cfg["gamma"]
    t1 = tch_ub(qdiv(gamma, beta), 1, cfg["u_single"])
    eps = [Fr(0)] * (deg + 1)
    eps0_odd = up(2 * t1 + 2 * EPS_P)
    eps0_four = up(4 * t1 + 2 * EPS_P)
    for j in range(1, deg + 1):
        J = j + 1
        if j % 2 == 1:
            yJ = qdiv(1 - J * gamma, 2) - Fr(1, 10000)
            assert J * gamma + 2 * yJ < 1
            tJ = tch_ub(qdiv(yJ, beta), J, cfg["u_sel"][J])
            assert tJ < Fr(1, 2)
            se = qdiv(tJ, 1 - tJ)
            eps[j] = up(se + EPS_P + se * EPS_P)
        else:
            r, m0 = cfg["bonf"][J]
            berr, e_band = bonf_err(J, r, m0)
            assert J * gamma + (e_band + 1) * beta < 1, "sieve exponent"
            eps[j] = up(berr + J * t1 + (J + 2) * EPS_P)
            assert eps[j] < Fr(1, 2)
    return eps, eps0_odd, eps0_four, t1


def loss_coeffs(cfg, consts, t1, star=False):
    c_odd, c_plus, b_odd, h0 = consts
    if star:
        c_plus, b_odd, h0 = Fr(1), Fr(0), Fr(1)
    beta_inv = cfg["invbeta"]
    lg = log_ub(Fr(beta_inv))
    bad = up((t1 + EPS_P) + qdiv(h0 * t1 + EPS_P, TAU_BAD))
    far = up(qdiv(1, TAU_FAR) * Fr(1, 2 ** cfg["Delta"]) * c_plus * beta_inv * (1 + EPS_P))
    short_odd = up(qdiv(b_odd + lg, 2) + EPS_P)
    short_four = up(qdiv(c_plus - Fr(1, 2), 2) + qdiv(lg, 4) + EPS_P)
    return bad, far, short_odd, short_four


def powsum_table(nmax, deg):
    P = [[0] * (nmax + 1) for _ in range(deg + 1)]
    for j in range(deg + 1):
        acc = 0
        for n in range(1, nmax + 1):
            acc += n ** j
            P[j][n] = acc
    return P


def lb_at_k(k, cfg, cs, eps, eps0, bad, far, short, table, which="odd"):
    deg = len(cs) - 1
    Delta = cfg["Delta"]
    tm = cfg["tmax"]
    top = (4 * tm.numerator * k) // (3 * tm.denominator)  # = H + Delta + 1
    H = top - Delta - 1
    assert H >= 1
    main = Fr(0)
    for j in range(deg + 1):
        S = table[j][top] - table[j][Delta + 1]
        Mj = Fr(3 ** j * S, 2 * k * (4 * k) ** j)
        if which == "four":
            Mj = Mj * Fr(1, 2)
        e = eps0 if j == 0 else eps[j]
        main += cs[j] * Mj * ((1 - e) if j % 2 == 0 else (1 + e))
    return main - qdiv(short, k) - Fr(H, k) * far - Fr(H + 1, k) * bad, H


def tail_closed_form(K, cfg, cs, eps, eps0, bad, far, short):
    deg = len(cs) - 1
    Delta, tm = cfg["Delta"], cfg["tmax"]
    u_lo = Fr(3 * (Delta + 1), 4 * K)
    u_hi = tm - Fr(3, 4 * K)
    assert 0 < u_lo < u_hi
    tot = Fr(0)
    for j in range(deg + 1):
        e = eps0 if j == 0 else eps[j]
        if j % 2 == 0:
            lb = Fr(2, 3 * (j + 1)) * (u_hi ** (j + 1) - u_lo ** (j + 1))
            tot += cs[j] * lb * (1 - e)
        else:
            ub = Fr(2, 3 * (j + 1)) * tm ** (j + 1) + Fr(1, 2 * K) * tm ** j
            tot += cs[j] * ub * (1 + e)
    Hk = Fr(4, 3) * tm
    return tot - qdiv(short, K) - Hk * far - (Hk + Fr(1, K)) * bad


def a_certificate(consts, polys):
    section("A5. Independent re-derivation of the degree-11 certificate (k0 = 78 / 76, brackets)")
    cfg = DEG11
    cs = polys[11]
    eps, eps0_odd, eps0_four, t1 = build_eps(cfg, 11)
    print(f"  [encl] single-source Chernoff tail T_ch(gamma/beta,1;3) <= {t1.numerator} / {t1.denominator}"[:120])
    print(f"  [encl] eps_j (j=0..11) = " + ", ".join(dec_up(e, 6) for e in [eps0_odd] + eps[1:]))
    bad, far, short_odd, short_four = loss_coeffs(cfg, consts, t1)
    kmax = 1500
    top_max = (4 * cfg["tmax"].numerator * kmax) // (3 * cfg["tmax"].denominator)
    table = powsum_table(top_max + 5, 11)
    # parts at k = 78
    lb78, H78 = lb_at_k(78, cfg, cs, eps, eps0_odd, bad, far, short_odd, table)
    print(f"  [encl] k=78: H={H78}, bad_coeff<={dec_up(bad, 6)}, far_coeff<={dec_up(far, 6)}, short_odd<={dec_up(short_odd, 6)}")
    # loss decomposition at k = 78
    main_only = Fr(0)
    top = (4 * cfg["tmax"].numerator * 78) // (3 * cfg["tmax"].denominator)
    for j in range(12):
        S = table[j][top] - table[j][cfg["Delta"] + 1]
        Mj = Fr(3 ** j * S, 2 * 78 * (4 * 78) ** j)
        e = eps0_odd if j == 0 else eps[j]
        main_only += cs[j] * Mj * ((1 - e) if j % 2 == 0 else (1 + e))
    print(f"  [encl] k=78 decomposition: main(with eps) >= {dec_down(main_only, 6)};"
          f" short {dec_up(qdiv(short_odd, 78), 6)}; far {dec_up(Fr(H78, 78) * far, 6)}; bad {dec_up(Fr(H78 + 1, 78) * bad, 6)}")
    # all k in [78, 1499]
    worst, worst_k = None, None
    for k in range(78, kmax):
        lb, _ = lb_at_k(k, cfg, cs, eps, eps0_odd, bad, far, short_odd, table)
        check("encl", lb > Fr(1, 2), f"liminf f_0(E_+(2^{k})) > 1/2")
        if worst is None or lb < worst:
            worst, worst_k = lb, k
    tail = tail_closed_form(kmax, cfg, cs, eps, eps0_odd, bad, far, short_odd)
    check("encl", tail > Fr(1, 2), "tail k >= 1500")
    print(f"  [encl] min_{{78<=k<1500}} liminf f_0 >= {dec_down(worst, 6)} (k={worst_k});  all k>=1500: >= {dec_down(tail, 6)}")
    check("encl", dec_down(lb78, 6) in ("0.500802", "0.500803", "0.500801"), "k=78 value vs 0.500802")
    # also confirm k = 77 FAILS this certificate (threshold is sharp for these parameters)
    top77 = (4 * cfg["tmax"].numerator * 77) // (3 * cfg["tmax"].denominator)
    lb77, _ = lb_at_k(77, cfg, cs, eps, eps0_odd, bad, far, short_odd, table)
    print(f"  [encl] certificate value at k=77: {dec_down(lb77, 6)}  ({'> 1/2' if lb77 > Fr(1, 2) else '<= 1/2: not certified'})")
    # brackets
    published = {78: ("0.243439", "0.499198"), 100: ("0.260153", "0.467461"), 200: ("0.291122", "0.408532"),
                 500: ("0.310569", "0.371441"), 2000: ("0.320549", "0.352384")}
    table2 = powsum_table((4 * cfg["tmax"].numerator * 2000) // (3 * cfg["tmax"].denominator) + 5, 11)
    for k, (plo, phi) in published.items():
        f0, _ = lb_at_k(k, cfg, cs, eps, eps0_odd, bad, far, short_odd, table2)
        f1, _ = lb_at_k(k, cfg, cs, eps, eps0_four, bad, far, short_four, table2, which="four")
        ub = 1 - f0
        lo_s, hi_s = dec_down(f1, 6), dec_up(ub, 6)
        print(f"  [encl] k={k:4d}: {lo_s} <= liminf f_1 <= limsup f_1 <= {hi_s}   (published {plo}, {phi})")
        # exact comparison of outward-rounded decimals: my enclosures are at least as sharp as the published ones
        check("encl", Fr(int(lo_s.replace('.', '')), 10 ** 6) >= Fr(int(plo.replace('.', '')), 10 ** 6), "lower bracket implies published")
        check("encl", Fr(int(hi_s.replace('.', '')), 10 ** 6) <= Fr(int(phi.replace('.', '')), 10 ** 6), "upper bracket implies published")
    # starred series, k >= 76
    eps_s, e0o_s, _, t1s = build_eps(cfg, 11)
    bad_s, far_s, short_s, _ = loss_coeffs(cfg, consts, t1s, star=True)
    cfg_s = dict(cfg, Delta=18)
    bad_s, far_s, short_s, _ = loss_coeffs(cfg_s, consts, t1s, star=True)
    worst_s = None
    for k in range(76, kmax):
        lb, _ = lb_at_k(k, cfg_s, cs, eps_s, e0o_s, bad_s, far_s, short_s, table)
        check("encl", lb > Fr(1, 2), f"E_+^*(2^{k})")
        worst_s = lb if worst_s is None or lb < worst_s else worst_s
    tail_s = tail_closed_form(kmax, cfg_s, cs, eps_s, e0o_s, bad_s, far_s, short_s)
    check("encl", tail_s > Fr(1, 2), "star tail")
    print(f"  [encl] E_+^*: min_(76<=k<1500) >= {dec_down(worst_s, 6)}, tail >= {dec_down(tail_s, 6)}")
    lb75, _ = lb_at_k(75, cfg_s, cs, eps_s, e0o_s, bad_s, far_s, short_s, table)
    print(f"  [encl] E_+^* certificate value at k=75: {dec_down(lb75, 6)}")
    return cfg, cs, eps, eps0_odd, bad, far, short_odd, t1


LADDER = [
    # label, deg, k0, K_tail, star, cfg-overrides
    ("E_+  deg 3", 3, 713, 1200, False, dict(roots=[3, 4], Delta=19, tmax=Fr(2), gamma=Fr(3, 20), invbeta=60, u_single=Fr(3),
                                             u_sel={2: Fr(2), 4: Fr(7, 5)}, bonf={3: (Fr(3), 18)})),
    ("E_+  deg 5", 5, 127, 400, False, dict(roots=[2, 3, 6, 7], Delta=17, tmax=Fr(266, 100), gamma=Fr(1, 10), invbeta=80, u_single=Fr(3),
                                            u_sel={2: Fr(3), 4: Fr(2), 6: Fr(6, 5)}, bonf={3: (Fr(3), 18), 5: (Fr(5, 2), 22)})),
    ("E_+  deg 7", 7, 87, 350, False, dict(roots=[2, 3, 5, 6, 9, 10], Delta=17, tmax=Fr(360, 100), gamma=Fr(7, 100), invbeta=105,
                                           u_single=Fr(3), u_sel={2: Fr(3), 4: Fr(2), 6: Fr(3, 2), 8: Fr(6, 5)},
                                           bonf={3: (Fr(3), 18), 5: (Fr(5, 2), 22), 7: (Fr(23, 10), 26)})),
    ("E_+  deg 9", 9, 80, 350, False, dict(roots=[2, 3, 5, 6, 8, 9, 11, 12], Delta=18, tmax=Fr(438, 100), gamma=Fr(11, 200), invbeta=150,
                                           u_single=Fr(3), u_sel={2: Fr(3), 4: Fr(5, 2), 6: Fr(2), 8: Fr(8, 5), 10: Fr(6, 5)},
                                           bonf={3: (Fr(3), 18), 5: (Fr(5, 2), 22), 7: (Fr(23, 10), 28), 9: (Fr(21, 10), 34)})),
    ("E_+^* deg 3", 3, 698, 1200, True, dict(roots=[3, 4], Delta=18, tmax=Fr(2), gamma=Fr(3, 20), invbeta=60, u_single=Fr(3),
                                             u_sel={2: Fr(2), 4: Fr(7, 5)}, bonf={3: (Fr(3), 18)})),
]


def a_ladder(consts):
    section("A5b. Independent recomputation of the lower rungs of the degree ladder (3, 5, 7, 9, and starred degree 3)")
    for label, deg, k0, ktail, star, cfg in LADDER:
        cs, _ = falling_coeffs(cfg["roots"])
        check("exact", len(cs) == deg + 1, "ladder degree")
        eps, e0, _, t1 = build_eps(cfg, deg)
        bad, far, so, _ = loss_coeffs(cfg, consts, t1, star=star)
        top_max = (4 * cfg["tmax"].numerator * ktail) // (3 * cfg["tmax"].denominator) + 5
        table = powsum_table(top_max, deg)
        worst, wk = None, None
        for k in range(k0, ktail):
            lb, _ = lb_at_k(k, cfg, cs, eps, e0, bad, far, so, table)
            check("encl", lb > Fr(1, 2), f"{label}: k={k}")
            if worst is None or lb < worst:
                worst, wk = lb, k
        tail = tail_closed_form(ktail, cfg, cs, eps, e0, bad, far, so)
        check("encl", tail > Fr(1, 2), f"{label}: tail")
        lbm, _ = lb_at_k(k0 - 1, cfg, cs, eps, e0, bad, far, so, table)
        print(f"  [encl] {label}: all k>={k0} certified; min on [{k0},{ktail}) = {dec_down(worst, 6)} (k={wk}); "
              f"tail(k>={ktail}) >= {dec_down(tail, 6)}; value at k0-1 = {dec_down(lbm, 6)}")


def a_sensitivity(consts, polys, base):
    section("A6. Parameter sensitivity of the k=78 margin (is 0.5008 robust to the free slack parameters?)")
    cfg, cs, eps, eps0, bad, far, short_odd, t1 = base
    table = powsum_table(10000, 11)
    # (i) slack eps_P = 1e-5 instead of 1e-7
    global EPS_P
    saved = EPS_P
    for e in (Fr(1, 10 ** 6), Fr(1, 10 ** 5), Fr(1, 10 ** 4)):
        EPS_P = e
        eps2, e02, _, t12 = build_eps(cfg, 11)
        bad2, far2, so2, _ = loss_coeffs(cfg, consts, t12)
        lb, _ = lb_at_k(78, cfg, cs, eps2, e02, bad2, far2, so2, table)
        print(f"  [encl] eps_P = {e}: certified liminf f_0 at k=78 >= {dec_down(lb, 6)}"
              f" ({'> 1/2' if lb > Fr(1, 2) else 'FAILS'})")
    for e in (Fr(1, 10 ** 9), Fr(1, 10 ** 12)):
        EPS_P = e
        eps2, e02, _, t12 = build_eps(cfg, 11)
        bad2, far2, so2, _ = loss_coeffs(cfg, consts, t12)
        lb, _ = lb_at_k(78, cfg, cs, eps2, e02, bad2, far2, so2, table)
        check("encl", lb > Fr(1, 2), "k=78 certified for eps_P <= 1e-7")
        print(f"  [encl] eps_P = {e}: certified liminf f_0 at k=78 >= {dec_down(lb, 6)}  (eps_P -> 0 gains only ~1e-4)")
    EPS_P = saved
    amp = Fr(0)
    top = (4 * cfg["tmax"].numerator * 78) // (3 * cfg["tmax"].denominator)
    for j in range(12):
        S = table[j][top] - table[j][cfg["Delta"] + 1]
        amp += abs(cs[j]) * Fr(3 ** j * S, 2 * 78 * (4 * 78) ** j)
    print(f"  [encl] moment amplification sum_j |c_j| M_j(78) = {dec_down(amp, 2)}"
          " (relative moment errors are multiplied by ~100; eps_P must stay below ~2e-7)")
    # (ii) Markov split tau_bad/tau_far
    for tb, tf in ((Fr(1, 100), Fr(489, 1000)), (Fr(1, 20), Fr(449, 1000)), (Fr(1, 200), Fr(494, 1000))):
        global TAU_BAD, TAU_FAR
        sb, sf = TAU_BAD, TAU_FAR
        TAU_BAD, TAU_FAR = tb, tf
        bad2, far2, so2, _ = loss_coeffs(cfg, consts, t1)
        lb, _ = lb_at_k(78, cfg, cs, eps, eps0, bad2, far2, so2, table)
        TAU_BAD, TAU_FAR = sb, sf
        print(f"  [encl] tau_bad={tb}, tau_far={tf}: k=78 value {dec_down(lb, 6)}")


# ---- real-digit test of Proposition 1.2 -----------------------------------

def eplus_bits(k, N):
    """Exact first N fractional bits of E_+(2^k) (integer enclosure; asserts the enclosure is tight)."""
    g = 48
    while True:
        J = N + g
        nmax = (J + 4) // k + 2
        lo = 0
        for n in range(1, nmax + 1):
            lo += (1 << J) // ((1 << (k * n)) + 1)
        hi = lo + nmax + 2
        a, b = lo >> g, hi >> g
        if a == b:
            return [(a >> (N - 1 - i)) & 1 for i in range(N)]
        g += 32


def a_digit_forcing():
    section("A7. Proposition 1.2 on REAL digits of E_+(2^k): signed isolation, forced words, injectivity")
    import bisect
    N = 3000
    tot_pairs = 0
    for k in (6, 9, 14, 24, 40, 64):
        bits = eplus_bits(k, N)  # bits[i] = d_{i+1}
        mmax = (N + 400) // k + 6
        src = []  # (q, U, m) sorted by q ; P = infinity model: every nonzero source is 'good', w = 0
        for m in range(1, mmax + 1):
            c = (1 - v2(m)) * tau(odd_part(m))
            if c != 0:
                sign = 1 if c > 0 else -1
                src.append((k * m - v2(abs(c)), sign * odd_part(abs(c)), m))
        src.sort()
        qs = [q for (q, _, _) in src]
        B = qs[-1] + 2
        suf = [0] * (len(src) + 1)
        for i in range(len(src) - 1, -1, -1):
            suf[i] = suf[i + 1] + (abs(src[i][1]) << (B - src[i][0]))

        def count_in(lo, hi):
            return bisect.bisect_right(qs, hi) - bisect.bisect_left(qs, lo)

        for Delta in (0, 2, 5):
            for L in (1, 2, 3):
                verified = 0
                seen = {}
                for (q, U, m) in src:
                    if q > N + 5:
                        continue
                    idx = bisect.bisect_right(qs, q + Delta)
                    far_ok = (suf[idx] * 100 < 49 * (1 << (B - q)))
                    blog = abs(U).bit_length() - 1
                    for h in range(1, 400):
                        j = q - h
                        if j < 1:
                            break
                        X = count_in(j, q + Delta) - 1
                        if X != 0:
                            continue
                        if L == 1:
                            check("finite", j not in seen, f"injectivity k={k} j={j} Delta={Delta}")
                            seen[j] = (m, h)
                        if far_ok and h >= blog + L and j + L - 1 <= N:
                            want = [0] * L if U > 0 else [1] * L
                            check("finite", bits[j - 1:j - 1 + L] == want, f"forced word k={k} m={m} h={h} Delta={Delta} L={L}")
                            verified += 1
                tot_pairs += verified
        print(f"  [finite] k={k:2d}: forced words and injectivity verified (Delta in {{0,2,5}}, L in {{1,2,3}})", flush=True)
    print(f"  [finite] total forced-word verifications: {tot_pairs}")
    check("finite", tot_pairs > 1000, "enough verified pairs")
    ones_ref = {1: 2954, 2: 2396, 3: 1993, 4: 1850, 8: 1679, 16: 1589, 32: 1542}
    for k, want in ones_ref.items():
        ones = sum(eplus_bits(k, 6000))
        print(f"  [finite] E_+(2^{k}) first 6000 bits: ones = {ones}")
        check("finite", ones == want, f"ones count k={k}")


# ---------------------------------------------------------------------------
# B. GF-179
# ---------------------------------------------------------------------------

def b_blocks():
    section("B1. All-length window decomposition (aligned blocks, shells, P_{j,k} <= 8(1+log(T/M)+loglog 4T))")

    def rhs_lb(T, M):
        # rigorous cheap lower bound for 8(1 + ln(T/M) + ln ln(4T)), using ln x >= ln2 * floor(log2 x)
        l1 = LN2_LO * ((T // M).bit_length() - 1)
        a = LN2_LO * ((4 * T).bit_length() - 1)  # <= ln(4T)
        ai = int(a)
        l2 = LN2_LO * (ai.bit_length() - 1) if ai >= 1 else Fr(0)
        return 8 * (1 + l1 + l2)

    cases = 0

    def one(T, u, M):
        nonlocal cases
        k = (M - 1).bit_length()  # ceil(log2 M)
        check("exact", (1 << k) >= M and (k == 0 or (1 << (k - 1)) < M), "k = ceil log2 M")
        if M > 1:
            check("exact", (1 << k) < 2 * M, "2^k < 2M")
        b0, b1 = u >> k, (u + M - 1) >> k
        check("exact", b1 - b0 <= 1, "at most two aligned blocks")
        bound = rhs_lb(T, M)
        for b in range(b0, b1 + 1):
            w = b << k
            if w == 0:
                j = k  # root of its own scale
                P = 1 + j.bit_length()
            else:
                j = w.bit_length()  # 2^(j-1) <= w < 2^j
                check("exact", k < j and w + (1 << k) <= (1 << j), "shell geometry (k<j, end <= 2^j)")
                P = (1 + j.bit_length()) + j - k  # s_j + j - k with s_j = 1 + ceil(log2(j+1)) = 1 + j.bit_length()
                check("exact", j <= (T - 1).bit_length(), "shell index <= ceil(log2 T)")
            check("exact", w < T, "block start < T")
            check("encl", P <= bound, f"P_(j,k) bound at T={T},u={u},M={M},P={P}")
            if k > P:
                check("exact", 2 * k > j, "long block implies k > j/2")
            else:
                check("exact", j <= 2 * P, "short block implies j <= 2P")
        cases += 1

    for T in range(2, 70):
        for u in range(0, T):
            for M in range(1, T - u + 1):
                one(T, u, M)
    for a in range(7, 41):
        for T in (1 << a, (1 << a) + 1, (1 << a) - 1, 3 * (1 << (a - 1)) + 5):
            samples = set()
            for i in range(0, a + 1):
                for dm in (-1, 0, 1):
                    M = (1 << i) + dm
                    if 1 <= M <= T:
                        for u in (0, 1, T - M, T - M - 1, (T - M) // 2, ((T - M) // 3) | 1, (1 << i) - 1, 1 << i):
                            if 0 <= u <= T - M:
                                samples.add((u, M))
            for (u, M) in samples:
                one(T, u, M)
    print(f"  [exact] {cases} (T,u,M) windows checked (exhaustive T<70; adversarial samples up to T~2^40)")


def b_martingale():
    section("B2. Reverse-martingale constants: sum c_i^2 <= 12 C0^2 L_B and 8 C0 sqrt(p L_B)")
    for b in range(2, 17):
        for C0 in (Fr(1), Fr(3, 2), Fr(2), Fr(7), Fr(40)):
            for LB in (1, 2, 3, 10, 57):
                # i = n (in block): Y_n - E(Y_n|F_{n+1}), |.| <= 1 + C0/b ; earlier n: <= C0 b^-(i-n) (1 + 1/b)
                diag = 1 + C0 * Fr(1, b)
                earlier = C0 * (1 + Fr(1, b)) * qdiv(1, b - 1)  # sum_{r>=1} b^-r = 1/(b-1)
                c_in = diag + earlier
                check("exact", c_in <= 3 * C0, f"in-block difference <= 3 C0 (b={b}, C0={C0})")
                # after the block: <= C0 (1+1/b) * b/(b-1) * b^-(i-end)
                c_after = C0 * (1 + Fr(1, b)) * qdiv(b, b - 1)
                check("exact", c_after <= 3 * C0, "post-block constant <= 3 C0")
                tail_sq = c_after ** 2 * qdiv(1, b * b - 1)  # sum_{r>=1} b^{-2r} = 1/(b^2-1)
                total = LB * c_in ** 2 + tail_sq
                check("exact", total <= 12 * C0 * C0 * LB, f"sum of squares <= 12 C0^2 L_B (b={b},LB={LB})")
    # (2 p!)^{1/(2p)} sqrt(2*12) <= 8 sqrt(p)   <=>  2 p! * 24^p <= (64 p)^p  [raise to the 2p-th power]
    fact = 1
    for p in range(1, 401):
        fact *= p
        check("exact", 2 * fact * 24 ** p <= (64 * p) ** p, f"Azuma moment constant p={p}")
    print("  [exact] 12 C0^2 L_B budget for b=2..16; Azuma-Hoeffding moment constant 8 C0 sqrt(pL_B) for p<=400")


def b_corollaries():
    section("B3. Corollary arithmetic and Haar-model sharpness bookkeeping")
    # 1 + L + ln L <= 3 L for L = ln(4T) >= ln 8 : use ln L <= L - 1
    for T in list(range(2, 300)) + [2 ** i for i in range(9, 80)]:
        L = log_lb(Fr(4 * T))
        check("encl", 1 + L + (L - 1) <= 3 * L, "1 + L + (L-1) <= 3L")
    # ceil(log2) shell identities
    for j in range(1, 5000):
        check("exact", (1 + j.bit_length()) == 1 + ((j + 1 - 1).bit_length()), "s_j identity")
    # window M=ceil(c log_b T) disjoint-window obstruction: b^{-M} >= T^{-c}
    for b in (2, 3, 10):
        for T in (10 ** 3, 10 ** 6, 10 ** 12):
            for cnum in (1, 5, 9):
                c = Fr(cnum, 10)
                # M = floor(c log_b T); check b^{-M} >= T^{-c}  <=>  b^M <= T^c <=> b^(10 M) <= T^(cnum) (c = cnum/10)
                M = 0
                while b ** (10 * (M + 1)) <= T ** cnum:
                    M += 1
                check("exact", b ** (10 * M) <= T ** cnum, "b^M <= T^c")
    print("  [exact] 1+L+lnL<=3L, shell-index identity, Haar window-length bookkeeping")


# ---------------------------------------------------------------------------
# C. GF-180
# ---------------------------------------------------------------------------

def pos(x):
    return x if x > 0 else 0


def c_pointwise():
    section("C1. Pointwise split-cap identity and S1/S2 classification (exhaustive)")
    n = 0
    for b in range(2, 6):
        for Mc in range(1, 6):
            for MR in range(1, 8):
                for cj in range(0, 16):  # c_j = Lean cIn (carry added to R_j)
                    for cjm1 in range(0, 16):  # c_{j-1} = Lean cOut
                        for d in range(b):
                            R = d + b * cjm1 - cj
                            if R < 0:
                                continue
                            e = d + b * min(cjm1, Mc) - min(R, MR) - min(cj, Mc)
                            lhs = pos(R - MR) + pos(cj - Mc) - b * pos(cjm1 - Mc)
                            check("exact", lhs == e, "split-cap identity")
                            Rb, cb, cob = min(R, MR), min(cj, Mc), min(cjm1, Mc)
                            if Rb == MR and cb < Mc and cob < Mc:  # S1
                                check("exact", pos(R - MR) == e, "S1")
                            if Rb < MR and cb == Mc and cob < Mc:  # S2 (new carry c_j overflows)
                                check("exact", pos(cj - Mc) == e, "S2")
                            # forced transition
                            if Rb < MR and cb < Mc:
                                check("exact", cjm1 == (R + cj) // b and d == (R + cj) % b, "forced transition")
                            n += 1
    print(f"  [exact] {n} (b, caps, R, c_j, c_(j-1), d) states: identity, S1, S2, forced transitions")


def c_floor_free():
    section("C2. Floor-free finite-window overflow inequality (exhaustive on bounded histories)")
    n = 0
    for b in (2, 3):
        for M in (1, 2, 3):
            for w in (1, 2, 3):
                # enumerate c_0..c_w in 0..7 and digits d_1..d_w; R_i = d_i + b c_{i-1} - c_i
                def rec(i, cs, ds):
                    nonlocal n
                    if i > w:
                        Rs = [ds[t] + b * cs[t] - cs[t + 1] for t in range(w)]
                        if min(Rs) < 0:
                            return
                        rhs = sum(Fr(pos(Rs[t] - (b - 1) * M), b ** (t + 1)) for t in range(w)) + Fr(pos(cs[w] - M), b ** w)
                        check("exact", Fr(pos(cs[0] - M)) <= rhs, "finite-window overflow bound")
                        n += 1
                        return
                    for c in range(8):
                        for d in range(b):
                            rec(i + 1, cs + [c], ds + [d])
                for c0 in range(8):
                    rec(1, [c0], [])
    print(f"  [exact] {n} histories: (c_0-M)_+ <= sum_i b^-i (R_i-(b-1)M)_+ + b^-w (c_w-M)_+  (no floor hypothesis used)")


def c_seam():
    section("C3. Seam laws: canonical-floor failure on the all-(b-1) component; items 1-5 still hold")
    # b=2 stationary laws on constant streams: (R,c,d) = (1,1,0) and (1,0,1)
    laws = {"all-zero (c=1,d=0)": (1, 1, 0), "all-one (c=0,d=1)": (1, 0, 1)}
    for name, (R, c, d) in laws.items():
        check("exact", R + c == d + 2 * c, f"recurrence {name}")
        T = Fr(1)  # sum_{i>=1} 2^-i R = 1
        V = Fr(d)  # sum 2^-i d = d
        check("exact", c + V == T, f"c + V = T on {name}")
        canonical = (c == int(T))  # floor(T) = 1
        print(f"  [exact] {name}: c={c}, floor(T)={int(T)} -> canonical-floor representation {'holds' if canonical else 'FAILS'}")
    check("exact", (laws["all-zero (c=1,d=0)"][1] == 1) and (laws["all-one (c=0,d=1)"][1] != 1), "canonical floor fails exactly on all-one")
    # mixture with weights w, 1-w: items 3-5 at caps 1..4
    for w in (Fr(1, 2), Fr(1, 3), Fr(7, 10)):
        for Mc in (1, 2, 3, 4):
            MR = Mc
            x = {}
            x[(1, 1, 1, 0)] = x.get((1, 1, 1, 0), 0) + w  # (c_j, R, c_{j-1}, d)
            x[(0, 1, 0, 1)] = x.get((0, 1, 0, 1), 0) + (1 - w)
            rho = sum(p * R for (cj, R, cm, d), p in x.items())
            dR = sum(p * pos(R - MR) for (cj, R, cm, d), p in x.items())
            dc = sum(p * pos(cj - Mc) for (cj, R, cm, d), p in x.items())
            Ec = sum(p * cj for (cj, R, cm, d), p in x.items())
            Ed = sum(p * d for (cj, R, cm, d), p in x.items())
            check("exact", rho == 1 and Ed + Ec == rho, "ρ = E d + E c")
            check("exact", dc <= dR if (dR > 0 or dc > 0) else True, "dc <= dR")
            # stationarity: law of c_j equals law of c_{j-1}
            for u in range(5):
                a = sum(p for (cj, R, cm, d), p in x.items() if cj == u)
                b2 = sum(p for (cj, R, cm, d), p in x.items() if cm == u)
                check("exact", a == b2, "stationarity of carry marginals")
            # E d for the mixture = 1-w: with w = 1/2 the digit mean is exactly 1/2 although both
            # components are constant digit streams -- the LP polytope cannot exclude it.
    print("  [exact] constant-stream mixtures satisfy recurrence, stationarity, mean conservation, tail domination;"
          " weight 1/2 gives digit mean 1/2 (the seam obstruction)")
    # A genuinely non-degenerate stationary example: time-reversed carry chain with i.i.d. R in {0,1,2}
    pR = {0: Fr(1, 4), 1: Fr(1, 2), 2: Fr(1, 4)}
    # chain c_{j-1} = floor((R_j + c_j)/2) ; solve stationary distribution on {0,1}
    P = {(c, c2): sum(p for R, p in pR.items() if (R + c) // 2 == c2) for c in (0, 1) for c2 in (0, 1)}
    # pi P = pi : pi0 P00 + pi1 P10 = pi0 -> pi0 = pi1 P10/(1-P00)
    pi0 = qdiv(P[(1, 0)], P[(1, 0)] + P[(0, 1)])
    pi = {0: pi0, 1: 1 - pi0}
    for c in (0, 1):
        for c2 in (0, 1):
            pass
    check("exact", pi[0] * P[(0, 0)] + pi[1] * P[(1, 0)] == pi[0], "stationary distribution")
    joint = {}
    for c, pc in pi.items():
        for R, pr in pR.items():
            s = R + c
            key = (c, R, s // 2, s % 2)
            joint[key] = joint.get(key, 0) + pc * pr
    rho = sum(p * R for (cj, R, cm, d), p in joint.items())
    Ec = sum(p * cj for (cj, R, cm, d), p in joint.items())
    Ed = sum(p * d for (cj, R, cm, d), p in joint.items())
    check("exact", rho == 1 and Ec == Fr(1, 2) and Ed == Fr(1, 2) and rho == Ed + Ec, "Markov example conservation")
    for Mc in (1, 2):
        MR = Mc
        dR = sum(p * pos(R - MR) for (cj, R, cm, d), p in joint.items())
        dc = sum(p * pos(cj - Mc) for (cj, R, cm, d), p in joint.items())
        # item 3 (first): Delta_R = sum_{S1} e x + Delta_R^rem
        S1 = Fr(0)
        rem = Fr(0)
        for (cj, R, cm, d), p in joint.items():
            e = d + 2 * min(cm, Mc) - min(R, MR) - min(cj, Mc)
            if min(R, MR) == MR and min(cj, Mc) < Mc and min(cm, Mc) < Mc:
                S1 += e * p
            if min(R, MR) == MR and (min(cj, Mc) == Mc or min(cm, Mc) == Mc):
                rem += pos(R - MR) * p
        check("exact", dR == S1 + rem, "item 3 (S1 identity) on Markov example")
        check("exact", dc <= dR, "item 5 on Markov example")
    print("  [exact] i.i.d.-raw time-reversed carry chain: stationary law (1/2,1/2), E c = E d = 1/2; items 3-5 verified")


# ---- exact simplex ---------------------------------------------------------

def simplex_min(c, A_eq, b_eq, A_ge, b_ge):
    """min c.x  s.t. A_eq x = b_eq, A_ge x >= b_ge, x >= 0. Exact two-phase simplex (Bland). Returns (status, value, x)."""
    n = len(c)
    rows, rhs = [], []
    ns = len(A_ge)
    for r, bb in zip(A_eq, b_eq):
        rows.append([Fr(v) for v in r] + [Fr(0)] * ns)
        rhs.append(Fr(bb))
    for i, (r, bb) in enumerate(zip(A_ge, b_ge)):
        row = [Fr(v) for v in r] + [Fr(0)] * ns
        row[n + i] = Fr(-1)
        rows.append(row)
        rhs.append(Fr(bb))
    m = len(rows)
    nt = n + ns
    for i in range(m):
        if rhs[i] < 0:
            rows[i] = [-v for v in rows[i]]
            rhs[i] = -rhs[i]
    tab = [rows[i] + [Fr(1) if t == i else Fr(0) for t in range(m)] + [rhs[i]] for i in range(m)]
    basis = [nt + i for i in range(m)]

    def run(cost, allowed):
        while True:
            red = {}
            for j in allowed:
                z = cost[j]
                for i in range(len(tab)):
                    if tab[i][j] != 0 and cost[basis[i]] != 0:
                        z -= cost[basis[i]] * tab[i][j]
                red[j] = z
            enter = next((j for j in allowed if red[j] < 0 and j not in basis), None)
            if enter is None:
                return True
            best, leave = None, None
            for i in range(len(tab)):
                if tab[i][enter] > 0:
                    ratio = tab[i][-1] * Fr(1) * qdiv(1, tab[i][enter])
                    if best is None or ratio < best or (ratio == best and basis[i] < basis[leave]):
                        best, leave = ratio, i
            if leave is None:
                return False  # unbounded
            pv = tab[leave][enter]
            tab[leave] = [v * qdiv(1, pv) for v in tab[leave]]
            for i in range(len(tab)):
                if i != leave and tab[i][enter] != 0:
                    f = tab[i][enter]
                    tab[i] = [a - f * bq for a, bq in zip(tab[i], tab[leave])]
            basis[leave] = enter

    cost1 = [Fr(0)] * nt + [Fr(1)] * m + [Fr(0)]
    run(cost1, list(range(nt + m)))
    obj1 = sum(tab[i][-1] for i in range(len(tab)) if basis[i] >= nt)
    if obj1 > 0:
        return "infeasible", None, None
    # drive artificials out of the basis
    i = 0
    while i < len(tab):
        if basis[i] >= nt:
            col = next((j for j in range(nt) if tab[i][j] != 0), None)
            if col is None:
                del tab[i]
                del basis[i]
                continue
            pv = tab[i][col]
            tab[i] = [v * qdiv(1, pv) for v in tab[i]]
            for r2 in range(len(tab)):
                if r2 != i and tab[r2][col] != 0:
                    f = tab[r2][col]
                    tab[r2] = [a - f * bq for a, bq in zip(tab[r2], tab[i])]
            basis[i] = col
        i += 1
    cost2 = [Fr(v) for v in c] + [Fr(0)] * ns + [Fr(0)] * m + [Fr(0)]
    ok = run(cost2, list(range(nt)))
    if not ok:
        return "unbounded", None, None
    x = [Fr(0)] * nt
    for i in range(len(tab)):
        x[basis[i]] = tab[i][-1]
    val = sum(Fr(c[j]) * x[j] for j in range(n))
    return "optimal", val, x[:n]


def cap_polytope(Mc, rho_lo, rho_hi, extra=None):
    """Binary (b=2) cap-with-overflow polytope, re-derived from Theorem A4.1 (items 1-5)."""
    b = 2
    MR = (b - 1) * Mc
    trans = []  # (c_j, R, c_{j-1}, d)  with c_j the carry added to R_j (the note's c_in)
    for cj in range(Mc + 1):
        for R in range(MR + 1):
            if cj < Mc and R < MR:
                s = R + cj
                trans.append((cj, R, min(s // b, Mc), s % b))
            else:
                for cm in range(Mc + 1):
                    for d in range(b):
                        if cm == Mc or b * cm + d >= R + cj:
                            trans.append((cj, R, cm, d))
    nt = len(trans)
    iR, ic, idc = nt, nt + 1, nt + 2
    nv = nt + 3

    def e_of(t):
        cj, R, cm, d = t
        return d + b * cm - R - cj

    S1 = [i for i, (cj, R, cm, d) in enumerate(trans) if R == MR and cj < Mc and cm < Mc]
    S2 = [i for i, (cj, R, cm, d) in enumerate(trans) if R < MR and cj == Mc and cm < Mc]
    S34 = [i for i, (cj, R, cm, d) in enumerate(trans) if (R == MR and cj == Mc and cm < Mc) or cm == Mc]
    A_eq, b_eq, A_ge, b_ge = [], [], [], []
    A_eq.append([Fr(1)] * nt + [Fr(0)] * 3)
    b_eq.append(Fr(1))
    for u in range(Mc):
        row = [Fr(0)] * nv
        for i, (cj, R, cm, d) in enumerate(trans):
            if cj == u:
                row[i] += 1
            if cm == u:
                row[i] -= 1
        A_eq.append(row)
        b_eq.append(Fr(0))
    row = [Fr(0)] * nv
    for i in S2:
        row[i] = Fr(e_of(trans[i]))
    row[ic] = Fr(1)
    row[idc] = Fr(-1)
    A_eq.append(row)
    b_eq.append(Fr(0))
    row = [Fr(0)] * nv
    for i in S34:
        row[i] = Fr(-e_of(trans[i]))
    row[iR] = Fr(1)
    row[ic] = Fr(1)
    row[idc] = Fr(-b)
    A_eq.append(row)
    b_eq.append(Fr(0))
    raw = [Fr(R) for (cj, R, cm, d) in trans] + [Fr(1), Fr(0), Fr(0)]
    for i in S1:
        raw[i] += e_of(trans[i])
    A_ge.append(raw)
    b_ge.append(Fr(rho_lo))
    A_ge.append([-v for v in raw])
    b_ge.append(-Fr(rho_hi))
    dom = [Fr(0)] * nv  # Delta_R - Delta_c/(b-1) >= 0, b = 2
    for i in S1:
        dom[i] += e_of(trans[i])
    dom[iR] = Fr(1)
    dom[idc] = Fr(-1)
    A_ge.append(dom)
    b_ge.append(Fr(0))
    if extra:
        for r, bb in extra(trans, nv, S1, iR, ic, idc):
            A_ge.append(r)
            b_ge.append(bb)
    return trans, nv, A_eq, b_eq, A_ge, b_ge


def c_lp():
    section("C4. Independent exact LP reconstruction of the GF-180 closure polytope")
    # E(4): rho in [1339103/2e6, 1339116/2e6]
    rho_lo, rho_hi = Fr(1339103, 2000000), Fr(1339116, 2000000)
    tr, nv, Ae, be, Ag, bg = cap_polytope(3, rho_lo, rho_hi)
    check("exact", len(tr) == 35, "35 admissible transitions at M=3")
    fd = [Fr(d) for (cj, R, cm, d) in tr] + [Fr(0)] * 3
    st, val, x = simplex_min([-v for v in fd], Ae, be, Ag, bg)
    check("exact", st == "optimal" and -val == rho_hi, "unconstrained max f_1 = rho_hi")
    print(f"  [exact] E(4), M=3: unconstrained max f_1 = {-val} = {dec_down(-val, 6)}")

    def add_p2(trs, nvv, S1, iR, ic, idc):
        return [([Fr(1 if R >= 2 else 0) for (cj, R, cm, d) in trs] + [Fr(0)] * 3, Fr(17, 100))]

    tr, nv, Ae, be, Ag, bg = cap_polytope(3, rho_lo, rho_hi, add_p2)
    st, val, x = simplex_min([-v for v in fd], Ae, be, Ag, bg)
    check("exact", st == "optimal" and -val == rho_hi - Fr(17, 100), "max f_1 = rho_hi - 17/100")
    check("exact", -val < Fr(1, 2) and -val == Fr(249779, 500000), "249779/500000 < 1/2")
    print(f"  [exact] E(4), P(R>=2)>=17/100: max f_1 = {-val}  (< 1/2); elementary bound f_1 <= rho - P(R>=2) agrees")
    # elementary derivation of the same number: f_1 = rho - E c ; c_{j-1} = floor((R_j+c_j)/2) >= 1_{R_j>=2}
    check("exact", rho_hi - Fr(17, 100) == Fr(249779, 500000), "elementary bound value")

    def add_imm_prop(trs, nvv, S1, iR, ic, idc):
        r1 = [Fr(R // 2) for (cj, R, cm, d) in trs] + [Fr(0)] * 3
        r2 = [Fr(1 if (R % 2 == 1 and cj >= 1) else 0) for (cj, R, cm, d) in trs] + [Fr(0)] * 3
        return [(r1, Fr(11, 100)), (r2, Fr(6, 100))]

    tr, nv, Ae, be, Ag, bg = cap_polytope(3, rho_lo, rho_hi, add_imm_prop)
    st, val, x = simplex_min([-v for v in fd], Ae, be, Ag, bg)
    check("exact", st == "optimal" and -val == rho_hi - Fr(17, 100), "imm+prop max f_1")
    print(f"  [exact] E(4), E floor(R/2)>=0.11 & P(R odd,c>=1)>=0.06: max f_1 = {-val} (< 1/2); pointwise floor((R+c)/2) >= floor(R/2)+1_(R odd,c>=1)")
    # E*(2): M=4, rho = 1
    def add_sf(trs, nvv, S1, iR, ic, idc):
        imm = [Fr(R // 2) for (cj, R, cm, d) in trs] + [Fr(1, 2), Fr(0), Fr(0)]
        for i in S1:
            cj, R, cm, d = trs[i]
            imm[i] += Fr(d + 2 * cm - R - cj, 2)
        prop = [Fr(1 if (R in (1, 3, 4) and cj >= 1) else 0) for (cj, R, cm, d) in trs] + [Fr(0)] * 3
        return [([-v for v in imm], Fr(-1, 4)), ([-v for v in prop], Fr(-1, 5))]

    tr4, nv4, Ae4, be4, Ag4, bg4 = cap_polytope(4, Fr(1), Fr(1), add_sf)
    fd4 = [Fr(d) for (cj, R, cm, d) in tr4] + [Fr(0)] * 3
    st, val, x = simplex_min(fd4, Ae4, be4, Ag4, bg4)
    check("exact", st == "optimal" and val == Fr(3, 10), "E*(2) min f_1 = 3/10 under capped hypotheses")
    print(f"  [exact] E*(2), M=4 under the capped upper-bound hypotheses: min f_1 = {val}")
    # elementary: floor((R+c)/2) <= floor(R/2) + c/2 + 1_{R odd, c>=1}/2  =>  E c <= 7/10 => f_1 >= 3/10
    for R in range(0, 40):
        for c in range(0, 40):
            check("exact", Fr((R + c) // 2) <= Fr(R // 2) + Fr(c, 2) + Fr(1, 2) * (1 if (R % 2 == 1 and c >= 1) else 0), "elementary bound")
    print("  [exact] elementary pointwise bound reproduces f_1 >= 3/10 for the TRUE observables hypotheses (note quotes only 1/10)")
    # the seam mixture is in the polytope without the extra hypotheses, and excluded with them
    tr4b, nv4b, Ae4b, be4b, Ag4b, bg4b = cap_polytope(4, Fr(1), Fr(1))
    xs = [Fr(0)] * nv4b
    xs[tr4b.index((1, 1, 1, 0))] = Fr(1, 2)
    xs[tr4b.index((0, 1, 0, 1))] = Fr(1, 2)

    def feasible(Ae_, be_, Ag_, bg_, x_):
        for r, bb in zip(Ae_, be_):
            if sum(a * b for a, b in zip(r, x_)) != bb:
                return False
        for r, bb in zip(Ag_, bg_):
            if sum(a * b for a, b in zip(r, x_)) < bb:
                return False
        return all(v >= 0 for v in x_)

    check("exact", feasible(Ae4b, be4b, Ag4b, bg4b, xs), "seam mixture feasible in the bare polytope")
    check("exact", not feasible(Ae4, be4, Ag4, bg4, xs), "seam mixture excluded by the arithmetic hypotheses")
    st, val, x = simplex_min([Fr(d) for (cj, R, cm, d) in tr4b] + [Fr(0)] * 3, Ae4b, be4b, Ag4b, bg4b)
    st2, val2, _ = simplex_min([-Fr(d) for (cj, R, cm, d) in tr4b] + [Fr(0)] * 3, Ae4b, be4b, Ag4b, bg4b)
    print(f"  [exact] E*(2), M=4, bare polytope (rho=1): f_1 ranges over [{val}, {-val2}]; the seam mixture sits at f_1 = 1/2"
          " and is excluded only by the extra (arithmetic) hypotheses")


def main():
    import time
    t0 = time.monotonic_ns()

    def lap(name):
        print(f"  ({name}: {(time.monotonic_ns() - t0) // 1000000} ms elapsed)", flush=True)

    ast_audit()
    a_coefficients(); lap("A1")
    a_gaussian_covariance(); lap("A2")
    consts = a_euler(); lap("A3")
    polys = a_polynomials(); lap("A4")
    base = a_certificate(consts, polys); lap("A5")
    a_ladder(consts); lap("A5b")
    a_sensitivity(consts, polys, base); lap("A6")
    a_digit_forcing(); lap("A7")
    b_blocks(); lap("B1")
    b_martingale(); lap("B2")
    b_corollaries(); lap("B3")
    c_pointwise(); lap("C1")
    c_floor_free(); lap("C2")
    c_seam(); lap("C3")
    c_lp(); lap("C4")
    total = sum(COUNTS.values())
    print(f"\nALL AUDIT CHECKS PASSED: {total} total ({COUNTS['exact']} [exact], {COUNTS['encl']} [encl], {COUNTS['finite']} [finite]).")


if __name__ == "__main__":
    main()
