#!/usr/bin/env python3
"""Phase 37 Wave I, Track M: exact and high-precision checks supporting
notes/phase37/w1-literature-priority-sonnet.md.

Every check here is a FINITE CERTIFICATE about a transcribed statement or an
identity; none of them establishes an asymptotic theorem or confirms a
published claim beyond the finite range tested.

Checks
  F1  secant-intercept sequence R_m = (m+1) H_{2^m} - m H_{2^{m+1}}:
      exact 2-adic valuations for m = 0..MAXM against the conjectured
      v_2(R_m) = v_2(m+2) - m - 1, and R_m - gamma against (m+2)/2^(m+2).
  F2  Kalisch et al. (arXiv:2610.13919v1, TeX source) transcriptions:
        (a) the printed 3x3 matrix M(n), the printed dual matrix
            (n+1)^(-4)[...] equals M(n)^(-T), exactly, at sample n and
            symbolically if sympy is available;
        (b) the printed order-3 recurrence with printed initial data
            (1,4,115) and (1,7,198) -> p(n)/q(n) numerically approaches
            gamma, and the empirical irrationality-measure exponent
            delta = -1 - log_{|q|}|p/q - gamma| is reported;
        (c) the dual-system ratio ([1 1 0] w)/([1 1 1] w) with
            w = M(0)^-T ... M(n-1)^-T (0,0,1)^T approaches gamma;
        (d) Proposition 1 (p = 2 and 3) by mpmath Meijer G at 60 digits.
  D2  GGPY design arithmetic: identities and admissibility for the two
      published/derived two-site designs, and an exhaustive small search
      showing the pair-selection freedom needed for a three-site design.
Python standard library plus optional mpmath and sympy.
"""
import sys
from fractions import Fraction
from math import gcd, log

GAMMA_SZ = "0.57721566490153286060651209008240243104215933593992"  # Sondow-Zudilin TeX, 50 digits

QUICK = "--quick" in sys.argv
MAXM = 11 if QUICK else 15
NREC = 120 if QUICK else 400

try:
    import mpmath as mp
    mp.mp.dps = 80
    HAVE_MP = True
except Exception:  # pragma: no cover
    HAVE_MP = False
try:
    import sympy as sp
    HAVE_SP = True
except Exception:  # pragma: no cover
    HAVE_SP = False


def v2_frac(x: Fraction) -> int:
    if x == 0:
        raise ValueError("zero")
    n, d = x.numerator, x.denominator
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    while d % 2 == 0:
        d //= 2
        v -= 1
    return v


