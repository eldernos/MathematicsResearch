#!/usr/bin/env python3
"""Phase 52 Lane W1-T: ternary digit 1 in the golden ratio (secondary: sqrt 2).

Exact verifier for notes/phase52/w1-t-ternary-phi-opus.md.

Standard library only.  Every computed quantity is an int or a
fractions.Fraction; there is no floating-point literal, no true division,
no assertion statement.  An AST audit of this file runs first.  stdout is
designed to be byte-identical under `python -I -B` and `python -I -B -O`.

Sections
  S0  AST audit
  S1  exact ternary digits; the two F2.1 triples (GF-470) prefix identities
  S2  Theorem G (sixth-band / Gray / balanced trichotomy) and halving parity law
  S3  Lucas-shift identities (3 = phi^2 + phi^-2) and integral carries
  S4  Zeckendorf / Pell windows of 3^n, error sums, level-drop laws
  S5  window-cycle shadowing bound (Theorem S) constants and finite census
  S6  BA-232 window relaxation graph: explicit avoiding cycles vs actual orbit
  S7  forcing prefixes (101 etc.) and the actual-orbit census
  S8  GF-62 forcing criterion applied to departures from digit 1
  S9  finite tables (measurements only)
"""

import ast
import sys
from fractions import Fraction
from math import comb, isqrt

PASS = []
FAIL = []


def check(name, ok):
    if ok:
        PASS.append(name)
    else:
        FAIL.append(name)
        print("FAIL:", name)


def out(*parts):
    print(*parts)


# ---------------------------------------------------------------- S0 audit
ALLOWED_IMPORTS = {"ast", "sys", "fractions", "math"}


