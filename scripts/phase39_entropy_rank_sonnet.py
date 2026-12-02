#!/usr/bin/env python3
"""Phase 39 / Wave I / Tracks G & H (Sonnet): exact certificates for the entropy-rank note.

Standard library only.  No floating-point literals, no ``float()``, no ``math`` import, no true
division: every proof-relevant comparison is an exact integer / ``Fraction`` comparison.  Shannon
entropies are never evaluated; an entropy inequality  H(A) <= H(B) + log m  is checked in its
*exponentiated* integer form  E(A) <= m^N E(B),  E(counts) = N^N / prod(n_w^n_w) = exp(N*H).

Evidence labels printed by this script (see notes/phase39/w1-entropy-rank-sonnet.md):
  [exact]   exhaustive or exact-arithmetic verification of a finite statement that the note uses
            as a lemma or as a negative example.
  [finite]  a finite measurement on an explicit prefix; NOT an asymptotic claim.
  [encl]    exact rational enclosure / integer comparison replacing an irrational quantity.

The script certifies only finite lemmas.  It never certifies an entropy *rate*, a dimension, or
normality of any real number.  Each printed check is a finite computation for the stated finite
sample (e.g. the C2 4-digit seeds, the H2 delays up to 3, the G window count of one circuit); none of
them equals the asymptotic theorem it illustrates.  Cross-model review is not independent human peer review.

Repair (R1 referee report, GH track): C2b universal finite-list construction v = b^D u (GH-M1);
D3b ingredients of the simultaneous Borel-Cantelli argument of Theorem 6.2 (GH-C2); D5 full grid
enumeration, 4-point cut decompositions and rational-delta packing (GH-M2); G the factorial-position
example (GH-C5); H1b/H1c telescoping counterexample and the circle-interval bound of Theorem 7.1 (GH-C4);
H5b fixed ray-head subtraction (GH-M4); I exceptional splice digit and the de Bruijn orbit laws (GH-M3, GH-C3).
Run:  python -B scripts/phase39_entropy_rank_sonnet.py
"""
import ast
import itertools
import sys
from fractions import Fraction

COUNT = {"exact": 0, "finite": 0, "encl": 0}


def ok(kind, cond, msg):
    COUNT[kind] += 1
    if not cond:
        print("FAIL [%s] %s" % (kind, msg))
        sys.exit(1)


def banner(s):
    print("\n== %s ==" % s)


# ---------------------------------------------------------------------------------------------
# exact digit machinery
# ---------------------------------------------------------------------------------------------