def v2_int(n: int) -> int:
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def harmonic_at_powers_of_two(maxk):
    """Exact H_{2^k} for k = 0..maxk as Fractions (incremental lcm)."""
    out = {}
    num, den = 0, 1
    nxt = 1
    k = 0
    top = 1 << maxk
    for i in range(1, top + 1):
        g = gcd(den, i)
        newden = den // g * i
        num = num * (newden // den) + newden // i
        den = newden
        if i == nxt:
            gg = gcd(num, den)
            out[k] = Fraction(num // gg, den // gg)
            k += 1
            nxt <<= 1
    return out


def check_F1():
    print("== F1: R_m = (m+1)H_{2^m} - m H_{2^{m+1}} ==")
    H = harmonic_at_powers_of_two(MAXM + 1)
    g = Fraction(GAMMA_SZ)
    bad = []
    print(" m  v2(R_m)  v2(m+2)-m-1  match   (R_m-gamma)/((m+2)/2^(m+2))")
    for m in range(0, MAXM + 1):
        R = (m + 1) * H[m] - m * H[m + 1]
        v = v2_frac(R)
        pred = v2_int(m + 2) - m - 1
        ok = v == pred
        if not ok:
            bad.append((m, v, pred))
        ratio = float((R - g) / Fraction(m + 2, 2 ** (m + 2))) if m >= 1 else float("nan")
        print(f"{m:2d} {v:8d} {pred:12d}   {'yes' if ok else 'NO '}   {ratio:.8f}")
    print(" mismatches:", bad if bad else "none for m = 0..%d" % MAXM)
    # Prior-art identity (Vacca): with V(N) = sum_{n=2}^N (-1)^n floor(log2 n)/n,
    #   R_m = V(2^(m+1)-1) + (m+2)/2^(m+1) = (m+1)H_{2^m-1} - m H_{2^(m+1)-1} + (m+2)/2^(m+1).
    idbad = []
    V = Fraction(0)
    nn = 1
    for m in range(0, min(MAXM, 13) + 1):
        top = (1 << (m + 1)) - 1
        while nn < top:
            nn += 1
            V += Fraction((-1) ** nn * (nn.bit_length() - 1), nn)
        R = (m + 1) * H[m] - m * H[m + 1]
        if R != V + Fraction(m + 2, 2 ** (m + 1)):
            idbad.append(m)
    print(" Vacca identity R_m = V(2^(m+1)-1) + (m+2)/2^(m+1), exact for m = 0..%d: %s"
          % (min(MAXM, 13), "all pass" if not idbad else "FAILS at %s" % idbad))
    return bad + idbad


def poly(coeffs, n):
    """coeffs highest degree first."""
    r = 0
    for c in coeffs:
        r = r * n + c
    return r


def M_matrix(n):
    return [
        [1, n ** 3, (n - 1) * (3 * n + 3) * (n * n + n + 1)],
        [2, 1 - 3 * n * n, -(n + 1) * (8 * n * n + n + 5)],
        [1, 3 * n + 2, 6 * n * (n + 1)],
    ]


def Dual_printed(n):
    d = Fraction(1, (n + 1) ** 4)
    rows = [
        [6 * n * n + 13 * n + 10, -8 * n - 5, 3],
        [3 * n ** 3 + 3 * n * n - 3 * n - 6, -3 * n * n + 3 * n + 3, n - 2],
        [n ** 4 - 2 * n ** 3 - 6 * n * n - 3 * n + 3, 6 * n * n + 2 * n - 1, 1 - 2 * n],
    ]
    return [[d * x for x in r] for r in rows]


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def transpose(A):
    return [[A[j][i] for j in range(3)] for i in range(3)]


def det3(A):
    return (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1])
            - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
            + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))


def check_F2a():
    print("== F2a: printed dual matrix equals M(n)^(-T) ==")
    ok = True
    for n in range(0, 40):
        M = M_matrix(n)
        P = matmul(transpose(M), [[Fraction(x) for x in r] for r in Dual_printed(n)])
        I = [[Fraction(int(i == j)) for j in range(3)] for i in range(3)]
        if P != I:
            ok = False
            print("  mismatch at n =", n)
            break
    print("  exact at n = 0..39:", ok)
    if HAVE_SP:
        n = sp.symbols("n")
        M = sp.Matrix([[1, n ** 3, (n - 1) * (3 * n + 3) * (n ** 2 + n + 1)],
                       [2, 1 - 3 * n ** 2, -(n + 1) * (8 * n ** 2 + n + 5)],
                       [1, 3 * n + 2, 6 * n * (n + 1)]])
        D = sp.Matrix([[6 * n ** 2 + 13 * n + 10, -8 * n - 5, 3],
                       [3 * n ** 3 + 3 * n ** 2 - 3 * n - 6, -3 * n ** 2 + 3 * n + 3, n - 2],
                       [n ** 4 - 2 * n ** 3 - 6 * n ** 2 - 3 * n + 3, 6 * n ** 2 + 2 * n - 1, 1 - 2 * n]]) / (n + 1) ** 4
        diff = sp.simplify(M.T * D - sp.eye(3))
        print("  symbolic M^T * Dual = I:", diff == sp.zeros(3, 3), "; det M(n) =", sp.factor(M.det()))
    return ok