def ast_audit():
    with open(__file__, "rb") as fh:
        src = fh.read().decode("utf-8")
    tree = ast.parse(src)
    problems = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            problems.append("float/complex literal at line %d" % node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            problems.append("true division at line %d" % node.lineno)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            problems.append("true division (aug) at line %d" % node.lineno)
        if isinstance(node, ast.Assert):
            problems.append("assert at line %d" % node.lineno)
        if isinstance(node, ast.Name) and node.id in ("float", "complex", "eval", "exec"):
            problems.append("forbidden name %s at line %d" % (node.id, node.lineno))
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name.split(".")[0] not in ALLOWED_IMPORTS:
                    problems.append("import %s" % a.name)
        if isinstance(node, ast.ImportFrom):
            if (node.module or "").split(".")[0] not in ALLOWED_IMPORTS:
                problems.append("import from %s" % node.module)
    return problems


# ------------------------------------------------- exact quadratic arithmetic
# element of Q(sqrt D): pair (a, b) of Fractions meaning a + b sqrt(D)

def qadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def qsub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def qmul(x, y, D):
    return (x[0] * y[0] + D * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def qscale(x, c):
    return (x[0] * c, x[1] * c)


def sgn(v):
    return (v > 0) - (v < 0)


def qsign(x, D):
    a, b = x
    if b == 0:
        return sgn(a)
    if a == 0:
        return sgn(b)
    sa, sb = sgn(a), sgn(b)
    if sa == sb:
        return sa
    if a * a > D * b * b:
        return sa
    return sb


def qlt(x, y, D):
    return qsign(qsub(y, x), D) > 0


def qpow(x, k, D):
    r = (Fraction(1), Fraction(0))
    for _ in range(k):
        r = qmul(r, x, D)
    return r


F0 = Fraction(0)
F1 = Fraction(1)

# lambda = 1/phi = phi - 1 in Q(sqrt5); lambda = sqrt2 - 1 in Q(sqrt2)
LAM5 = (Fraction(-1, 2), Fraction(1, 2))
PHI5 = (Fraction(1, 2), Fraction(1, 2))
LAM2 = (Fraction(-1), Fraction(1))


# ------------------------------------------------------- S1 ternary digits
def floors(p, q, r, D, L):
    """floor(3^n (p + q sqrt D)/r) for n = 0..L, q >= 0, r > 0."""
    res = []
    t = 1
    for _ in range(L + 1):
        P = p * t
        Q = q * t
        s = isqrt(D * Q * Q)  # floor(Q sqrt D), irrational part
        res.append((P + s) // r)
        t *= 3
    return res


def digits_from_floors(fl):
    # d[n] for n = 1..L (index 0 unused, set to -1)
    return [-1] + [fl[n] - 3 * fl[n - 1] for n in range(1, len(fl))]


def rounds(p, q, r, D, L):
    """round(3^n y) = floor(3^n y + 1/2) for y = (p + q sqrt D)/r."""
    res = []
    t = 1
    for _ in range(L + 1):
        P = 2 * p * t + r
        Q = 2 * q * t
        s = isqrt(D * Q * Q)
        res.append((P + s) // (2 * r))
        t *= 3
    return res


L = 3000
CONST = {
    "phi": (1, 1, 2, 5),
    "phi+1/2": (2, 1, 2, 5),
    "sqrt5": (0, 1, 1, 5),
    "sqrt2": (0, 1, 1, 2),
    "sqrt2+1/2": (1, 2, 2, 2),
    "sqrt8": (0, 2, 1, 2),
}


def main():
    probs = ast_audit()
    out("S0 AST audit: %s" % ("clean" if not probs else "; ".join(probs)))
    check("S0 ast audit clean", not probs)

    FL = {k: floors(*v, L) for k, v in CONST.items()}
    DG = {k: digits_from_floors(FL[k]) for k in CONST}

    # independent sanity: known ternary prefix of phi (BBS test vector) 1.1212001122021210
    pref = "".join(str(DG["phi"][n]) for n in range(1, 17))
    check("S1 phi ternary prefix 1212001122021210", pref == "1212001122021210" and FL["phi"][0] == 1)
    out("S1 phi  = %d.%s..._3" % (FL["phi"][0], "".join(str(DG["phi"][n]) for n in range(1, 41))))
    out("S1 sqrt5= %d.%s..._3" % (FL["sqrt5"][0], "".join(str(DG["sqrt5"][n]) for n in range(1, 41))))

    triples = [("phi", "phi+1/2", "sqrt5"), ("sqrt2", "sqrt2+1/2", "sqrt8")]
    for (a, b, c) in triples:
        ok = True
        ca = cb = cc = 0
        for n in range(1, L + 1):
            ca += DG[a][n] == 1
            cb += DG[b][n] == 1
            cc += DG[c][n] == 1
            if ca + cb + cc != n:
                ok = False
        check("S1 F2.1 triple identity C1(%s)+C1(%s)+C1(%s)=N for all N<=%d" % (a, b, c, L), ok)
        out("S1 triple (%s, %s, %s): C1 at N=%d -> %d, %d, %d" % (a, b, c, L, ca, cb, cc))

    # ------------------------------------------------------------- S2
    # Theorem G: g_{n+1} = floor(6 ||3^n x||) in {0,1,2}; x-digit1 <=> g=2,
    # 2x-digit1 <=> g=1, (x+1/2)-digit1 <=> g=0.  Balanced form and Gray form.
    for (xname, hname, uname) in triples:
        p, q, r, D = CONST[xname]
        R = rounds(p, q, r, D, L)
        # ||3^n x|| = |3^n x - R_n| ; floor(6 * that) computed exactly
        g = [-1] * (L + 1)
        okG = True
        for n in range(0, L):
            t = 3 ** n
            # 6*(3^n x - R_n) = (6 p t - 6 r R_n + 6 q t sqrt D)/r
            P = 6 * p * t - 6 * r * R[n]
            Q = 6 * q * t
            s = isqrt(D * Q * Q)
            val_floor = (P + s) // r          # floor(6*(3^n x - R_n)), value in (-3, 3)
            # floor(6|y|): if y > 0 it is val_floor; if y < 0, floor(-6y) = -val_floor - 1
            ysign = qsign((Fraction(p * t, r) - R[n], Fraction(q * t, r)), D)
            gg = val_floor if ysign > 0 else -val_floor - 1
            g[n + 1] = gg
            if gg not in (0, 1, 2):
                okG = False
                continue
            dx, dh, du = DG[xname][n + 1], DG[hname][n + 1], DG[uname][n + 1]
            if (dx == 1) != (gg == 2) or (du == 1) != (gg == 1) or (dh == 1) != (gg == 0):
                okG = False
        check("S2 Theorem G sixth-band trichotomy for (%s,%s,%s), positions 1..%d" % (xname, hname, uname, L), okG)

        # Gray-code form: g = reflected ternary Gray code of u = 2x with parity P_n = floor(3^n u) mod 2
        up, uq, ur, uD = (2 * p, 2 * q, r, D)
        FU = floors(up, uq, ur, uD, L)
        okGray = True
        okPar = True
        for n in range(0, L):
            e = FU[n + 1] - 3 * FU[n]
            Pn = FU[n] % 2
            gray = e if Pn == 0 else 2 - e
            if gray != g[n + 1]:
                okGray = False
            if (FU[n + 1] % 2) != ((Pn + e) % 2):
                okPar = False
        check("S2 Gray-code form for %s (g = Gray code of 2x digits)" % xname, okGray)
        check("S2 parity recursion P_{n+1} = P_n + e_{n+1} mod 2 for 2*%s" % xname, okPar)

        # balanced form: t_{n+1} = R_{n+1} - 3R_n; next nonzero sign
        tb = [0] + [R[n] - 3 * R[n - 1] for n in range(1, L + 1)]
        nxt = [0] * (L + 2)
        last = 0
        for n in range(L, 0, -1):
            nxt[n] = last
            if tb[n] != 0:
                last = n
        okB = True
        tested = 0
        for n in range(0, L - 1):
            t1 = tb[n + 1]
            j = nxt[n + 1]
            if t1 != 0 and j == 0:
                continue
            tested += 1
            gg = g[n + 1]
            if t1 == 0:
                okB = okB and gg == 0
            elif tb[j] == t1:
                okB = okB and gg == 2
            else:
                okB = okB and gg == 1
        check("S2 balanced-ternary form for %s (%d positions)" % (xname, tested), okB)
        ok01 = all(tb[n] in (-1, 0, 1) for n in range(1, L + 1))
        check("S2 balanced digits of %s lie in {-1,0,1}" % xname, ok01)

    # halving law stated through sqrt5: phi-digit1 at n+1 iff (sqrt5 digit 0 and #1s(sqrt5,1..n) even)
    # or (sqrt5 digit 2 and that count odd)
    ok = True
    cnt = 0
    for n in range(0, L):
        e = DG["sqrt5"][n + 1]
        want = (e == 0 and cnt % 2 == 0) or (e == 2 and cnt % 2 == 1)
        if (DG["phi"][n + 1] == 1) != want:
            ok = False
        want_h = (e == 2 and cnt % 2 == 0) or (e == 0 and cnt % 2 == 1)
        if (DG["phi+1/2"][n + 1] == 1) != want_h:
            ok = False
        cnt += e == 1
    check("S2 halving-parity law phi / phi+1/2 versus sqrt5 digits", ok)

    # ------------------------------------------------------------- S3
    fib = [0, 1]
    while len(fib) < 400:
        fib.append(fib[-1] + fib[-2])
    q = lambda k: fib[k + 1] if k >= -1 else None  # q_k = F_{k+1}, q_{-1} = F_0 = 0
    check("S3 3 q_k = q_{k+2} + q_{k-2} (k = 1..300)",
          all(3 * q(k) == q(k + 2) + q(k - 2) for k in range(1, 301)))
    luc = [2, 1]
    while len(luc) < 700:
        luc.append(luc[-1] + luc[-2])
    okL = True
    for n in range(0, 301):
        s = sum(comb(n, j) * luc[2 * (n - 2 * j)] for j in range(0, (n + 1) // 2) if 2 * j < n)
        if n % 2 == 0:
            s += comb(n, n // 2)
        okL = okL and s == 3 ** n
    check("S3 binomial-Lucas expansion 3^n = sum C(n,j) L_{2(n-2j)} + [n even] C(n,n/2), n<=300", okL)
    # delta_k = (-1)^k lambda^{k+1}, all integers k; lambda^{-1} = phi
    def delta5(k):
        if k + 1 >= 0:
            v = qpow(LAM5, k + 1, 5)
        else:
            v = qpow(PHI5, -(k + 1), 5)
        return v if k % 2 == 0 else qscale(v, -1)
    okd = all(qscale(delta5(k), 3) == qadd(delta5(k + 2), delta5(k - 2)) for k in range(-12, 61))
    check("S3 3 delta_k = delta_{k+2} + delta_{k-2} exactly in Q(sqrt5), k = -12..60", okd)
    check("S3 delta_{-1} = -1 (the only integral delta)", delta5(-1) == (Fraction(-1), F0))
    # binomial-Lucas reduction of the error sum: L_{2s} lambda = L_{2s-1} + sqrt5 lambda^{2s}
    okl = True
    for s in range(1, 40):
        lhs = qscale(LAM5, luc[2 * s])
        rhs = qadd((Fraction(luc[2 * s - 1]), F0), qmul((F0, F1), qpow(LAM5, 2 * s, 5), 5))
        okl = okl and lhs == rhs
    check("S3 L_{2s} lambda = L_{2s-1} + sqrt5 lambda^{2s}, s < 40", okl)

    # ------------------------------------------------------------- S4
    def top_index(arr, N):
        lo, hi = 0, len(arr) - 1          # largest j with arr[j] <= N
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if arr[mid] <= N:
                lo = mid
            else:
                hi = mid - 1
        return lo

    def zeck_indices(N):
        """W1-B indices k >= 1 (q_k = F_{k+1}) of the Zeckendorf expansion of N."""
        res = []
        j = top_index(fibL, N)
        while N > 0:
            while fibL[j] > N:
                j -= 1
            res.append(j - 1)
            N -= fibL[j]
            j -= 2
        return res

    def pell_digits(N):
        """dict k -> c_k of the Pell-Ostrowski (greedy) expansion, q_0 = 1, q_1 = 2."""
        res = {}
        j = top_index(pellL, N)
        while N > 0:
            while pellL[j] > N:
                j -= 1
            c = N // pellL[j]
            res[j] = c
            N -= c * pellL[j]
            j -= 1
        return res

    LZ = 1500
    big = 3 ** (LZ + 2) * 4
    fibL = [0, 1]
    while fibL[-1] < big:
        fibL.append(fibL[-1] + fibL[-2])
    pellL = [1, 2]
    while pellL[-1] < big:
        pellL.append(2 * pellL[-1] + pellL[-2])
    pP = [0, 1]
    while len(pP) < len(pellL) + 2:
        pP.append(2 * pP[-1] + pP[-2])

    K5, K2 = 4, 3
    W5, KM5, PHIN5 = [], [], []
    W2, KM2, PHIN2 = [], [], []
    okB5 = okB2 = okSign5 = okSign2 = True
    ZI = []
    for n in range(0, LZ + 1):
        N = 3 ** n
        idx = zeck_indices(N)
        ZI.append(idx)
        st = set(idx)
        W5.append(tuple(1 if k in st else 0 for k in range(1, K5 + 1)))
        km = min(idx)
        KM5.append(km)
        B = (isqrt(5 * (N + 1) * (N + 1)) - (N + 1)) // 2      # floor((N+1) lambda)
        if n < 400:
            okB5 = okB5 and B == sum(fibL[k] for k in idx)      # P(c) = sum c_k F_k
        Phi = (Fraction(-N - 2 * B, 2), Fraction(N, 2))
        PHIN5.append(Phi)
        okSign5 = okSign5 and (qsign(Phi, 5) == (1 if km % 2 == 0 else -1))
        pd = pell_digits(N)
        W2.append(tuple(pd.get(k, 0) for k in range(0, K2)))
        kmp = min(pd)
        KM2.append(kmp)
        Bp = isqrt(2 * (N + 1) * (N + 1)) - (N + 1)              # floor((N+1)(sqrt2-1))
        if n < 400:
            okB2 = okB2 and Bp == sum(c * pP[k] for k, c in pd.items())
        Phi2 = (Fraction(-N - Bp), Fraction(N))
        PHIN2.append(Phi2)
        okSign2 = okSign2 and (qsign(Phi2, 2) == (1 if kmp % 2 == 0 else -1))
    check("S4 B_n = floor((3^n+1) lambda) equals P(Zeck(3^n)) (phi, n<400)", okB5)
    check("S4 B_n = floor((3^n+1) lambda) equals P(Ost(3^n)) (sqrt2, n<400)", okB2)
    check("S4 sign Phi_n = (-1)^{k_min} on powers (phi, n<=%d)" % LZ, okSign5)
    check("S4 sign Phi_n = (-1)^{k_min} on powers (sqrt2, n<=%d)" % LZ, okSign2)
    # exact error-sum identity Phi = sum c_k delta_k on small powers
    okE = True
    for n in range(0, 40):
        idx = ZI[n]
        s = (F0, F0)
        for k in idx:
            s = qadd(s, delta5(k))
        okE = okE and s == PHIN5[n]
    check("S4 Phi_n = sum_k c_k delta_k exactly (phi, n<40)", okE)
    # integral carry J_n = 3 Phi_n - Phi_{n+1}
    okJ = all(qsub(qscale(PHIN5[n], 3), PHIN5[n + 1])[1] == 0 for n in range(LZ))
    okJ2 = all(qsub(qscale(PHIN2[n], 3), PHIN2[n + 1])[1] == 0 for n in range(LZ))
    check("S4 J_n = 3 Phi_n - Phi_{n+1} is an integer (phi and sqrt2, n<%d)" % LZ, okJ and okJ2)

    # band law: k_min = k  =>  lambda^{k+2} < |Phi| < lambda^k  (both systems)
    def band_ok(Phi, k, LAM, D):
        a = Phi if qsign(Phi, D) > 0 else qscale(Phi, -1)
        return qlt(qpow(LAM, k + 2, D), a, D) and qlt(a, qpow(LAM, k, D), D)
    check("S4 band law lambda^{k+2} < |Phi| < lambda^k on powers (phi)",
          all(band_ok(PHIN5[n], KM5[n], LAM5, 5) for n in range(0, 600)))
    check("S4 band law lambda^{k+2} < |Phi| < lambda^k on powers (sqrt2)",
          all(band_ok(PHIN2[n], KM2[n], LAM2, 2) for n in range(0, 600)))

    # level-drop law, exhaustive on N < M and on powers
    M = 60000
    fibL_small = fibL
    drop5 = {}
    drop2 = {}
    ok5 = ok2 = True
    for N in range(1, M):
        k = min(zeck_indices(N))
        if k >= 5:
            k3 = min(zeck_indices(3 * N))
            drop5[k - k3] = drop5.get(k - k3, 0) + 1
            ok5 = ok5 and (k3 in (k - 2, k - 4))
        pd = pell_digits(N)
        kp = min(pd)
        if kp >= 3:
            kp3 = min(pell_digits(3 * N))
            drop2[kp - kp3] = drop2.get(kp - kp3, 0) + 1
            ok2 = ok2 and (kp3 in (kp, kp - 2))
    check("S4 Theorem Z (phi): k_min(N)>=5 => k_min(3N) in {k-2,k-4}, all N<%d" % M, ok5)
    check("S4 Theorem Z (sqrt2): k_min(N)>=3 => k_min(3N) in {k,k-2}, all N<%d" % M, ok2)
    check("S4 both drop values occur (phi)", sorted(drop5) == [2, 4])
    check("S4 both drop values occur (sqrt2)", sorted(drop2) == [0, 2])
    out("S4 drop census N<%d: phi %s ; sqrt2 %s" % (M, sorted(drop5.items()), sorted(drop2.items())))
    okp5 = all(KM5[n + 1] in (KM5[n] - 2, KM5[n] - 4) for n in range(LZ) if KM5[n] >= 5)
    okp2 = all(KM2[n + 1] in (KM2[n], KM2[n] - 2) for n in range(LZ) if KM2[n] >= 3)
    check("S4 Theorem Z on the powers 3^n, n<%d (phi and sqrt2)" % LZ, okp5 and okp2)
    hist5 = {}
    for n in range(LZ + 1):
        hist5[KM5[n]] = hist5.get(KM5[n], 0) + 1
    out("S4 k_min(Zeck 3^n) histogram n<=%d: %s ; max %d at n=%d" % (
        LZ, sorted(hist5.items()), max(KM5), KM5.index(max(KM5))))
    hist2 = {}
    for n in range(LZ + 1):
        hist2[KM2[n]] = hist2.get(KM2[n], 0) + 1
    out("S4 k_min(Pell 3^n) histogram n<=%d: %s" % (LZ, sorted(hist2.items())))
    # Liouville ceiling for k_min on powers: lambda^k > |Phi_n| > 1/(sqrt5 3^n + 1/2)
    okLiou = True
    for n in range(0, 200):
        a = PHIN5[n] if qsign(PHIN5[n], 5) > 0 else qscale(PHIN5[n], -1)
        # |Phi| (sqrt5 3^n + 1/2) > 1
        prod = qmul(a, (Fraction(1, 2), Fraction(3 ** n)), 5)
        okLiou = okLiou and qlt((F1, F0), prod, 5)
    check("S4 Liouville |Phi_n|(sqrt5 3^n + 1/2) > 1 (phi, n<200)", okLiou)

    # ------------------------------------------------------------- S5
    eps5 = qpow(LAM5, K5, 5)
    check("S5 lambda^4 < 1/6 (phi window error)", qlt(eps5, (Fraction(1, 6), F0), 5))
    # 1 - sqrt5 eps > eps/2
    check("S5 1 - sqrt5 lambda^4 > lambda^4 / 2",
          qlt(qscale(eps5, Fraction(1, 2)), qsub((F1, F0), qmul((F0, F1), eps5, 5)), 5))
    check("S5 lambda^3 >= 1/6 (K = 4 is the least admissible window for phi)",
          not qlt(qpow(LAM5, 3, 5), (Fraction(1, 6), F0), 5))
    eps2 = qmul((F0, F1), qpow(LAM2, K2, 2), 2)   # sqrt2 lambda^3
    check("S5 sqrt2 lambda^3 < 1/6 (sqrt2 window error)", qlt(eps2, (Fraction(1, 6), F0), 2))
    check("S5 1 - 2 sqrt2 (sqrt2 lambda^3) > (sqrt2 lambda^3)/2",
          qlt(qscale(eps2, Fraction(1, 2)), qsub((F1, F0), qmul((F0, Fraction(2)), eps2, 2)), 2))
    check("S5 sqrt2 lambda^2 >= 1/6 (K = 3 least for sqrt2)",
          not qlt(qmul((F0, F1), qpow(LAM2, 2, 2), 2), (Fraction(1, 6), F0), 2))

    def window_width_ok(W, PH, eps, D):
        groups = {}
        for n in range(len(W)):
            groups.setdefault(W[n], []).append(n)
        okw = True
        npairs = 0
        for key in sorted(groups):
            ns = groups[key]
            lo = hi = ns[0]
            for n in ns[1:]:
                if qlt(PH[n], PH[lo], D):
                    lo = n
                if qlt(PH[hi], PH[n], D):
                    hi = n
            npairs += len(ns) * (len(ns) - 1) // 2
            okw = okw and qlt(qsub(PH[hi], PH[lo]), eps, D)
        return okw, len(groups), npairs
    okw5, ng5, np5 = window_width_ok(W5, PHIN5, eps5, 5)
    okw2, ng2, np2 = window_width_ok(W2, PHIN2, eps2, 2)
    check("S5 equal K-windows => |Phi_a - Phi_b| < eps (phi, %d windows, %d pairs)" % (ng5, np5), okw5)
    check("S5 equal K-windows => |Phi_a - Phi_b| < eps (sqrt2, %d windows, %d pairs)" % (ng2, np2), okw2)

    def shadow_census(W, pmax):
        res = []
        okS = True
        for p in range(1, pmax + 1):
            best = (0, 0)
            n = 0
            Lw = len(W)
            while n + p < Lw:
                if W[n + p] == W[n]:
                    m = n
                    while m + p < Lw and W[m + p] == W[m]:
                        m += 1
                    ell = m - n
                    okS = okS and ell <= n + p
                    if ell > best[0]:
                        best = (ell, n)
                    n = m
                else:
                    n += 1
            res.append((p, best[0], best[1]))
        return okS, res
    okS5, sh5 = shadow_census(W5, 12)
    okS2, sh2 = shadow_census(W2, 12)
    check("S5 Theorem S bound ell <= n + p on every equal-window run (phi, p<=12, n<=%d)" % LZ, okS5)
    check("S5 Theorem S bound ell <= n + p on every equal-window run (sqrt2, p<=12, n<=%d)" % LZ, okS2)
    out("S5 longest runs (p, ell, start n) phi K=4:", sh5)
    out("S5 longest runs (p, ell, start n) sqrt2 K=3:", sh2)

    # ------------------------------------------------------------- S6
    def flam(Nn):  # floor(N lambda), phi system
        return (isqrt(5 * Nn * Nn) - Nn) // 2
    edges = {}
    wit = {}
    for Nn in range(1, 12000):
        i1 = set(zeck_indices(Nn))
        i3 = set(zeck_indices(3 * Nn))
        w = tuple(1 if k in i1 else 0 for k in range(1, K5 + 1))
        w3 = tuple(1 if k in i3 else 0 for k in range(1, K5 + 1))
        lab = flam(3 * Nn) - 3 * flam(Nn)
        edges.setdefault((w, w3), set()).add(lab)
        if (w, w3, lab) not in wit:
            wit[(w, w3, lab)] = Nn
    zero = (0,) * K5
    okdet = all(len(v) == 1 for (a, b), v in edges.items() if b != zero)
    check("S6 nonzero target window determines the label (K=4)", okdet)
    verts = sorted(set(a for a, b in edges) | set(b for a, b in edges))
    adj = {v: [] for v in verts}
    for (a, b), labs in sorted(edges.items()):
        if a != zero and b != zero:
            for lab in sorted(labs):
                if lab != 1:
                    adj[a].append((b, lab))
    # shortest cycles: BFS from each vertex
    def shortest_cycle(src):
        from_ = {src: None}
        frontier = [src]
        depth = 0
        while frontier and depth < 12:
            depth += 1
            nf = []
            for v in frontier:
                for (w, lab) in adj[v]:
                    if w == src:
                        path = [(v, lab)]
                        u = v
                        while from_[u] is not None:
                            pu, pl = from_[u]
                            path.append((pu, pl))
                            u = pu
                        path.reverse()
                        return path
                    if w not in from_:
                        from_[w] = (v, lab)
                        nf.append(w)
            frontier = nf
        return None
    cycles = []
    for v in verts:
        if v == zero:
            continue
        c = shortest_cycle(v)
        if c is not None:
            cycles.append(c)
    cycles.sort(key=lambda c: (len(c), [x[0] for x in c]))
    check("S6 avoiding cycles exist in the K=4 relaxation graph (BA-232 countermodel)", len(cycles) > 0)
    shown = []
    seen = set()
    for c in cycles:
        labs = [x[1] for x in c]
        key = frozenset(x[0] for x in c)
        if key in seen:
            continue
        seen.add(key)
        shown.append(c)
        if len(shown) >= 4:
            break
    for c in shown:
        txt = " -> ".join("%s[%d]" % ("".join(map(str, v)), lab) for v, lab in c)
        wits = [wit[(c[i][0], c[(i + 1) % len(c)][0], c[i][1])] for i in range(len(c))]
        out("S6 avoiding cycle (len %d): %s -> back ; witnesses N = %s" % (len(c), txt, wits))
    # actual orbit: longest stretch following each shown cycle
    for c in shown:
        cyc = [x[0] for x in c]
        p = len(cyc)
        best = (0, -1)
        okc = True
        for n in range(0, LZ + 1):
            for off in range(p):
                if W5[n] == cyc[off]:
                    m = 0
                    while n + m <= LZ and W5[n + m] == cyc[(off + m) % p]:
                        m += 1
                    okc = okc and (m <= n + 2 * p)
                    if m > best[0]:
                        best = (m, n)
        out("S6 actual orbit 3^n (n<=%d) follows cycle of len %d for at most %d consecutive windows (start n=%d)"
            % (LZ, p, best[0], best[1]))
        check("S6 actual-orbit shadowing of cycle len %d within Theorem S bound m <= n + 2p" % p, okc)
    # SCC sizes of the avoiding graph on nonzero windows
    index = {}
    low = {}
    onst = set()
    stack = []
    sccs = []
    counter = [0]
    sys.setrecursionlimit(10000)

    def strong(v):
        index[v] = low[v] = counter[0]
        counter[0] += 1
        stack.append(v)
        onst.add(v)
        for (w, lab) in adj[v]:
            if w not in index:
                strong(w)
                low[v] = min(low[v], low[w])
            elif w in onst:
                low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            comp = []
            while True:
                w = stack.pop()
                onst.discard(w)
                comp.append(w)
                if w == v:
                    break
            sccs.append(comp)
    for v in verts:
        if v != zero and v not in index:
            strong(v)
    nontriv = sorted((len(cmp) for cmp in sccs if len(cmp) > 1 or any(w == cmp[0] for w, _ in adj[cmp[0]])), reverse=True)
    out("S6 nontrivial SCC sizes of avoiding graph on nonzero K=4 windows:", nontriv)
    big_scc = max(sccs, key=len)
    members_scc = set(big_scc)
    inner = [(a, b, lab) for a in sorted(members_scc) for (b, lab) in adj[a] if b in members_scc]
    out("S6 largest SCC windows:", ["".join(map(str, v)) for v in sorted(members_scc)],
        "; internal labelled edges:", len(inner))
    # exact walk counts inside the SCC (labels kept): growth certifies positive entropy
    cnt_v = {v: 1 for v in members_scc}
    walks = []
    for step in range(1, 41):
        nv = {v: 0 for v in members_scc}
        for (a, b, lab) in inner:
            nv[b] += cnt_v[a]
        cnt_v = nv
        if step in (10, 20, 40):
            walks.append((step, sum(cnt_v.values())))
    out("S6 labelled avoiding walks inside the SCC (length, count):", walks)
    check("S6 avoiding SCC branches (walk count at length 40 exceeds 2^20)", walks[-1][1] > 2 ** 20)

    # ------------------------------------------------------------- S7
    def prefix_interval(bits):
        r = len(bits)
        S = (F0, F0)
        for i, b in enumerate(bits):
            if b:
                S = qadd(S, delta5(i + 1))
        hi = PHI5 if bits[-1] == 0 else LAM5          # normalized tail max
        sgn_ = F1 if (r + 1) % 2 == 0 else Fraction(-1)
        lam_r = qscale(qpow(LAM5, r + 2, 5), sgn_)
        e1 = qadd(S, qscale(lam_r, -1))
        e2 = qadd(S, qmul(lam_r, hi, 5))
        lo_, hi_ = (e1, e2) if qlt(e1, e2, 5) else (e2, e1)
        return lo_, hi_

    def forcing(bits):
        lo_, hi_ = prefix_interval(bits)
        third = (Fraction(1, 3), F0)
        twothirds = (Fraction(2, 3), F0)
        # digit-1 region for Phi: {Phi} in [1/3, 2/3), i.e. Phi in [-2/3,-1/3) or [1/3,2/3)
        neg = qlt(qscale(twothirds, -1), lo_, 5) and qlt(hi_, qscale(third, -1), 5)
        pos = qlt(third, lo_, 5) and qlt(hi_, twothirds, 5)
        return neg or pos
    fp = ["101", "10001", "010101", "100000"]
    okf = all(forcing([int(ch) for ch in s]) for s in fp)
    check("S7 W1-B forcing prefixes 101, 10001, 010101, 100000 force ternary 1 (exact)", okf)
    check("S7 prefix 10 alone does not force", not forcing([1, 0]))
    # census on the actual orbit
    Wlong = []
    for n in range(0, LZ + 1):
        st = set(ZI[n])
        Wlong.append(tuple(1 if k in st else 0 for k in range(1, 25)))
    dphi = DG["phi"]
    cnt_pref = {s: 0 for s in fp}
    ok_cons = True
    minlen = {}
    ones = 0
    for n in range(0, LZ + 1):
        d = dphi[n + 1]
        for s in fp:
            if list(Wlong[n][: len(s)]) == [int(ch) for ch in s]:
                cnt_pref[s] += 1
                ok_cons = ok_cons and d == 1
        if d == 1:
            ones += 1
            m = None
            for r in range(1, 25):
                if forcing(list(Wlong[n][:r])):
                    m = r
                    break
            minlen[m] = minlen.get(m, 0) + 1
    check("S7 every n<=%d with a forcing prefix has digit 1 (consistency)" % LZ, ok_cons)
    check("S7 every digit-1 position n<=%d has a forcing prefix of length <= 24" % LZ, None not in minlen)
    out("S7 census n<=%d: digit-1 positions %d; prefix counts %s" % (LZ, ones, [(s, cnt_pref[s]) for s in fp]))
    out("S7 minimal forcing-prefix length distribution over digit-1 positions:", sorted(minlen.items()))

    # ------------------------------------------------------------- S8
    def primpoly(p, qq, r, D):
        # X = (p + qq sqrt D)/r ; (rX - p)^2 = qq^2 D
        A2, A1, A0 = r * r, -2 * p * r, p * p - qq * qq * D
        from math import gcd
        g_ = gcd(gcd(abs(A2), abs(A1)), abs(A0))
        return (A2 // g_, A1 // g_, A0 // g_)

    def qcond(poly):
        A2, A1, A0 = poly
        for ell in range(2, 200):
            if all(ell % d for d in range(2, ell)) and ell != 3:
                if A2 % ell == 0 and A1 % ell == 0 and A0 % ell != 0:
                    return ell
        return None
    # departures from digit 1 of member z: w_i = a_i - 1 represents {z} - 1/2
    members = [("phi", (0, 1, 2, 5)), ("phi+1/2", (1, 1, 2, 5)), ("sqrt5", (-1, 2, 2, 5)),
               ("sqrt2", (-1, 2, 2, 2)), ("sqrt2+1/2", (0, 1, 1, 2)), ("sqrt8", (-1, 4, 2, 2))]
    table = []
    for name, (p, qq, r, D) in members:
        poly = primpoly(p, qq, r, D)
        table.append((name, poly, qcond(poly)))
    out("S8 departures-from-1: (member, primitive poly of z - 1/2 [A2,A1,A0], prime q or None):")
    for row in table:
        out("    ", row)
    okq = [row[2] is not None for row in table] == [True, False, True, True, False, True]
    check("S8 GF-62 criterion: available for phi, sqrt5, sqrt2, sqrt8; unavailable for phi+1/2, sqrt2+1/2", okq)

    # ------------------------------------------------------------- S9
    rows = []
    for Nn in (100, 300, 1000, 3000):
        rows.append((Nn,) + tuple(sum(1 for n in range(1, Nn + 1) if DG[k][n] == 1)
                                  for k in ("phi", "phi+1/2", "sqrt5", "sqrt2", "sqrt2+1/2", "sqrt8")))
    out("S9 finite measurement C1(N) for phi, phi+1/2, sqrt5, sqrt2, sqrt2+1/2, sqrt8:")
    for row in rows:
        out("    ", row)
    # transitions of phi vs C1(phi)+C1(sqrt5) (F2.2(4) inequality, finite check)
    okT = True
    T = 0
    c1 = c5 = 0
    for n in range(1, L + 1):
        if n >= 2 and DG["phi"][n] != DG["phi"][n - 1]:
            T += 1
        c1 += DG["phi"][n] == 1
        c5 += DG["sqrt5"][n] == 1
        if n >= 2:
            okT = okT and (T <= 2 * c1 + c5)
    check("S9 F2.2(4) T_3(N;phi) <= 2 C1(N;phi) + C1(N;sqrt5), N<=%d" % L, okT)
    # longest constant run of g (Theorem G letters) and of ternary 1-free stretches of phi
    def longest_run_without(seq, val, lo, hi):
        best = cur = 0
        start = bs = lo
        for n in range(lo, hi + 1):
            if seq[n] != val:
                cur += 1
                if cur > best:
                    best = cur
                    bs = n - cur + 1
            else:
                cur = 0
        return best, bs
    out("S9 longest 1-free stretch of phi digits 1..%d: (length, start) = %s" % (L, longest_run_without(DG["phi"], 1, 1, L)))
    out("S9 longest 1-free stretch of sqrt2 digits 1..%d: (length, start) = %s" % (L, longest_run_without(DG["sqrt2"], 1, 1, L)))

    out("checks: %d passed, %d failed" % (len(PASS), len(FAIL)))
    return 0 if not FAIL else 1


if __name__ == "__main__":
    sys.exit(main())