def frac(x):
    return x - (x.numerator // x.denominator)


def digs(x, b, n):
    """First n base-b digits of frac(x) (floor convention), x a Fraction."""
    t = frac(x)
    out = []
    for _ in range(n):
        t *= b
        d = t.numerator // t.denominator
        out.append(d)
        t -= d
    return out


def val(ds, b):
    """Exact value sum ds[i] b^{-(i+1)} as a Fraction."""
    return Fraction(sum(d * b ** (len(ds) - 1 - i) for i, d in enumerate(ds)), b ** len(ds))


class Lcg:
    def __init__(self, seed):
        self.s = seed

    def nxt(self, m):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return (self.s >> 20) % m


def isqrt(n):
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


def expent(counts):
    n = sum(counts)
    num = n ** n
    den = 1
    for c in counts:
        den *= c ** c
    return num, den


def ent_le(cA, cB, m, N):
    """exp(N H(A)) <= m^N exp(N H(B))."""
    nA, dA = expent(cA)
    nB, dB = expent(cB)
    return nA * dB <= (m ** N) * nB * dA


def joint_counts(streams, L, starts):
    cnt = {}
    for i in starts:
        w = tuple(tuple(s[i:i + L]) for s in streams)
        cnt[w] = cnt.get(w, 0) + 1
    return list(cnt.values())


# ---------------------------------------------------------------------------------------------
# exact linear algebra over Q
# ---------------------------------------------------------------------------------------------

def rank_Q(rows):
    M = [[Fraction(x) for x in r] for r in rows]
    if not M:
        return 0
    ncol = len(M[0])
    rk = 0
    for c in range(ncol):
        piv = None
        for r in range(rk, len(M)):
            if M[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][c]
        M[rk] = [x * Fraction(1, 1) * Fraction(pv.denominator, pv.numerator) for x in M[rk]]
        for r in range(len(M)):
            if r != rk and M[r][c] != 0:
                f = M[r][c]
                M[r] = [a - f * bb for a, bb in zip(M[r], M[rk])]
        rk += 1
        if rk == len(M):
            break
    return rk


def det_Q(M):
    n = len(M)
    A = [[Fraction(x) for x in r] for r in M]
    d = Fraction(1)
    for c in range(n):
        piv = None
        for r in range(c, n):
            if A[r][c] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            d = -d
        d *= A[c][c]
        for r in range(c + 1, n):
            if A[r][c] != 0:
                f = Fraction(A[r][c].numerator * A[c][c].denominator,
                             A[r][c].denominator * A[c][c].numerator)
                A[r] = [a - f * bb for a, bb in zip(A[r], A[c])]
    return d


def inv_Q(M):
    n = len(M)
    A = [[Fraction(x) for x in r] + [Fraction(1 if i == j else 0) for j in range(n)]
         for i, r in enumerate(M)]
    for c in range(n):
        piv = None
        for r in range(c, n):
            if A[r][c] != 0:
                piv = r
                break
        A[c], A[piv] = A[piv], A[c]
        pv = A[c][c]
        A[c] = [x * Fraction(pv.denominator, pv.numerator) for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [a - f * bb for a, bb in zip(A[r], A[c])]
    return [r[n:] for r in A]


def matvec(M, v):
    return [sum(Fraction(a) * Fraction(x) for a, x in zip(row, v)) for row in M]


# ---------------------------------------------------------------------------------------------
# Section 0. AST audit (zero floats)
# ---------------------------------------------------------------------------------------------

def audit_source():
    banner("0. AST audit")
    src = open(__file__, encoding="utf-8").read()
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append("float/complex literal line %d" % node.lineno)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and \
                node.func.id in ("float", "complex"):
            bad.append("float() call line %d" % node.lineno)
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names] + ([node.module] if isinstance(node, ast.ImportFrom) and node.module else [])
            for nm in names:
                if nm and nm.split(".")[0] in ("math", "cmath", "numpy", "scipy", "statistics", "decimal", "random"):
                    bad.append("forbidden import %s line %d" % (nm, node.lineno))
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            bad.append("true division line %d" % node.lineno)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            bad.append("true division (augassign) line %d" % node.lineno)
    ok("exact", not bad, "AST audit: %s" % bad)
    print("AST audit: no float/complex literal, no float() call, no math/random import, no '/'")


# ---------------------------------------------------------------------------------------------
# Section A. Carry lemma for integer-linear combinations (Lemma 2.1)
# ---------------------------------------------------------------------------------------------

def carry_bounds(c):
    cp = sum(x for x in c if x > 0)
    cm = sum(-x for x in c if x < 0)
    return cm, cp


def section_A():
    banner("A. Integer-linear carry transducer (Lemma 2.1)")
    # A1: invariance of the carry interval, exhaustive
    n = 0
    for b in range(2, 8):
        for cm in range(1, 7):
            for cp in range(1, 7):
                for kap in range(-cm, cp):
                    for D in range(-(b - 1) * cm, (b - 1) * cp + 1):
                        q = (D + kap) // b
                        ok("exact", -cm <= q <= cp - 1, "carry interval b=%d cm=%d cp=%d" % (b, cm, cp))
                        n += 1
    print("A1: carry interval [-C-, C+ - 1] preserved: %d exhaustive (b, C-, C+, kappa, D) cases" % n)
    # A2: transducer vs direct exact digits
    g = Lcg(11)
    trials = 0
    fun = {}
    for _ in range(400):
        b = (2, 3, 5, 10)[g.nxt(4)]
        while True:
            k = 2 + g.nxt(3)
            c = [g.nxt(9) - 4 for _ in range(k)]
            cm, cp = carry_bounds(c)
            if cm >= 1 and cp >= 1:
                break
        M = 9
        ks = [g.nxt(b ** M) for _ in range(k)]
        ts = [Fraction(x, b ** M) for x in ks]
        ds = [digs(t, b, M) for t in ts]
        v = sum(ci * ti for ci, ti in zip(c, ts))
        out = digs(v, b, M)
        kap = 0
        kin = [0] * M
        Ds = [0] * M
        for pos in range(M - 1, -1, -1):
            Dn = sum(ci * dd[pos] for ci, dd in zip(c, ds))
            Ds[pos] = Dn
            kin[pos] = kap
            o = (Dn + kap) % b
            ok("exact", o == out[pos], "transducer digit b=%d c=%s" % (b, c))
            kap = (Dn + kap) // b
            ok("exact", -cm <= kap <= cp - 1, "carry range b=%d c=%s kap=%d" % (b, c, kap))
        # window function consistency: (D-window, carry entering right end) -> out window
        L = 3
        for p in range(0, M - L + 1):
            key = (b, tuple(c), tuple(Ds[p:p + L]), kin[p + L - 1])
            outw = tuple(out[p:p + L])
            if key in fun:
                ok("exact", fun[key] == outw, "window function not well defined")
            else:
                fun[key] = outw
        trials += 1
    print("A2: %d random (b, integer c, b-adic reals): transducer digits = exact digits, carries in range; "
          "window is a function of (D-window, right carry): %d distinct keys" % (trials, len(fun)))


# ---------------------------------------------------------------------------------------------
# Section B. Finite-window General Entropy-Rank inequality (Theorem 3.1)
# ---------------------------------------------------------------------------------------------

def rand_zero_sum_matrix(g, m, r, ent):
    A = []
    for _ in range(r):
        while True:
            row = [g.nxt(2 * ent + 1) - ent for _ in range(m - 1)]
            row.append(-sum(row))
            if any(row):
                break
        A.append(row)
    return A


def section_B():
    banner("B. Finite-window entropy-rank inequality (Theorem 3.1), exponentiated form")
    g = Lcg(2024)
    cases = 0
    for trial in range(160):
        b = (2, 3)[g.nxt(2)]
        m = 3 + g.nxt(2)
        r = 1 + g.nxt(min(3, m - 1))
        A = rand_zero_sum_matrix(g, m, r, 3)
        M = 12
        x = Fraction(g.nxt(b ** M), b ** M)
        ys = [Fraction(g.nxt(b ** M), b ** M) for _ in range(m)]
        zs = [x - y for y in ys]
        Y = [sum(Fraction(A[k][i]) * ys[i] for i in range(m)) for k in range(r)]
        Zc = [sum(Fraction(A[k][i]) * zs[i] for i in range(m)) for k in range(r)]
        for k in range(r):
            ok("exact", Y[k] == -Zc[k], "A y = -A z")
        dY = [digs(v, b, M) for v in Y]
        dZ = [digs(z, b, M) for z in zs]
        P = 1
        for k in range(r):
            P *= sum(abs(a) for a in A[k])
        for L in (1, 2, 3):
            for starts in (range(0, M - L + 1), range(2, M - L - 1)):
                N = len(starts)
                if N < 2:
                    continue
                cY = joint_counts(dY, L, starts)
                cZ = joint_counts(dZ, L, starts)
                ok("exact", ent_le(cY, cZ, P, N), "E(Ay) <= P^N E(z)")
                # subadditivity E(z-joint) <= prod E(z_i)
                lhs_n, lhs_d = expent(cZ)
                pn, pd = 1, 1
                for i in range(m):
                    cn, cd = expent(joint_counts([dZ[i]], L, starts))
                    pn *= cn
                    pd *= cd
                ok("exact", lhs_n * pd <= pn * lhs_d, "E(z joint) <= prod E(z_i)")
                cases += 1
    print("B: %d (A, b, window length, start set) cases: E(A y) <= (prod_k ||a_k||_1)^N E(z_1..z_m) <= "
          "(prod_k ||a_k||_1)^N prod_i E(z_i)" % cases)


# ---------------------------------------------------------------------------------------------
# Section C. Independence of rows does not give joint uniformity; tiling barrier
# ---------------------------------------------------------------------------------------------

def section_C():
    banner("C. Linear independence of rows != joint uniformity; cyclic-tiling barrier")
    # C1: (u,u) with independent rows
    b, M = 2, 10
    for L in (2, 3):
        win = set()
        for k in range(b ** M):
            d = digs(Fraction(k, b ** M), b, M)
            for p in range(M - L + 1):
                w = tuple(d[p:p + L])
                win.add((w, w))
        ok("exact", len(win) == b ** L < b ** (2 * L), "(u,u) support")
    print("C1: y=(2u,u,0), A=[[1,-1,0],[0,1,-1]] has independent rows but Ay=(u,u): joint support b^L << b^(2L)")
    # C2: base 5 example  u normal-like digits X, v digits 2X mod 5
    b, T = 5, 4
    cmb = {}
    for X in itertools.product(range(5), repeat=T):
        u = val(list(X), 5)
        v = val([(2 * x) % 5 for x in X], 5)
        for c1 in range(-6, 7):
            for c2 in range(-6, 7):
                if (c1, c2) == (0, 0):
                    continue
                f = frac(c1 * u + c2 * v)
                cmb.setdefault((c1, c2), set()).add(f)
    for (c1, c2), s in cmb.items():
        if (c1 + 2 * c2) % 5 != 0:
            ok("exact", len(s) == 5 ** T, "injective for %s" % ((c1, c2),))
    bad = [(c1, c2) for (c1, c2), s in cmb.items() if (c1 + 2 * c2) % 5 == 0]
    for cc in bad:
        ok("exact", len(cmb[cc]) < 5 ** T, "non-injective for %s" % (cc,))
    # explicit digit-set check for u+2v:  digits lie in {0,1,2}
    for X in itertools.product(range(5), repeat=T):
        u = val(list(X), 5)
        v = val([(2 * x) % 5 for x in X], 5)
        dd = digs(u + 2 * v, 5, T)
        ok("exact", all(d in (0, 1, 2) for d in dd), "u+2v digits in {0,1,2}")
    print("C2: base 5, v=2u digitwise: every c1u+c2v with c1+2c2 != 0 (mod 5), |c|<=6, injective on all 5^%d seeds; "
          "u+2v has digits only in {0,1,2} (not normal)  [%d combos; a finite sample, not a proof of normality]" % (T, len(cmb)))

    # C2b (GH-M1): for ANY prescribed finite list of nonzero integer vectors in a fixed base choose D with c1 + c2 b^D != 0
    # for every listed vector and put v = b^D u.  Then c1 u + c2 v = (c1 + c2 b^D) u is a nonzero rational multiple of u
    # (normal by EXT-3 when u is normal) while the pair (u, v) is not jointly normal: v - b^D u = 0.
    lst = [(c1, c2) for c1 in range(-9, 10) for c2 in range(-9, 10) if (c1, c2) != (0, 0)]
    for bb in (2, 3, 5, 10):
        D = 1
        while any(c1 + c2 * bb ** D == 0 for c1, c2 in lst):
            D += 1
        ok("exact", all(c1 + c2 * bb ** D != 0 for c1, c2 in lst), "c1 + c2 b^D nonzero on the whole list")
        ok("exact", (-(bb ** D), 1) not in lst, "the killing relation is outside the listed vectors")
        uu = Fraction(7, bb ** 6 - 1)
        vv = bb ** D * uu
        for c1, c2 in lst:
            ok("exact", c1 * uu + c2 * vv == (c1 + c2 * bb ** D) * uu, "listed combination is a rational multiple of u")
        ok("exact", -(bb ** D) * uu + vv == 0, "-b^D u + v = 0: the pair is not jointly normal")
    print("C2b: v = b^D u: for the 360 listed vectors with |c1|,|c2| <= 9, b in {2,3,5,10}, the smallest D with c1 + c2 b^D != 0 on the whole "
          "list exists, every listed combination is the rational multiple (c1 + c2 b^D) u of u, and -b^D u + v = 0 kills the pair "
          "(finite arithmetic; normality of rational multiples is EXT-3)")

    # C3: the naive 'spread triple' in base 2 fails at the level of real subtraction
    def pair_sets(T, sa, sb):
        res = {}
        for sa_seed in itertools.product(sa, repeat=T):
            for sb_seed in itertools.product(sb, repeat=T):
                x = val([d for pair in sa_seed for d in pair], 2) - val([d for pair in sb_seed for d in pair], 2)
                res[frac(x)] = 1
        return len(res)

    A1 = [(a, 0) for a in (0, 1)]       # digit pairs (x,0)
    A2 = [(0, c) for c in (0, 1)]       # (0,c)
    A3 = [(e, e) for e in (0, 1)]       # (e,e)
    for T in (1, 2, 3):
        full = 4 ** T
        ok("exact", pair_sets(T, A1, A2) == full, "z1-z2 injective")
        ok("exact", pair_sets(T, A1, A3) == full, "z1-z3 injective")
        ok("exact", pair_sets(T, A2, A3) < full, "z2-z3 NOT injective")
    print("C3: base 2, P=2: digit sets {(x,0)},{(0,c)},{(e,e)}: z1-z2, z1-z3 injective mod 1 but z2-z3 collides "
          "(Z/4: {0,1}-{0,3} = {0,1,1,2}); these collisions refute the INJECTIVE-difference mechanism for this triple "
          "(they do not exclude other mechanisms)")

    # C4: exhaustive: no three pairwise-tiling subsets of size sqrt(B) in Z/B  (B = 4, 9, 16)
    def tiles(A, Bp, B):
        s = set()
        for a in A:
            for c in Bp:
                s.add((a - c) % B)
        return len(s) == B

    def cyclo_polys(maxd):
        P = {}
        for d in range(1, maxd + 1):
            num = [-1] + [0] * (d - 1) + [1]
            for e in range(1, d):
                if d % e == 0:
                    num = polydiv(num, P[e])
            P[d] = num
        return P

    def polydiv(num, den):
        num = num[:]
        q = [0] * (len(num) - len(den) + 1)
        for i in range(len(num) - len(den), -1, -1):
            coef = num[i + len(den) - 1]
            q[i] = coef
            for j, dj in enumerate(den):
                num[i + j] -= coef * dj
        return q

    def divisible(A, B, d, phi):
        poly = [0] * B
        for a in A:
            poly[a] += 1
        # remainder of poly by phi[d] (monic)
        rem = poly[:]
        den = phi[d]
        for i in range(len(rem) - len(den), -1, -1):
            coef = rem[i + len(den) - 1]
            if coef:
                for j, dj in enumerate(den):
                    rem[i + j] -= coef * dj
        return not any(rem)

    phi = cyclo_polys(36)
    # sanity of the cyclotomic generator
    ok("exact", phi[4] == [1, 0, 1] and phi[6] == [1, -1, 1] and phi[12] == [1, 0, -1, 0, 1], "cyclotomic polys")
    for B, p, nexp in ((4, 2, 2), (9, 3, 2), (16, 2, 4)):
        s = isqrt(B)
        sets = [(0,) + c for c in itertools.combinations(range(1, B), s - 1)]
        adj = {i: [] for i in range(len(sets))}
        edges = 0
        for i in range(len(sets)):
            for j in range(i + 1, len(sets)):
                if tiles(sets[i], sets[j], B):
                    adj[i].append(j)
                    adj[j].append(i)
                    edges += 1
        tri = 0
        for i in range(len(sets)):
            ai = set(adj[i])
            for j in adj[i]:
                if j > i:
                    for k in adj[j]:
                        if k > j and k in ai:
                            tri += 1
        ok("exact", tri == 0, "no triangle of pairwise tiling sets in Z/%d" % B)
        # cyclotomic structure on every tiling edge
        for i in range(len(sets)):
            for j in adj[i]:
                if j > i:
                    SA = {t for t in range(1, nexp + 1) if divisible(sets[i], B, p ** t, phi)}
                    SB = {t for t in range(1, nexp + 1) if divisible(sets[j], B, p ** t, phi)}
                    ok("exact", SA | SB == set(range(1, nexp + 1)) and not (SA & SB) and len(SA) == nexp // 2
                       and len(SB) == nexp // 2, "cyclotomic partition on tiling edge")
        print("C4: Z/%d: %d normalized %d-subsets, %d tiling pairs, 0 pairwise-tiling triples; every tiling pair "
              "splits the cyclotomic factors Phi_%d^t between the two sets" % (B, len(sets), s, edges, p))


# ---------------------------------------------------------------------------------------------
# Section D. Slice heads  y_S = u + v|_S
# ---------------------------------------------------------------------------------------------

def popcount(n):
    return bin(n).count("1")


def dec_pair(q):
    """Decimal string (4 digits, truncated) of a nonnegative Fraction, for display only."""
    n = (q.numerator * 10 ** 4) // q.denominator
    return "%d.%04d" % (n // 10 ** 4, n % 10 ** 4)


def section_D():
    banner("D. Slice heads: recovery lemma, Walsh family, non-periodic masks")
    g = Lcg(77)
    # D1: recovery lemma  (v digits on S_i symmetric-difference recovered from out window and borrow)
    checks = 0
    for b in (2, 3, 4):
        for P in (2, 3, 4):
            for _ in range(60):
                Si = {x for x in range(P) if g.nxt(2)}
                Sj = {x for x in range(P) if g.nxt(2)}
                M = 3 * P
                v = [g.nxt(b) for _ in range(M)]
                ti = [v[n] if (n % P) in Si else 0 for n in range(M)]
                tj = [v[n] if (n % P) in Sj else 0 for n in range(M)]
                Ti, Tj = val(ti, b), val(tj, b)
                out = digs(Ti - Tj, b, M)
                # true borrow entering position n (0-indexed digit n) from the right
                def kin(n):
                    # kappa_{n+1} in 1-indexed notation: floor({b^{n+1} Ti} - {b^{n+1} Tj}) with n+1 digits consumed
                    fi = frac(Ti * b ** (n + 1))
                    fj = frac(Tj * b ** (n + 1))
                    return (fi - fj).numerator // (fi - fj).denominator
                for end in range(M - 1, M - 1 - 3, -1):
                    for L in (1, 2, 3):
                        start = end - L + 1
                        if start < 0:
                            continue
                        kap = kin(end)
                        for pos in range(end, start - 1, -1):
                            inI = (pos % P) in Si
                            inJ = (pos % P) in Sj
                            eps = (1 if inI and not inJ else (-1 if inJ and not inI else 0))
                            if eps == 1:
                                rec = (out[pos] - kap) % b
                                ok("exact", rec == v[pos], "recover +")
                                D = rec
                            elif eps == -1:
                                rec = (kap - out[pos]) % b
                                ok("exact", rec == v[pos], "recover -")
                                D = -rec
                            else:
                                ok("exact", out[pos] == kap % b, "zero position")
                                D = 0
                            kap = (D + kap) // b
                            checks += 1
    print("D1: recovery lemma (v on S_i triangle S_j from out-window + one borrow): %d position checks" % checks)

    # D2: Walsh family: 2^k sets of Z/2^k, pairwise symmetric difference exactly half
    for k in range(1, 6):
        Pn = 1 << k
        sets = [frozenset(x for x in range(Pn) if popcount(a & x) % 2 == 1) for a in range(Pn)]
        for a, c in itertools.combinations(range(Pn), 2):
            ok("exact", 2 * len(sets[a] ^ sets[c]) == Pn, "Walsh half")
    print("D2: Walsh sets S_a={x: <a,x> odd}, k=1..5: 2^k sets of Z/2^k, every pair at symmetric-difference density exactly 1/2")

    # D3: nonperiodic Walsh sets S_gamma: discrepancy <= 2^{j} and mask-window count <= 8L
    for _ in range(40):
        j = g.nxt(6)
        gam = (1 << j) | (g.nxt(1 << 12) << (j + 1))
        Nmax = 1 << 12
        mask = [popcount(gam & n) % 2 for n in range(Nmax)]
        cnt = 0
        for n in range(Nmax):
            cnt += mask[n]
            ok("exact", abs(2 * cnt - (n + 1)) <= 2 ** (j + 1), "prefix discrepancy of S_gamma")
        for L in (3, 5, 8, 16):
            pats = {tuple(mask[n:n + L]) for n in range(Nmax - L)}
            ok("exact", len(pats) <= 8 * L, "mask complexity <= 8L (L=%d, got %d)" % (L, len(pats)))
    print("D3: S_gamma (gamma infinite-support type, truncated at 12 bits): prefix discrepancy <= 2^j, window patterns <= 8L")

    # D3b (GH-C2): ingredients of the simultaneous Borel-Cantelli / Weyl-sum argument of Theorem 6.2
    # (i) active count in every window: |2 count - L| <= 2^(j+2) with j = lowest set bit of gamma (aligned blocks of
    #     length 2^(j+1) are exactly balanced); (ii) the prefix [0, n) of S_gamma depends on at most 2n distinct
    #     low-bit patterns; (iii) the PAIR of masks (S_alpha, S_beta) has at most 32 L window patterns.
    nwin = 0
    for _ in range(40):
        j = g.nxt(6)
        gam = (1 << j) | (g.nxt(1 << 10) << (j + 1))
        Nn = 1 << 11
        mask = [popcount(gam & n) % 2 for n in range(Nn)]
        pre = [0]
        for x in mask:
            pre.append(pre[-1] + x)
        for L in (1, 3, 7, 16, 33, 100):
            for n0 in range(0, Nn - L):
                ok("exact", abs(2 * (pre[n0 + L] - pre[n0]) - L) <= 2 ** (j + 2), "window active count L/2 + O(2^j)")
                nwin += 1
    npre = 0
    for n in (5, 37, 100, 1000):
        top = 1 << (n - 1).bit_length()
        prefixes = {tuple(popcount(gm & i) % 2 for i in range(n)) for gm in range(top)}
        ok("exact", len(prefixes) <= 2 * n, "at most 2n distinct prefixes of the masks on [0,n)")
        npre += 1
    worst = 0
    for _ in range(40):
        j = g.nxt(5)
        ga = (1 << j) | (g.nxt(1 << 10) << (j + 1))
        gb = g.nxt(1 << 12) | 1
        Nn = 1 << 12
        ma = [popcount(ga & n) % 2 for n in range(Nn)]
        mb = [popcount(gb & n) % 2 for n in range(Nn)]
        for L in (3, 5, 8, 16):
            pats = {(tuple(ma[n:n + L]), tuple(mb[n:n + L])) for n in range(Nn - L)}
            ok("exact", len(pats) <= 32 * L, "pair of masks: at most 32 L window patterns (L=%d, got %d)" % (L, len(pats)))
            worst = max(worst, len(pats) * 16 // L)
    print("D3b: Theorem 6.2 ingredients: %d window active counts with |2 count - L| <= 2^(j+2); prefix classes <= 2n on %d sizes; "
          "pairs of masks have <= 32 L window patterns on 160 (pair, L) trials (largest ratio patterns/L about %d/16); "
          "finite verification of counting facts used in the proof, not of the continuum statement" % (nwin, npre, worst))

    # D4: u-window uniform given the rest => y = u + v|_S window bijective in u-window
    cnt = 0
    for b in (2, 3):
        for _ in range(80):
            P = 3
            S = {x for x in range(P) if g.nxt(2)}
            L, K = 2, 2
            n = L + K
            vv = [g.nxt(b) for _ in range(n)]
            a = [vv[i] if (i % P) in S else 0 for i in range(n)]
            ufut = [g.nxt(b) for _ in range(K)]
            outs = set()
            for uw in itertools.product(range(b), repeat=L):
                u = val(list(uw) + ufut, b)
                yv = u + val(a, b)
                outs.add(tuple(digs(yv, b, L)))
            ok("exact", len(outs) == b ** L, "y-window bijective in u-window")
            cnt += 1
    print("D4: for fixed v-window and fixed u-future, u-window -> y-window is a bijection: %d cases" % cnt)

    # D5 (GH-M2): all grid 3-point metrics (denominator 8), every admissible one realized by slice sets in Z/16
    adm = tot = 0
    for a1 in range(1, 9):
        for a2 in range(1, 9):
            for a3 in range(1, 9):
                d12, d13, d23 = Fraction(a1, 8), Fraction(a2, 8), Fraction(a3, 8)
                tot += 1
                if d12 + d13 + d23 > 2 or d12 > d13 + d23 or d13 > d12 + d23 or d23 > d12 + d13:
                    continue
                adm += 1
                l1 = (d12 + d13 - d23) * Fraction(1, 2)
                l2 = (d12 + d23 - d13) * Fraction(1, 2)
                l3 = (d13 + d23 - d12) * Fraction(1, 2)
                P = 16
                n1, n2, n3 = int(l1 * P), int(l2 * P), int(l3 * P)
                ok("exact", n1 + n2 + n3 <= P and l1 * P == n1 and l2 * P == n2 and l3 * P == n3, "cut sizes")
                pos = list(range(P))
                S1 = set(pos[:n1])
                S2 = set(pos[n1:n1 + n2])
                S3 = set(pos[n1 + n2:n1 + n2 + n3])
                ok("exact", Fraction(len(S1 ^ S2), P) == d12 and Fraction(len(S1 ^ S3), P) == d13
                   and Fraction(len(S2 ^ S3), P) == d23, "slice sets realize the 3-point metric")
    ok("exact", tot == 512 and adm > 0, "grid size")
    print("D5: ALL %d grid triples (denominator 8) enumerated: %d admissible (triangle inequality and perimeter <= 2), each realized exactly "
          "as |S_i triangle S_j|/16 by slice sets in Z/16; the earlier random-draw sample (200 draws) is replaced by this enumeration"
          % (tot, adm))
    # four points: a metric is realized iff it has a cut decomposition of total mass <= 1; here random decompositions with
    # rational weights n_T/16 (total <= 16) are realized and the metric is read off from the cuts
    pts = (0, 1, 2, 3)
    cuts = [frozenset(c) for r in (1, 2) for c in itertools.combinations(pts, r) if not (r == 2 and 0 not in c)]
    for _ in range(60):
        w = {T: g.nxt(5) for T in cuts}
        if sum(w.values()) > 16:
            continue
        sets = {i: set() for i in pts}
        posn = 0
        for T in cuts:
            blk = set(range(posn, posn + w[T]))
            posn += w[T]
            for i in pts:
                if i in T:
                    sets[i] |= blk
        for i, j in itertools.combinations(pts, 2):
            dij = Fraction(sum(w[T] for T in cuts if (i in T) != (j in T)), 16)
            ok("exact", Fraction(len(sets[i] ^ sets[j]), 16) == dij, "4-point cut decomposition realized by slice sets")
    # disjoint-set packing with RATIONAL delta: floor(2/delta) sets of density delta/2 with pairwise cost delta
    for dnum, dden, P in ((1, 2, 8), (1, 4, 16), (2, 5, 10), (3, 8, 16), (1, 3, 12)):
        delta = Fraction(dnum, dden)
        size = delta * P * Fraction(1, 2)
        if size.denominator != 1:
            continue
        size = int(size)
        mcount = (2 * dden) // dnum
        if mcount * size > P:
            continue
        sets = [set(range(i * size, (i + 1) * size)) for i in range(mcount)]
        for i, j in itertools.combinations(range(mcount), 2):
            ok("exact", Fraction(len(sets[i] ^ sets[j]), P) == delta, "packing pairwise cost delta")
    print("D5b: 4-point metrics given by cut decompositions of total mass <= 1 (rational weights n_T/16) and the disjoint-set packing "
          "family for rational delta are realized exactly; all of these have RATIONAL distances (fixed period), irrational delta is not covered")


# ---------------------------------------------------------------------------------------------
# Section E. Hall form / contrapolymatroid / weighted entropy inequality
# ---------------------------------------------------------------------------------------------

def submatrix(A, cols):
    return [[row[c] for c in cols] for row in A]


def nullspace_left(Asub):
    """Basis of {w : w^T Asub = 0} (rows of Asub index w)."""
    nrows = len(Asub)
    ncols = len(Asub[0]) if Asub and Asub[0] else 0
    # solve Asub^T w = 0
    M = [[Fraction(Asub[i][j]) for i in range(nrows)] for j in range(ncols)]
    pivcols = []
    rk = 0
    for c in range(nrows):
        piv = None
        for r in range(rk, len(M)):
            if M[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][c]
        M[rk] = [x * Fraction(pv.denominator, pv.numerator) for x in M[rk]]
        for r in range(len(M)):
            if r != rk and M[r][c] != 0:
                f = M[r][c]
                M[r] = [a - f * bb for a, bb in zip(M[r], M[rk])]
        pivcols.append(c)
        rk += 1
    free = [c for c in range(nrows) if c not in pivcols]
    basis = []
    for fcol in free:
        w = [Fraction(0)] * nrows
        w[fcol] = Fraction(1)
        for ri, pc in enumerate(pivcols):
            w[pc] = -M[ri][fcol]
        basis.append(w)
    return basis


def section_E():
    banner("E. Hall form: contrapolymatroid  d(V) >= r - rk(V^c);  weighted form = min-weight basis")
    mats = {
        "U(2,3) differences": [[1, -1, 0], [0, 1, -1]],
        "U(3,4) differences": [[1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1]],
        "disjoint pairs": [[1, -1, 0, 0], [0, 0, 1, -1]],
        "single row (1,-2,1)": [[1, -2, 1]],
        "mixed 3x5": [[1, -1, 0, 0, 0], [0, 1, -2, 1, 0], [0, 0, 0, 1, -1]],
        "star": [[1, -1, 0, 0, 0], [1, 0, -1, 0, 0], [1, 0, 0, -1, 0], [1, 0, 0, 0, -1]],
        "dense 2x5": [[2, -1, 0, -3, 2], [0, 1, 1, -1, -1]],
    }
    g = Lcg(5)
    for _ in range(6):
        mats["random %d" % _] = rand_zero_sum_matrix(g, 5, 2, 2)
    total = 0
    for name, A in mats.items():
        r = len(A)
        m = len(A[0])
        if rank_Q(A) != r:
            continue
        full = list(range(m))

        def rk(mask):
            cols = [c for c in full if mask >> c & 1]
            return rank_Q(submatrix(A, cols)) if cols else 0
        RK = {mask: rk(mask) for mask in range(1 << m)}
        allm = (1 << m) - 1
        Gf = {V: r - RK[allm ^ V] for V in range(1 << m)}
        # E1: g(V) = dim{ w : w^T A supported in V }  (independent nullspace computation)
        for V in range(1 << m):
            Vc = [c for c in full if not (V >> c & 1)]
            if Vc:
                basis = nullspace_left(submatrix(A, Vc))
            else:
                basis = [[Fraction(1 if i == j else 0) for j in range(r)] for i in range(r)]
            for w in basis:
                wa = [sum(w[i] * A[i][c] for i in range(r)) for c in full]
                ok("exact", all(wa[c] == 0 for c in Vc), "w^T A supported in V")
            ok("exact", len(basis) == Gf[V], "r_V = dim left-kernel = r - rk(V^c) in %s" % name)
        # E2: g supermodular, rk submodular
        for V in range(1 << m):
            for W in range(1 << m):
                ok("exact", Gf[V | W] + Gf[V & W] >= Gf[V] + Gf[W], "g supermodular")
        # E3: bases satisfy the contrapolymatroid inequalities with sum = r
        bases = [S for S in range(1 << m) if popcount(S) == r and RK[S] == r]
        ok("exact", len(bases) > 0, "bases exist")
        for S in bases:
            for V in range(1 << m):
                ok("exact", popcount(S & V) >= Gf[V], "indicator of a base in contrapolymatroid")
        # E4: greedy min-weight basis equals brute force; Abel-summation inequality for dominating d
        for _t in range(25):
            th = [g.nxt(10) for _ in range(m)]
            order = sorted(range(m), key=lambda i: (th[i], i))
            chosen, mask = [], 0
            for i in order:
                if RK[mask | (1 << i)] > RK[mask]:
                    mask |= 1 << i
                    chosen.append(i)
            gw = sum(th[i] for i in chosen)
            bw = min(sum(th[i] for i in range(m) if S >> i & 1) for S in bases)
            ok("exact", gw == bw, "greedy = brute-force min-weight basis")
            # random feasible d: convex combination of base indicators (+ nonnegative slack)
            wts = [g.nxt(5) for _ in bases]
            if sum(wts) == 0:
                wts[0] = 1
            tot = sum(wts)
            d = [Fraction(0)] * m
            for wgt, S in zip(wts, bases):
                for i in range(m):
                    if S >> i & 1:
                        d[i] += Fraction(wgt, tot)
            d = [d[i] + Fraction(g.nxt(3), 4) for i in range(m)]
            for V in range(1 << m):
                ok("exact", sum(d[i] for i in range(m) if V >> i & 1) >= Gf[V], "dominating d feasible")
            ok("exact", sum(th[i] * d[i] for i in range(m)) >= bw, "sum theta_i d_i >= min-weight basis")
        total += 1
        print("E: %-22s r=%d m=%d  %d bases  contrapolymatroid, supermodularity, left-kernel dimension, "
              "greedy=brute-force: verified" % (name, r, m, len(bases)))
    ok("exact", total >= 6, "enough matrices")


# ---------------------------------------------------------------------------------------------
# Section F. Sharpness: equality construction, and the periodic position-class model
# ---------------------------------------------------------------------------------------------

def section_F():
    banner("F. Sharpness of the entropy-rank bound")
    g = Lcg(99)
    cnt = 0
    for A in ([[1, -1, 0], [0, 1, -1]], [[1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1]],
              [[1, -1, 0, 0, 0], [0, 1, -2, 1, 0], [0, 0, 0, 1, -1]], [[2, -1, 0, -3, 2], [0, 1, 1, -1, -1]]):
        r, m = len(A), len(A[0])
        for S in itertools.combinations(range(m), r):
            AS = submatrix(A, list(S))
            AS = [[A[k][c] for c in S] for k in range(r)]
            if det_Q(AS) == 0:
                continue
            for _ in range(5):
                t = [Fraction(g.nxt(1000), 1000) for _ in range(r)]
                x = Fraction(g.nxt(1000), 1000)
                inv = inv_Q(AS)
                zS = [-s for s in matvec(inv, t)]
                z = [Fraction(0)] * m
                for idx, c in enumerate(S):
                    z[c] = zS[idx]
                y = [x - zi for zi in z]
                Ay = [sum(A[k][i] * y[i] for i in range(m)) for k in range(r)]
                ok("exact", Ay == t, "Ay = t exactly")
                cnt += 1
    print("F1: for every full-rank A and every nonsingular r x r column set S: z_S = -A_S^{-1} t gives A y = t exactly "
          "(%d checks); only r columns carry nonzero tails" % cnt)

    # F2: periodic position classes, A = U(2,3), b in {2,3,5}: window map is a bijection onto Y-windows
    A = [[1, -1, 0], [0, 1, -1]]
    classes = [(0, 1), (0, 2), (1, 2)]   # column sets, all with unimodular minors
    invs = []
    for S in classes:
        invs.append(inv_Q([[A[k][c] for c in S] for k in range(2)]))
    pos_checked = 0
    for b in (2, 3, 5):
        for rho in range(3):
            for _tail in range(4):
                W = {2: 3, 3: 3, 5: 2}[b]
                tail = [[g.nxt(b) for _ in range(3)] for _ in range(4)]
                outs = set()
                for seeds in itertools.product(itertools.product(range(b), repeat=2), repeat=W):
                    z = [[0] * (W + 4) for _ in range(3)]
                    for p in range(W + 4):
                        S = classes[(rho + p) % 3]
                        if p < W:
                            tau = seeds[p]
                        else:
                            tau = (tail[p - W][0], tail[p - W][1])
                        zv = [-s for s in matvec(invs[(rho + p) % 3], list(tau))]
                        for idx, c in enumerate(S):
                            z[c][p] = int(zv[idx]) % b if zv[idx].denominator == 1 else None
                    zr = [val(z[i], b) for i in range(3)]
                    Y = [sum(A[k][i] * (-zr[i]) for i in range(3)) for k in range(2)]
                    outs.add(tuple(tuple(digs(Yk, b, W)) for Yk in Y))
                    pos_checked += 1
                ok("exact", len(outs) == b ** (2 * W), "window of Ay bijective in seed window (b=%d rho=%d)" % (b, rho))
    print("F2: A=U(2,3), classes {01,02,12} cycling: for every fixed tail the 2-vector window of A y is a bijection "
          "of the b^(2W) seeds (b=2,3,5; %d seed evaluations): the equality profile d=(2/3,2/3,2/3)" % pos_checked)


# ---------------------------------------------------------------------------------------------
# Section G. Deficit theorem model (rational relation => joint deficit)
# ---------------------------------------------------------------------------------------------

def section_G():
    banner("G. Joint-entropy deficit of a circuit (rational relation among components)")
    b, M = 2, 7
    for L, thr in ((3, 3 * b ** 6),):
        win = set()
        for k1 in range(b ** M):
            d1 = digs(Fraction(k1, b ** M), b, M)
            for k2 in range(b ** M):
                t1 = Fraction(k1, b ** M)
                t2 = Fraction(k2, b ** M)
                d2 = digs(t2, b, M)
                d3 = digs(-(t1 + t2), b, M)
                for p in range(M - L + 1):
                    win.add((tuple(d1[p:p + L]), tuple(d2[p:p + L]), tuple(d3[p:p + L])))
        ok("exact", len(win) <= thr, "joint support of circuit triple <= 3 b^(2L)")
        ok("exact", len(win) < b ** (3 * L), "strict deficit")
    print("G: circuit (g1, g2, -(g1+g2)), b=2, L=3, all 2^14 seed pairs, all starts: joint support %d <= 3*b^(2L)=%d < b^(3L)=%d "
          "(a finite support computation for this one circuit; it does not impose equality Dim_J = k-1 on arbitrary circuits)"
          % (len(win), 3 * b ** 6, b ** 9))
    # G2 (GH-C5): w = (alpha, -alpha) with alpha deterministic, binary ones only at factorial positions after the first digit:
    # neither singleton is rational, yet the joint windows are few (the joint upper dimension is 0 < k - 1 = 1)
    nn = 900
    dsA = [0] * nn
    for f in (2, 6, 24, 120, 720):
        dsA[f - 1] = 1
    A = Fraction(sum(d * 2 ** (nn - 1 - i) for i, d in enumerate(dsA)), 2 ** nn)
    nd = digs(1 - A, 2, nn)
    for L in (4, 6, 8, 10):
        wins = {(tuple(dsA[i:i + L]), tuple(nd[i:i + L])) for i in range(nn - L - 20)}
        ok("exact", len(wins) <= 2 * L + 6, "factorial example: joint windows of (alpha, -alpha) are O(L), L=%d got %d" % (L, len(wins)))
        ok("exact", len(wins) < 2 ** (2 * L), "joint support far below b^(2L)")
    print("G2: w = (alpha, -alpha), alpha with ones only at binary positions 2, 6, 24, 120, 720 (a 900-digit prefix of a factorial-position number): "
          "joint L-windows number at most 2L+6 for L = 4, 6, 8, 10 (against b^(2L)): Dim_J can be far below k-1 = 1 for a circuit; "
          "equality needs a (k-1)-subtuple joint-normality hypothesis")


# ---------------------------------------------------------------------------------------------
# Section H. Rational-coefficient transfer
# ---------------------------------------------------------------------------------------------

def section_H():
    banner("H. Rational-coefficient entropy transfer")
    g = Lcg(404)
    # H1: finite-lookahead / phase formula for rational coefficients
    cases = 0
    circ = 0
    for _ in range(60):
        b = (2, 3)[g.nxt(2)]
        Mtot = 36
        qs = (1, 2, 3, 5, 7, 11, 12, 13)
        c = []
        for m in range(Mtot):
            q = qs[g.nxt(len(qs))]
            a = g.nxt(2 * 3 * q + 1) - 3 * q      # |c| <= 3
            c.append(Fraction(a, q))
        Cb = 3
        K0 = 1
        while Fraction(Cb, (b - 1) * b ** K0) + Fraction(1, b ** K0) >= Fraction(1, 2):
            K0 += 1
        z = sum(c[m] * Fraction(1, b ** (m + 1)) for m in range(Mtot))
        for L in (1, 2, 3):
            for n in range(0, 12):
                theta = frac(sum(c[mm - 1] * Fraction(b ** (n - mm)) for mm in range(1, n + 1)))
                s_n = sum(c[n + j - 1] * Fraction(1, b ** j) for j in range(1, Mtot - n + 1))
                true_int = (b ** L * (theta + s_n)).numerator // (b ** L * (theta + s_n)).denominator
                Th = (b ** (L + K0) * theta).numerator // (b ** (L + K0) * theta).denominator
                phi0 = Fraction(Th, b ** (L + K0)) + sum(c[n + j - 1] * Fraction(1, b ** j) for j in range(1, L + K0 + 1))
                base_int = (b ** L * phi0).numerator // (b ** L * phi0).denominator
                ok("exact", abs(true_int - base_int) <= 1, "phase formula: window within 1 of base (b=%d,L=%d,n=%d)" % (b, L, n))
                # the actual digits of {b^n z} are digits of frac(theta+s_n)
                dw = digs(z * b ** n, b, L)
                ok("exact", true_int % (b ** L) == sum(d * b ** (L - 1 - i) for i, d in enumerate(dw)), "window = floor(b^L x) mod b^L")
                # GH-C4 reverse inequality: the output L-window W and the coefficient window of length L+K0 confine the
                # past phase theta_n, ON THE CIRCLE, to an interval of length <= 2 b^-L, which meets at most 2 b^K0 + 2
                # cylinders of length L+K0 (also across the seam 0 = 1); only the length-L output window is used.
                Wv = sum(d * b ** (L - 1 - i) for i, d in enumerate(dw))
                sp = sum(c[n + j - 1] * Fraction(1, b ** j) for j in range(1, L + K0 + 1))
                tb = Fraction(Cb, (b - 1) * b ** (L + K0))
                lo_i = Fraction(Wv, b ** L) - sp - tb
                hi_i = Fraction(Wv + 1, b ** L) - sp + tb
                ok("exact", hi_i - lo_i <= Fraction(2, b ** L), "circle interval has length <= 2 b^-L")
                Bq = b ** (L + K0)
                ks = range((lo_i * Bq).numerator // (lo_i * Bq).denominator, (hi_i * Bq).numerator // (hi_i * Bq).denominator + 1)
                ok("exact", len(ks) <= 2 * b ** K0 + 2, "interval meets at most 2 b^K0 + 2 cylinders of length L+K0")
                ok("exact", any((t - Th) % Bq == 0 for t in ks), "the true phase cylinder is among them (mod 1)")
                circ += 1
                cases += 1
    print("H1: phase/lookahead formula (Theorem 7.1) with rational coefficients |c|<=3: %d cases; window integer within 1 of "
          "the value computed from (c-window of length L+K0, leading L+K0 digits of the past phase); %d circle-interval checks "
          "(interval length <= 2 b^-L, at most 2 b^K0 + 2 phase cylinders, true cylinder included)" % (cases, circ))
    # H1b (GH-C4): with c_n = theta_n - b theta_(n-1), theta_0 = 0, the exact past phases are the prescribed theta_n and the
    # series telescopes to 0; so the outer phase limit of Theorem 7.1 can fail to exist (limsup/liminf over L only).
    ntel = 0
    for bb in (2, 3):
        for _ in range(30):
            thetas = [Fraction(0)] + [Fraction(g.nxt(bb ** 20), bb ** 20) for _ in range(40)]
            cs = [thetas[n] - bb * thetas[n - 1] for n in range(1, 41)]
            ok("exact", all(-bb < cc < 1 for cc in cs), "coefficients bounded")
            for n in range(1, 41):
                ok("exact", sum(cs[m - 1] * bb ** (n - m) for m in range(1, n + 1)) == thetas[n], "past phase equals theta_n")
                ok("exact", sum(cs[m - 1] * Fraction(1, bb ** m) for m in range(1, n + 1)) == thetas[n] * Fraction(1, bb ** n),
                   "partial sums telescope to theta_n b^-n -> 0")
                ntel += 1
    print("H1b: c_n = theta_n - b theta_(n-1): bounded coefficients, exact past phase theta_n, partial sums theta_n b^-n -> 0 "
          "(%d checks): the series is 0 while the phase laws are arbitrary, so the displayed outer phase limit need not exist" % ntel)

    # H2: b-adic delay lattice = integer-coefficient series after re-indexing
    for _ in range(100):
        b = (2, 3, 10)[g.nxt(3)]
        Mn = 30
        a = [g.nxt(5) - 2 for _ in range(Mn)]
        kd = [g.nxt(4) for _ in range(Mn)]
        Dn = 7
        z = sum(Fraction(a[m], Dn * b ** kd[m]) * Fraction(1, b ** (m + 1)) for m in range(Mn))
        cp = {}
        for m in range(Mn):
            cp[m + 1 + kd[m]] = cp.get(m + 1 + kd[m], 0) + a[m]
        z2 = Fraction(1, Dn) * sum(Fraction(v, b ** p) for p, v in cp.items())
        ok("exact", z == z2, "delay re-indexing identity")
    print("H2: z = sum a_m D^{-1} b^{-(m+k_m)} = D^{-1} sum c'_p b^{-p} (b-adic delay lattice): 100 exact re-indexing identities "
          "with delays only up to 3; this tests the finite reindexing identity, it does not certify the infinite examples "
          "(Beatty or square-root delays)")
    # entropy chain H(z-window) <= H(c'-window) + log(2C+1) for integer coefficient series
    cases = 0
    for _ in range(120):
        b = (2, 3)[g.nxt(2)]
        C = 1 + g.nxt(4)
        M = 14
        cc = [g.nxt(2 * C + 1) - C for _ in range(M)]
        # series sum_{n=1}^M cc_n b^{-n}  (terminating); digits of frac
        zval = sum(Fraction(cc[n], b ** (n + 1)) for n in range(M))
        dz = digs(zval, b, M + 6)
        for L in (1, 2, 3):
            starts = range(0, M - L)
            cz = joint_counts([dz], L, starts)
            cc_counts = {}
            for s in starts:
                w = tuple(cc[s:s + L])
                cc_counts[w] = cc_counts.get(w, 0) + 1
            ok("exact", ent_le(cz, list(cc_counts.values()), 2 * C + 1, len(starts)),
               "E(z) <= (2C+1)^N E(c) (Theorem 8.1 of Phase 38)")
            cases += 1
    print("H3: finite-window E(z) <= (2C+1)^N E(c) for bounded integer-coefficient series: %d cases" % cases)
    # H4: Renyi-1/2 representative budget  exp(H) <= (sum sqrt(pi_g))^2  with perfect-square counts
    cases = 0
    for _ in range(300):
        k = 2 + g.nxt(4)
        s = [1 + g.nxt(5) for _ in range(k)]
        cnts = [x * x for x in s]
        N = sum(cnts)
        S = sum(s)
        num, den = expent(cnts)       # exp(N H) = num/den
        # (sum sqrt(pi))^2 = S^2/N ;  exp(N H) <= (S^2/N)^N
        ok("encl", num * N ** N <= den * S ** (2 * N), "exp(H) <= (sum sqrt pi)^2")
        cases += 1
    print("H4: Renyi-1/2 budget  exp(H(pi)) <= (sum_g sqrt(pi_g))^2  on %d count vectors with square counts (exact)" % cases)
    # H5: the CR-07 type coefficient 1/n: all windows distinct (coefficient entropy log N)
    for L in (1, 2, 3):
        for N in (200, 1000):
            seq = [Fraction(1, n) for n in range(1, N + L + 1)]
            wins = {tuple(seq[i:i + L]) for i in range(N)}
            ok("exact", len(wins) == N, "coefficients 1/n have N distinct L-windows")
    print("H5: coefficient windows of c_n = 1/n are pairwise distinct (empirical window entropy = log N): the Theorem-7.1 "
          "coefficient-entropy bound is vacuous for CR-07 tails")
    # H5b (GH-M4): subtracting a fixed ray head zeros O(log N) coefficients only; N - O(log N) distinct singleton values remain
    rows5 = []
    for N in (200, 1000, 3000):
        zeroed = {m * 3 ** j for m in (1, 2, 4) for j in range(0, 20) if m * 3 ** j <= N}
        vals5 = {Fraction(0) if n in zeroed else Fraction(1, n) for n in range(1, N + 1)}
        ok("exact", len(vals5) == N - len(zeroed) + 1, "distinct singleton values after zeroing a fixed ray head")
        ok("exact", len(zeroed) <= 3 * (N.bit_length()), "the zeroed set has O(log N) elements")
        rows5.append((N, len(zeroed), len(vals5)))
    print("H5b: zeroing the fixed ray head {1,2,4} x 3^j in c_n = 1/n leaves N - O(log N) distinct singleton values %s "
          "(N, zeroed, distinct): the window entropies still diverge, so hat h(c) = infinity" % (rows5,))


# ---------------------------------------------------------------------------------------------
# Section I. Splice boundary lemma
# ---------------------------------------------------------------------------------------------

def section_I():
    banner("I. Splice boundary lemma (Theorem 6.3)")
    g = Lcg(31337)
    cases = 0
    exc = 0
    for _ in range(3000):
        b = (2, 3, 4)[g.nxt(3)]
        M = 14
        ak = [g.nxt(b) for _ in range(M)]
        aj = [g.nxt(b) for _ in range(M)]
        aj2 = [g.nxt(b) for _ in range(M)]
        s = 3 + g.nxt(M - 5)
        y = aj[:s] + aj2[s:]
        Y, Aj, Ak = val(y, b), val(aj, b), val(ak, b)
        R1 = digs(Y - Ak, b, M)
        R2 = digs(Aj - Ak, b, M)
        D = [aj[n] - ak[n] for n in range(M)]
        m0 = max([n for n in range(s) if D[n] != 0], default=-1)
        if m0 >= 0 and R1[m0] != R2[m0]:
            exc += 1
        for n in range(0, m0):
            ok("exact", R1[n] == R2[n], "outputs agree strictly left of the last nonzero difference digit")
        for n in range(m0 + 1, s):
            ok("exact", R1[n] in (0, b - 1) and R2[n] in (0, b - 1), "constant 0/(b-1) run")
            ok("exact", R1[n] == R1[m0 + 1] and R2[n] == R2[m0 + 1], "run is constant")
        cases += 1
    print("I: %d random (b, a_k, a_j, a_j', splice) cases: (y - a_k) and (a_j - a_k) have equal digits left of the last "
          "nonzero difference digit before the splice, and constant 0 / (b-1) runs after it; the digit AT that last nonzero "
          "position differs in %d of the cases, so it is counted among the exceptional positions (one per block, bounding the "
          "changed window mass by O(J L / N))" % (cases, exc))

    # I2 (GH-C3): fixed rational translate of a de Bruijn orbit.  The cyclic de Bruijn word of order n has exactly uniform
    # window laws for L <= n; after subtracting the fixed rational a_k = 1/3 (period 2) the fixed-L window law is still
    # supported on all words and its maximal relative deviation from uniform is measured below (it is small for n = 10, 12 and not monotone at small n), consistent with f(L) -> 1 for fixed L.
    def debruijn(k, n):
        aa = [0] * (k * n)
        seq = []

        def db(t, pp):
            if t > n:
                if n % pp == 0:
                    seq.extend(aa[1:pp + 1])
            else:
                aa[t] = aa[t - pp]
                db(t + 1, pp)
                for jj in range(aa[t - pp] + 1, k):
                    aa[t] = jj
                    db(t + 1, t)
        db(1, 1)
        return seq
    devs = []
    for nn in (6, 8, 10, 12):
        sq = debruijn(2, nn)
        Pp = len(sq)
        ok("exact", Pp == 2 ** nn, "de Bruijn period")
        for L in range(1, nn + 1):
            cnt0 = {}
            for i in range(Pp):
                w = tuple(sq[(i + t) % Pp] for t in range(L))
                cnt0[w] = cnt0.get(w, 0) + 1
            ok("exact", len(cnt0) == 2 ** L and set(cnt0.values()) == {Pp // 2 ** L}, "de Bruijn window laws exactly uniform for L <= n")
        aj = Fraction(sum(d * 2 ** (Pp - 1 - i) for i, d in enumerate(sq)), 2 ** Pp - 1)
        xx = aj - Fraction(1, 3)
        dd = digs(xx, 2, 2 * Pp)
        dev = Fraction(0)
        for L in (1, 2, 3):
            cnt = {}
            for i in range(Pp):
                w = tuple(dd[i:i + L])
                cnt[w] = cnt.get(w, 0) + 1
            ok("exact", len(cnt) == 2 ** L, "translated orbit still has every word of length L (n=%d, L=%d)" % (nn, L))
            for v in cnt.values():
                dev = max(dev, abs(Fraction(v * 2 ** L, Pp) - 1))
        devs.append((nn, dev))
    ok("exact", devs[-1][1] <= Fraction(1, 4), "max relative deviation of the 1/3-translate at n = 12 and L <= 3")
    print("I2: de Bruijn orbits of order n = 6, 8, 10, 12 (period 2^n): exact uniform window laws for L <= n; translated by the fixed "
          "rational 1/3 the window law (L <= 3) keeps full support with max relative deviation from uniform %s (n, deviation) - "
          "finite measurement of the fixed-L behaviour used to refute (U) on these representatives"
          % ([(n, dec_pair(d)) for n, d in devs],))


# ---------------------------------------------------------------------------------------------
# Section J. Multi-axis cancellation identity (H4)
# ---------------------------------------------------------------------------------------------

def section_J():
    banner("J. Multi-axis inclusion-exclusion identity (collective cancellation, formal)")
    # Q_m(q) = sum_{j in N^s} q^{m p^j}/(m p^j).  Claim: sum_{J subset [s]} (-1)^{|J|} Q_m(q^{p_J})/p_J = q^m/m.
    # The coefficient of q^n in Q_m(q^e)/e is 1/n if n = e * m * prod p_i^{j_i} (j_i >= 0), else 0.
    Nmax = 400
    checked = 0
    for primes in ((3,), (3, 5), (3, 5, 7), (2, 3), (3, 5, 11)):
        for m in range(1, 9):
            if any(m % p == 0 for p in primes):
                continue
            for n in range(1, Nmax + 1):
                tot = Fraction(0)
                for r in range(len(primes) + 1):
                    for J in itertools.combinations(primes, r):
                        e = 1
                        for p in J:
                            e *= p
                        sign = -1 if r % 2 else 1
                        if n % (e * m) == 0:
                            n3 = n // (e * m)
                            for p in primes:
                                while n3 % p == 0:
                                    n3 //= p
                            if n3 == 1:
                                tot += sign * Fraction(1, n)
                expect = Fraction(1, m) if n == m else Fraction(0)
                ok("exact", tot == expect, "multi-axis identity primes=%s m=%d n=%d" % (primes, m, n))
                checked += 1
    print("J: sum_{J subset of axes}(-1)^|J| Q_m(q^{p_J})/p_J = q^m/m, coefficientwise through degree %d "
          "(axes {3},{3,5},{3,5,7},{2,3},{3,5,11}; m<=8): %d coefficient checks" % (Nmax, checked))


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
    section_I()
    section_J()
    print("\nSUMMARY: %d [exact] + %d [finite] + %d [encl] checks passed; zero floats; exit 0"
          % (COUNT["exact"], COUNT["finite"], COUNT["encl"]))


if __name__ == "__main__":
    main()