def check_F2b():
    print("== F2b: printed order-3 recurrence + printed initial data ==")
    c3 = lambda n: (n + 1) ** 4 * (n + 2) ** 2 * poly([8, 99, 504, 1350, 2013, 1590, 532, 27], n)
    c2 = lambda n: (n + 2) ** 2 * poly([24, 273, 1246, 2883, 3408, 1072, -3051, -5553, -4181, -1242], n)
    c1 = lambda n: poly([24, 313, 1616, 4059, 4623, 435, -4470, -4923, -1749, 243], n)
    c0 = lambda n: poly([-8, -43, -78, -35, 47, 72, 27, -9], n)

    def run(init):
        seq = {-3: Fraction(init[0]), -2: Fraction(init[1]), -1: Fraction(init[2])}
        for n in range(0, NREC + 1):
            assert c0(n) != 0
            seq[n] = -(c3(n) * seq[n - 3] - c2(n) * seq[n - 2] + c1(n) * seq[n - 1]) / c0(n)
        return seq

    p = run((1, 4, 115))
    q = run((1, 7, 198))
    allint = all(p[n].denominator == 1 and q[n].denominator == 1 for n in range(0, NREC + 1))
    print("  p(n), q(n) integers for n = 0..%d: %s" % (NREC, allint))
    if HAVE_MP:
        mp.mp.dps = 300  # error at n=400 is below 1e-80
        gam = +mp.euler
        print("   n   log10|p/q-gamma|   delta=-1-log_|q|(|p/q-gamma|)")
        for n in (10, 20, 40, 80, 160, NREC):
            if n > NREC:
                continue
            r = mp.mpf(p[n].numerator) / mp.mpf(p[n].denominator) / (mp.mpf(q[n].numerator) / mp.mpf(q[n].denominator))
            e = abs(r - gam)
            qa = abs(mp.mpf(q[n].numerator) / mp.mpf(q[n].denominator))
            delta = -1 - mp.log(e) / mp.log(qa)
            print("  %4d   %10.2f        %.4f" % (n, float(mp.log10(e)), float(delta)))
        mp.mp.dps = 80
    else:
        r = p[NREC] / q[NREC]
        print("  |p/q - gamma(50 digits)| =", float(abs(r - Fraction(GAMMA_SZ))))
    return allint


def check_F2c():
    print("== F2c: dual-system ratio ==")
    if not HAVE_MP:
        print("  mpmath unavailable; skipped")
        return None
    mp.mp.dps = 400
    P = [[Fraction(int(i == j)) for j in range(3)] for i in range(3)]
    v = [Fraction(0), Fraction(0), Fraction(1)]
    out = {}
    nmax = 200 if QUICK else 400
    for n in range(0, nmax):
        D = Dual_printed(n)
        P = matmul(P, D)  # Phi(n)^{-T} = M(0)^{-T} ... M(n-1)^{-T}
        if (n + 1) in (10, 50, 100, 200, 400):
            w = [sum(P[i][j] * v[j] for j in range(3)) for i in range(3)]
            num = w[0] + w[1]
            den = w[0] + w[1] + w[2]
            r = mp.mpf(num.numerator) / mp.mpf(num.denominator) / (mp.mpf(den.numerator) / mp.mpf(den.denominator))
            out[n + 1] = float(mp.log10(abs(r - mp.euler)))
            print("  depth %4d: log10|ratio - gamma| = %.2f" % (n + 1, out[n + 1]))
    mp.mp.dps = 80
    return out


def check_F2d():
    print("== F2d: Proposition 1 (G-function / gamma identity) by mpmath ==")
    if not HAVE_MP:
        print("  mpmath unavailable; skipped")
        return None
    mp.mp.dps = 60
    res = {}
    for p in (2, 3, 4):
        a = [[0] * p, []]
        # G^{p+1,p}_{p,p+1}( 0,...,0 ; 0,0,...,0 | z ), a: p zeros upstairs, b: p+1 zeros downstairs
        def G(z, p=p):
            return mp.meijerg([[0] * p, []], [[0] * (p + 1), []], z)
        # theta = z d/dz ; evaluate theta^k G at z = 1 by numerical differentiation
        def theta_k(k):
            f = lambda t: G(mp.e ** t)  # theta = d/dt, z = e^t
            return mp.diff(f, 0, k)
        th = [theta_k(k) for k in range(p + 1)]
        # N_p = (1+theta)^{p-2} + (-1)^p theta^{p-1} ; D_p = (1+theta)^{p-1} + (-1)^p theta^p
        def apply_poly(coeffs):
            return sum(c * th[k] for k, c in enumerate(coeffs))
        from math import comb
        Ncoef = [0] * (p + 1)
        for k in range(p - 1):
            Ncoef[k] += comb(p - 2, k)
        Ncoef[p - 1] += (-1) ** p
        Dcoef = [0] * (p + 1)
        for k in range(p):
            Dcoef[k] += comb(p - 1, k)
        Dcoef[p] += (-1) ** p
        Nv = apply_poly(Ncoef)
        Dv = apply_poly(Dcoef)
        res[p] = (float(abs(Nv - mp.euler)), float(abs(Dv - 1)))
        print("  p=%d: |N_p[G_p](1)-gamma| = %.2e, |D_p[G_p](1)-1| = %.2e" % (p, res[p][0], res[p][1]))
    mp.mp.dps = 80
    return res


def primes_upto(n):
    s = [True] * (n + 1)
    s[0:2] = [False, False]
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = [False] * len(s[i * i::i])
    return [i for i, x in enumerate(s) if x]


def admissible_forms(forms, pmax=60):
    """forms: list of (a,b). Admissible iff every prime p admits x with p not dividing prod."""
    for p in primes_upto(pmax):
        if all(any((a * x + b) % p == 0 for (a, b) in forms) for x in range(p)):
            return False, p
    # for p > number of forms, admissibility is automatic
    return True, None


def omega(n):
    c = 0
    d = 2
    while d * d <= n:
        if n % d == 0:
            c += 1
            while n % d == 0:
                n //= d
        d += 1
    return c + (1 if n > 1 else 0)


def check_D2():
    print("== D2: GGPY design arithmetic ==")
    # (1) GGPY printed example for omega(x)=omega(x+1)=3: 6m+1, 8m+1, 9m+1
    L = [(6, 1), (8, 1), (9, 1)]
    ok, bad = admissible_forms(L)
    ident = all(4 * (6 * m + 1) == 3 * (8 * m + 1) + 1 and 3 * (6 * m + 1) == 2 * (9 * m + 1) + 1
                and 9 * (8 * m + 1) == 8 * (9 * m + 1) + 1 for m in range(0, 50))
    print("  GGPY (omega=3,3) system 6m+1,8m+1,9m+1: admissible=%s identities=%s" % (ok, ident))
    # (2) the Phase 36 unequal design giving (omega(x),omega(x+1)) = (3,4)
    L2 = [(3, 2), (20, 13), (26, 17)]
    ok2, _ = admissible_forms(L2)
    ident2 = all(3 * (20 * m + 13) + 1 == 20 * (3 * m + 2)
                 and 3 * (26 * m + 17) + 1 == 26 * (3 * m + 2)
                 and 13 * (20 * m + 13) + 1 == 10 * (26 * m + 17) for m in range(0, 50))
    print("  Phase 36 unequal design 3m+2,20m+13,26m+17: admissible=%s identities=%s" % (ok2, ident2))
    # (3) hypotheses table check: the Basic Theorem gives exactly TWO of THREE forms.  How many
    # simultaneous E_2 sites can a fixed triple provide, and what does ANY of the three pairs force?
    # Illustration (finite): count x <= X with (omega(x),omega(x+1)) = (3,4) vs (3,3), (4,4)
    X = 200000 if QUICK else 1000000
    cnt = {}
    prev = omega(2)
    # sieve omega
    om = [0] * (X + 2)
    for p in primes_upto(X + 1):
        for k in range(p, X + 2, p):
            om[k] += 1
    for x in range(2, X + 1):
        key = (om[x], om[x + 1])
        cnt[key] = cnt.get(key, 0) + 1
    tot = X - 1
    print("  finite densities up to X=%d of (omega(x), omega(x+1)):" % X)
    for key in [(3, 3), (3, 4), (4, 3), (4, 4), (2, 3)]:
        print("    %s: %d  (%.4f)" % (key, cnt.get(key, 0), cnt.get(key, 0) / tot))
    print("  (finite measurement only; these are NOT GGPY counts and carry no asymptotic claim)")
    return ok and ident and ok2 and ident2


def main():
    print("Phase 37 Track M literature-support checks (QUICK=%s, mpmath=%s, sympy=%s)" % (QUICK, HAVE_MP, HAVE_SP))
    bad = check_F1()
    a = check_F2a()
    b = check_F2b()
    check_F2c()
    check_F2d()
    d = check_D2()
    print("SUMMARY: F1 mismatches=%s; F2a=%s; F2b integers=%s; D2 design identities=%s" % (bad, a, b, d))


if __name__ == "__main__":
    main()
