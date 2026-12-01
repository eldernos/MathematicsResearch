"""Phase 37 Wave I (Sonnet), Tracks I and K: exact checks for notes/phase37/w1-cyclotomic-transfer-sonnet.md.

Everything is Python integers and fractions.Fraction (no floating point).  Every check audits a
finite instance of a statement proved in the note.  Such checks are Finite certificate evidence
only; the asymptotic statements rest on the written proofs and the kernel inputs named there.
Sections that report a *finite measurement* say so and assert only loose, stated tolerances.

Run with no arguments for all sections, or pass section names (C1 ... C9).
"""

from __future__ import annotations

import importlib.util
import itertools
import os
import random
import sys
from fractions import Fraction as F
from math import ceil, floor, gcd

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "p36", os.path.join(_HERE, "phase36_spectra_transfer_sonnet.py"))
p36 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(p36)
Family, realize, theta, mult_order = p36.Family, p36.realize, p36.theta, p36.mult_order


# ---------------------------------------------------------------------------
# helpers: de Bruijn cycles, rational orbits, discrepancy of finite point sets
# ---------------------------------------------------------------------------

def de_bruijn(b: int, L: int) -> list[int]:
    """Standard Lyndon-word construction of a de Bruijn cycle of order L over {0..b-1}."""
    a = [0] * (b * L)
    seq: list[int] = []

    def db(t, p):
        if t > L:
            if L % p == 0:
                seq.extend(a[1:p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, b):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    return seq


def cycle_value(b: int, word: list[int]) -> F:
    """The rational 0.(word)^infinity in base b."""
    n = 0
    for d in word:
        n = n * b + d
    return F(n, b ** len(word) - 1)


def orbit_points(b: int, r: F) -> list[F]:
    """Periodic part of the orbit of r under T_b (sorted, distinct)."""
    seen, x = [], r % 1
    while x not in seen:
        seen.append(x)
        x = (b * x) % 1
    return sorted(seen[seen.index(x):])


def digits(b: int, x: F, n: int) -> list[int]:
    """First n base-b digits of x in [0,1) (exact)."""
    out = []
    for _ in range(n):
        x *= b
        d = floor(x)
        out.append(d)
        x -= d
    return out


def disc_points(pts: list[F]) -> F:
    """Exact arc/interval discrepancy sup_I |#I/N - |I|| of N points on the circle, all endpoint
    types: 1/N + max_i g_i - min_i g_i with g_i = x_(i) - i/N for the sorted points x_(i)."""
    xs = sorted(p % 1 for p in pts)
    N = len(xs)
    g = [x - F(i, N) for i, x in enumerate(xs)]
    return F(1, N) + max(g) - min(g)


def word_freq_cycle(b: int, cyc: list[int], ell: int, step: int = 1, offset: int = 0):
    """Frequencies of ell-words at positions offset, offset+step, ... over one full period."""
    pi = len(cyc)
    cnt: dict[tuple, int] = {}
    tot = 0
    for i in range(offset % pi, pi * step, step):
        w = tuple(cyc[(i + t) % pi] for t in range(ell))
        cnt[w] = cnt.get(w, 0) + 1
        tot += 1
    return {w: F(c, tot) for w, c in cnt.items()}


# ---------------------------------------------------------------------------
# C1. de Bruijn rationals: orbit geometry, word laws, alignment
# ---------------------------------------------------------------------------

def C1():
    print("C1: de Bruijn rationals r_L, orbit geometry, window laws, power-radix alignment")
    cases = [(2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (4, 2), (5, 1)]
    for b, L in cases:
        cyc = de_bruijn(b, L)
        pi = b ** L
        assert len(cyc) == pi
        words = {tuple(cyc[(i + t) % pi] for t in range(L)) for i in range(pi)}
        assert len(words) == pi  # every L-word exactly once
        r = cycle_value(b, cyc)
        orb = orbit_points(b, r)
        assert len(orb) == pi and gcd(r.denominator, b) == 1 and r.denominator > 1
        # no orbit point is a b-adic rational; distance to 0 is at least 1/(b^pi - 1)
        assert all(gcd(x.denominator, b) == 1 and 0 < x < 1 for x in orb)
        assert min(min(x, 1 - x) for x in orb) >= F(1, b ** pi - 1)
        # length <= L : exactly uniform; length L+1: exactly b^L words, each of frequency b^-L
        for ell in range(1, L + 1):
            fr = word_freq_cycle(b, cyc, ell)
            assert len(fr) == b ** ell and set(fr.values()) == {F(1, b ** ell)}
        fr = word_freq_cycle(b, cyc, L + 1)
        assert len(fr) == b ** L and set(fr.values()) == {F(1, b ** L)}
        # L-window uniformity is exactly: each length-L cylinder holds one orbit point
        for w in itertools.product(range(b), repeat=L):
            lo = sum(d * F(1, b ** (i + 1)) for i, d in enumerate(w))
            assert sum(1 for x in orb if lo <= x < lo + F(1, b ** L)) == 1
        D = disc_points(orb)
        assert F(1, b ** L) <= D <= F(2, b ** L), (b, L, D)
    print("  %d (b,L) cases: every L-word once, no b-adic orbit point, boundary distance >= 1/(b^pi-1),"
          " L-cylinders hold one point each, b^-L <= D(nu) <= 2 b^-L" % len(cases))
    cyc = de_bruijn(2, 2)
    assert cyc == [0, 0, 1, 1] and cycle_value(2, cyc) == F(1, 5)
    assert disc_points(orbit_points(2, F(1, 5))) == F(2, 5)
    print("  worked example b=2, L=2: cycle 0011, r=1/5, D(nu)=2/5")

    # Alignment: base b^s digits are aligned s-blocks.  Plain de Bruijn: uniform iff gcd(s,b)=1.
    for b, L in ((2, 3), (3, 2), (2, 4)):
        cyc = de_bruijn(b, L)
        for s in range(1, L + 1):
            for q in range(1, L // s + 1):
                fr = word_freq_cycle(b, cyc, s * q, step=s)
                uniform = len(fr) == b ** (s * q) and len(set(fr.values())) == 1
                assert uniform == (gcd(s, b) == 1), (b, L, s, q, uniform)
    fr = word_freq_cycle(2, de_bruijn(2, 2), 2, step=2)
    assert fr == {(0, 0): F(1, 2), (1, 1): F(1, 2)}  # base-4 digits of the 0011 cycle: only 0 and 3
    print("  plain de Bruijn: base-b^s order-q uniformity (sq<=L) holds iff gcd(s,b)=1;"
          " b=2,L=2,s=2 gives base-4 digits {0:1/2, 3:1/2}")
    # Aligned variant: expand a base-B de Bruijn cycle (B = b^s, order q) into base b.
    for b, s, q in ((2, 2, 2), (2, 2, 3), (2, 3, 2), (3, 2, 2)):
        B = b ** s
        cycB = de_bruijn(B, q)
        cyc = [(blk // b ** (s - 1 - t)) % b for blk in cycB for t in range(s)]
        assert len(cyc) == s * len(cycB)
        frB = word_freq_cycle(b, cyc, s * q, step=s)
        assert len(frB) == B ** q and set(frB.values()) == {F(1, B ** q)}
        top = s * (q - 1) + 1
        for ell in range(1, top + 1):
            fr = word_freq_cycle(b, cyc, ell)
            assert len(fr) == b ** ell and set(fr.values()) == {F(1, b ** ell)}, (b, s, q, ell)
    print("  aligned variant (base-b^s de Bruijn of order q expanded): base-b^s order-q normal and"
          " base-b order s(q-1)+1 normal for (b,s,q) in {(2,2,2),(2,2,3),(2,3,2),(3,2,2)}")


# ---------------------------------------------------------------------------
# C2. Direct simulation of x = U + r_L  (finite measurement + exact cell checks)
# ---------------------------------------------------------------------------

def x_frac(sim, r: F, n: int) -> F:
    """{b^n (U + r)} up to the truncation of U (error < b^(n-E))."""
    b = sim.fam.b
    return (sim.frac(n) + (b ** n * r) % 1) % 1


def C2():
    print("C2: simulation of x = U + r_L (p=3, b=2, weights (3,1) on exponents (1,2); pair (1/4,1/2))")
    fam = Family(3, 2, {1: 3, 2: 1})
    assert sorted(fam.R) == [3, 4, 5] and fam.dim_pair() == (F(1, 4), F(1, 2))
    b, p = 2, 3
    L = 2
    r = cycle_value(b, de_bruijn(b, L))      # 1/5
    assert r == F(1, 5)
    k = 5
    nmax = p * fam.S * p ** k + 10
    sim = p36.Simulator(fam, nmax, window=64)
    orb = orbit_points(b, r)
    # (i) on every resonant cell at scale k the first 8 digits of {b^n x} are the first 8 digits of
    #     {b^n r}; the orbit point never gets within 1/(b^pi - 1)=1/15 of an integer.
    ell0 = 8
    bad = 0
    cells = 0
    for u in fam.R:
        for n in range(u * p ** k, (u + 1) * p ** k):
            fx = x_frac(sim, r, n)
            fr_ = (b ** n * r) % 1
            assert fx > 0
            if digits(b, fx, ell0) != digits(b, fr_, ell0):
                bad += 1
        cells += 1
    assert bad == 0, bad
    print("  k=%d: %d resonant cells, every position carries the first %d digits of the de Bruijn orbit"
          % (k, cells, ell0))
    # (ii) finite measurement: prefix word frequencies versus the cluster formula
    nu = {1: {(0,): F(1, 2), (1,): F(1, 2)}}
    cyc = de_bruijn(b, L)
    nu2 = word_freq_cycle(b, cyc, 2)
    nu3 = word_freq_cycle(b, cyc, 3)
    allpos = range(0, nmax - 70)
    dig = {n: digits(b, x_frac(sim, r, n), 3) for n in range(0, p * fam.S * p ** k)}
    worst = {1: F(0), 2: F(0), 3: F(0)}
    for t in (F(6), F(8, 1), F(10), F(12), F(15), F(18)):
        N = floor(t * p ** (k - 1))
        if N > len(dig):
            continue
        Z = p36.exact_Z(fam, N)
        zeta = F(Z, N)
        for ell, nuw in ((1, word_freq_cycle(b, cyc, 1)), (2, nu2), (3, nu3)):
            for w in itertools.product(range(b), repeat=ell):
                cnt = sum(1 for n in range(N) if tuple(dig[n][:ell]) == w)
                pred = (1 - zeta) * F(1, b ** ell) + zeta * nuw.get(w, F(0))
                worst[ell] = max(worst[ell], abs(F(cnt, N) - pred))
    print("  finite measurement (N up to %d): max |f_w(N) - predicted| = %s (ell=1), %s (ell=2), %s (ell=3)"
          % (6 * p ** k, float(worst[1]), float(worst[2]), float(worst[3])))
    assert all(v < F(1, 20) for v in worst.values())
    # (iii) exact normality of order <= L in the limit is cluster algebra: (1-zeta) b^-l + zeta nu = b^-l
    for ell in (1, 2):
        for w, f in word_freq_cycle(b, cyc, ell).items():
            for zeta in (F(1, 4), F(1, 3), F(1, 2)):
                assert (1 - zeta) * F(1, b ** ell) + zeta * f == F(1, b ** ell)
    for w in itertools.product(range(b), repeat=3):
        f = nu3.get(w, F(0))
        for zeta in (F(1, 2), F(2, 3), F(3, 4)):  # zeta range [1/2, 3/4] of this pair
            assert (1 - zeta) * F(1, 8) + zeta * f != F(1, 8)
    print("  cluster algebra: all words of length <=2 exactly 2^-l for every zeta; every 3-word"
          " deviates for every zeta in [1/2,3/4]")


# ---------------------------------------------------------------------------
# C3. Exact discrepancy spectrum D^+ = (1-alpha) D(nu), D^- = (1-beta) D(nu)
# ---------------------------------------------------------------------------

def C3():
    print("C3: discrepancy spectrum of U + r (exact algebra) and finite measurement")
    # algebra: arc discrepancy of (1-z) lambda + z nu equals z * D(nu): the Lebesgue part cancels
    rng = random.Random(7)
    b = 2
    for r in (F(1, 5), F(1, 3), F(2, 7), F(1, 7), F(3, 31)):
        orb = orbit_points(b, r)
        D = disc_points(orb)
        for _ in range(40):
            a, c = sorted([F(rng.randrange(0, 1000), 1000) for _ in range(2)])
            nuI = F(sum(1 for x in orb if a <= x < c), len(orb))
            assert abs(nuI - (c - a)) <= D
        # the maximum is attained by a closed arc between orbit points or an open gap
        assert D > 0
    print("  |nu(I)-|I|| <= D(nu) on 200 random arcs, D(nu)=1/k+max g-min g")
    # tuples (alpha, beta, L, D^-, D^+) for admissible pairs and de Bruijn orbits
    rows = []
    for (b, p, L, alpha, beta) in ((2, 3, 2, F(1, 4), F(1, 2)), (2, 3, 1, F(1, 4), F(1, 2)),
                                   (2, 5, 2, F(1, 2), F(2, 3)), (3, 5, 1, F(1, 3), F(3, 5)),
                                   (2, 7, 3, F(1, 3), F(7, 9))):
        assert p >= theta(beta) / theta(alpha)
        fam, n = realize(alpha, beta, p, b)
        assert fam.dim_pair() == (alpha, beta)
        cyc = de_bruijn(b, L)
        D = disc_points(orbit_points(b, cycle_value(b, cyc)))
        Dm, Dp = (1 - beta) * D, (1 - alpha) * D
        assert Dm < Dp and Dm / Dp == (1 - beta) / (1 - alpha)
        assert Dp <= 2 * (1 - alpha) * F(1, b ** L)
        rows.append((b, p, L, alpha, beta, D, Dm, Dp))
    for row in rows:
        print("  b=%d p=%d L=%d  (alpha,beta)=(%s,%s)  D(nu)=%s  D^-=%s  D^+=%s" % row)
    # finite measurement for the C2 instance: D_N(x) against zeta(N) D(nu)
    fam = Family(3, 2, {1: 3, 2: 1})
    r = F(1, 5)
    k = 6
    nmax = 3 * fam.S * 3 ** k + 10
    sim = p36.Simulator(fam, nmax, window=64)
    D = disc_points(orbit_points(2, r))
    pts = [x_frac(sim, r, n) for n in range(0, 3 * fam.S * 3 ** k)]
    worst = F(0)
    cut = (700, 1000, 1500, 2200, 3300, 4300)
    for N in cut:
        assert N <= len(pts)
        zeta = F(p36.exact_Z(fam, N), N)
        DN = disc_points(pts[:N])
        worst = max(worst, abs(DN - zeta * D))
    print("  finite measurement (k=6, N<=4300): max over %d cutoffs |D_N(x) - zeta(N) D(nu)| = %s"
          % (len(cut), float(worst)))
    assert worst < F(1, 25)


# ---------------------------------------------------------------------------
# C8. p-adic atom data for p | d: rho(u,k) = P_{u p^k} mod p^a is affine in k (explicit constants)
# ---------------------------------------------------------------------------

PREC = 30


def vp(n: int, p: int) -> int:
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def padic_log1p(y: int, p: int, mod: int) -> int:
    """log(1+y) mod p^PREC for y = 0 mod p (series, every term is a p-adic integer)."""
    tot = 0
    for i in range(1, 4 * PREC):
        e = vp(i, p)
        t = pow(y, i)
        assert t % p ** e == 0
        t = (t // p ** e) * pow(i // p ** e, -1, mod) % mod
        tot += t if i % 2 else -t
    return tot % mod


_ADATA: dict = {}


def padic_exp(y: int, p: int, mod: int) -> int:
    """exp(y) mod p^PREC for y = 0 mod p, p odd (each term y^i/i! is a p-adic integer)."""
    tot, t, fact = 1, 1, 1
    big = mod * p ** 70
    for i in range(1, 4 * PREC):
        t = t * y % big
        fact *= i
        e = vp(fact, p)
        assert t % p ** e == 0
        tot += (t // p ** e) * pow(fact // p ** e, -1, mod)
    return tot % mod


def atom_base(fam):
    """k-independent p-adic data of the family: Teichmuller omega, L = log<b>, S0, S, E_m."""
    key = (fam.p, fam.b, tuple(sorted(fam.c.items())))
    if key in _ADATA:
        return _ADATA[key]
    p, b = fam.p, fam.b
    mod = p ** PREC
    om = pow(b, p ** (PREC - 1), mod)                       # Teichmuller representative of b
    assert pow(om, p - 1, mod) == 1
    L = padic_log1p(b ** (p - 1) - 1, p, mod) * pow(p - 1, -1, mod) % mod
    assert L % p == 0
    Em = {}
    for m in fam.c:
        tot = 0
        for j in range(0, PREC // 2 + 2):                   # terms j >= PREC/2+2 are 0 mod p^PREC
            y = (-m * p ** j * L) % mod
            ex = (padic_exp(y, p, mod) - 1 - y) % mod       # sum_{i>=2} y^i/i!
            assert ex % p ** j == 0
            tot += ex // p ** j
        Em[m] = tot % mod
    _ADATA[key] = (mod, om, L, Em)
    return _ADATA[key]


def atom_closed_form(fam, u: int, a: int):
    """Closed form of rho(u,k) = C_u + k B_u (mod p^a), k > a, from the p-adic expansion of
    Q_k = (p-1) b^{u p^k} sum_m c_m sum_{j<=k+d_m} p^-j b^{-m p^j}."""
    p, b = fam.p, fam.b
    mod, om, L, Em = atom_base(fam)
    S0 = sum(c * pow(om, -m, mod) for m, c in fam.c.items()) % mod
    S = sum(c * m * pow(om, -m, mod) for m, c in fam.c.items()) % mod
    omu = pow(om, u, mod)
    A = p * S0
    A -= (p - 1) * L * sum(c * pow(om, -m, mod) * (p36.depth(p, u, m) + 1) * m for m, c in fam.c.items())
    A += (p - 1) * sum(c * pow(om, -m, mod) * Em[m] for m, c in fam.c.items())
    Cu = omu * A % mod
    Bu = (-(p - 1) * L * omu * S) % mod
    return Cu % p ** a, Bu % p ** a


def C8():
    print("C8: p-adic atom data for p | d: P_{u p^k} mod p^a is affine in k (closed form vs exact integers)")
    checked = 0
    for weights, p, b, kmax in (({1: 3, 2: 1}, 3, 2, 8), ({2: 3, 3: 1}, 3, 2, 8),
                                ({1: 1, 2: 1, 3: 1}, 7, 2, 5), ({2: -3, 3: -1}, 3, 2, 8),
                                ({1: 3, 2: 1}, 3, 5, 7)):
        fam = Family(p, b, weights)
        assert fam.R
        for u in sorted(fam.R):
            exact = {k: p36.exact_prefix(fam, u, k) % p ** 3 for k in range(4, kmax + 1)}
            for a in (1, 2, 3):
                C, B = atom_closed_form(fam, u, a)
                for k in range(a + 1, kmax + 1):
                    if k in exact:
                        assert (C + k * B) % p ** a == exact[k] % p ** a, (weights, p, b, a, u, k)
                        checked += 1
    print("  %d exact residues P_{u p^k} mod p^a (a<=3, 4<=k<=kmax) equal C_u + k B_u from the p-adic closed form"
          % checked)
    fam = Family(3, 2, {1: 3, 2: 1})
    for u in fam.R:   # a = 1: increment vanishes since v_p(L) >= 1
        assert atom_closed_form(fam, u, 1)[1] == 0
    # periodic atoms for U/9
    for u in fam.R:
        C, B = atom_closed_form(fam, u, 2)
        seq = [(C + k * B) % 9 for k in range(2, 20)]
        assert len(set(seq)) == 3 and all(seq[i] == seq[i + 3] for i in range(len(seq) - 3))
    print("  U/9 (p=3, b=2, weights (3,1) on (1,2)): residues mod 9 of the three resonant cells are"
          " 3-periodic in k (slopes 6, 3, 6)")
    # d = 45 = 9*5: mod 9 from the closed form, mod 5 from the Phase 36 modular formula; both checked
    # against exact integers at k <= 8, then the CRT residue has eventual period lcm(3,4) = 12
    for u in sorted(fam.R):
        C, B = atom_closed_form(fam, u, 2)
        for k in range(3, 9):
            ex = p36.exact_prefix(fam, u, k)
            assert ex % 9 == (C + k * B) % 9 and ex % 5 == p36.residue_prefix(fam, u, k, 5)
        seq = []
        for k in range(3, 60):
            r9, r5 = (C + k * B) % 9, p36.residue_prefix(fam, u, k, 5)
            x = next(x for x in range(45) if x % 9 == r9 and x % 5 == r5)
            seq.append(x)
        assert all(seq[i] == seq[i + 12] for i in range(len(seq) - 12)), u
    print("  d = 45: residues mod 45 are 12-periodic in k for k >= 3 (CRT of period 3 and Phase 36 period 4)")


# ---------------------------------------------------------------------------
# C4. Parameter sweep: every (b, p, pair, L) cluster law, floors, tuple relations
# ---------------------------------------------------------------------------

def C4():
    print("C4: sweep over radix b, prime p, rational pair and de Bruijn order L (exact cluster algebra)")
    pairs = [(F(1, 4), F(1, 2)), (F(1, 3), F(2, 3)), (F(1, 2), F(3, 4)), (F(2, 5), F(3, 5)), (F(1, 5), F(1, 2)),
             (F(1, 2), F(2, 3))]
    count = 0
    for b in (2, 3, 4, 5, 6):
        for p in (3, 5, 7):
            if gcd(b, p) != 1:
                continue
            for alpha, beta in pairs:
                if p < theta(beta) / theta(alpha):
                    continue
                fam, n = realize(alpha, beta, p, b)
                assert fam.dim_pair() == (alpha, beta)
                m_, M_ = 1 - beta, 1 - alpha                    # zeta ranges over [m, M]
                for L in (1, 2, 3):
                    if b ** L > 130:
                        continue
                    cyc = de_bruijn(b, L)
                    nus = {ell: word_freq_cycle(b, cyc, ell) for ell in range(1, L + 3)}
                    # words of length <= L: exactly b^-ell for EVERY zeta (overlapping normal of order L)
                    for ell in range(1, L + 1):
                        for zeta in (m_, (m_ + M_) / 2, M_):
                            assert all((1 - zeta) * F(1, b ** ell) + zeta * f == F(1, b ** ell)
                                       for f in nus[ell].values())
                    # length L+1: present words b^-(L+1)(1+zeta(b-1)) > b^-(L+1); absent words
                    # (1-zeta) b^-(L+1) < b^-(L+1): EVERY (L+1)-word deviates for every zeta > 0
                    ell = L + 1
                    assert len(nus[ell]) == b ** L < b ** ell
                    for zeta in (m_, M_):
                        assert zeta > 0
                        for f in nus[ell].values():
                            assert (1 - zeta) * F(1, b ** ell) + zeta * f > F(1, b ** ell)
                        assert (1 - zeta) * F(1, b ** ell) < F(1, b ** ell)
                    assert beta < 1
                    # floor profile: a_ell = min_w b^ell mu[w]: 1 for ell <= L, 1-zeta for ell > L; inf = alpha
                    for ell in range(1, L + 3):
                        floors = [min(b ** ell * ((1 - z) * F(1, b ** ell) + z * nus[ell].get(w, F(0)))
                                      for w in itertools.product(range(b), repeat=ell)) for z in (m_, M_)]
                        if ell <= L:
                            assert floors == [1, 1]
                        else:
                            assert floors == [1 - m_, 1 - M_] and 1 - M_ == alpha
                    D = disc_points(orbit_points(b, cycle_value(b, cyc)))
                    assert D * (1 - alpha) == M_ * D and D * (1 - beta) == m_ * D
                    assert F(1, b ** L) <= D <= F(2, b ** L)
                    count += 1
    print("  %d (b,p,pair,L) combinations: dims = (alpha,beta); words <= L exactly b^-l; every (L+1)-word"
          " deviates; floor profile 1,...,1 (l<=L), alpha (l>L); D^+ = (1-alpha)D, D^- = (1-beta)D" % count)


# ---------------------------------------------------------------------------
# C5. Freezing lemma (union of lacunary blocks), near-equal pairs
# ---------------------------------------------------------------------------

def block_cell(p: int, S1: int, u: int):
    """u1 = floor(u / p^k1) in [S1, p S1) and k1."""
    k = 0
    while u // p ** (k + 1) >= S1:
        k += 1
    return u // p ** k, k


def C5():
    print("C5: valuation separation (freezing) of lacunary blocks; pairs with beta - alpha -> 0")
    p, b = 3, 2
    f1 = Family(p, b, {2: 3, 3: 1})                  # block 1: S1 = 3, cells 6,7,8
    assert sorted(f1.R) == [6, 7, 8]
    for shape, lam, expect_exact in (({1: 3, 2: 1}, 401, True), ({1: -1, 2: -1}, 5, False)):
        c = dict(f1.c)
        for m, w in shape.items():
            c[lam * m] = w
        U = Family(p, b, c)
        f2 = Family(p, b, {lam * m: w for m, w in shape.items()})
        S = U.S
        agree = 0
        viol = []
        for u in range(S, p * S):
            u1, k1 = block_cell(p, f1.S, u)
            pred = f1.resonant(u1) and f2.resonant(u)
            act = U.resonant(u)
            if pred:
                assert act                           # both blocks resonant => union resonant (always)
            if act and not pred:
                viol.append(u)
            agree += (act == pred)
        if expect_exact:
            assert not viol, viol[:5]
            assert agree == (p - 1) * S
        else:
            assert viol == [15, 16, 17], viol         # jointly resonant, individually not: coupling
        print("  block 2 = %s scaled by %d (S=%d): union resonant == intersection of block resonances on all"
              " %d cells: %s; jointly-but-not-separately resonant cells: %s"
              % (shape, lam, S, (p - 1) * S, not viol, viol))
    # near-equal pairs: finite combinations realize (1/2 - d, 1/2 + d) for every d (p = 3, b = 2)
    rows = []
    for d in (F(1, 10), F(1, 20), F(1, 50)):
        alpha, beta = F(1, 2) - d, F(1, 2) + d
        fam, n = realize(alpha, beta, 3, 2)
        assert fam.dim_pair() == (alpha, beta) and beta - alpha == 2 * d
        assert theta(beta) <= 3 * theta(alpha)
        rows.append((d, n, len(str(fam.S))))
    print("  pairs (1/2-d, 1/2+d) realized exactly at p=3: "
          + "; ".join("d=%s: %d runs, S has %d digits" % r for r in rows))
    for fam in (Family(3, 2, {1: 3, 2: 1}), Family(3, 2, {2: 3, 3: 1}), Family(7, 2, {1: 1, 2: 1, 3: 1})):
        a_, b_ = fam.dim_pair()
        assert 0 < a_ < b_ < 1
    print("  finite combinations: alpha < beta strictly in every instance (Phase 36 H2.5)")


# ---------------------------------------------------------------------------
# C6. Weighted block translation bound (K1): exact audit of the intermediate inequalities
# ---------------------------------------------------------------------------

def frac_part(x: F) -> F:
    return x - floor(x)


def in_arc(x: F, a: F, c: F) -> bool:
    """x in the closed circle arc from a to c (counterclockwise)."""
    return frac_part(x - a) <= frac_part(c - a)


def sqrt_upper(x: F, scale: int = 10 ** 6) -> F:
    from math import isqrt
    return F(isqrt(x.numerator * scale * scale // x.denominator) + 1, scale)


def C6():
    print("C6: weighted block bound (K1): sandwich, per-representative Cauchy-Schwarz, effective complexity")
    rng = random.Random(2026)
    b, M, K, N, P = 2, 6, 7, 140, 2400
    Y = rng.getrandbits(P)
    Zd = [0] * P
    for start, ln in ((30, 6), (71, 9), (118, 5), (200, 8)):
        for i in range(ln):
            Zd[start + i] = rng.randrange(2)
    Zint = int("".join(map(str, Zd)), 2)
    eps = F(1, 2 ** K)

    def u(n):
        return F((Y << n) % (1 << P), 1 << P)

    def w(n):
        return F((Zint << n) % (1 << P), 1 << P)

    def rep(n):
        blk = Zd[n:n + M + K]
        return sum(F(d, 2 ** (i + 1)) for i, d in enumerate(blk)), tuple(blk)

    reps = {n: rep(n) for n in range(N)}
    for n in range(N):                                   # 0 <= w_{n+j} - T^j g < eps for j < M
        g, _ = reps[n]
        for j in range(M):
            e = w(n + j) - frac_part(2 ** j * g)
            assert 0 <= e < eps
    arcs = []
    while len(arcs) < 6:
        a = F(rng.randrange(0, 1000), 1000)
        c = F(rng.randrange(0, 1000), 1000)
        if frac_part(c - a) > 10 * eps:
            arcs.append((a, c))
    pi_counts: dict = {}
    for n in range(N):
        pi_counts[reps[n][1]] = pi_counts.get(reps[n][1], 0) + 1

    def lenI(J):
        return frac_part(J[1] - J[0])

    def Fgj(g, J, un):
        return sum((1 if in_arc(frac_part(2 ** j * (un + g)), J[0], J[1]) else 0) - lenI(J)
                   for j in range(M)) / M

    for (a, c) in arcs:
        Ip = (a - eps, c + eps)
        Im = (a + eps, c - eps)
        S2 = {}
        for n in range(N):
            g, key = reps[n]
            A = F(sum(1 for j in range(M) if in_arc(frac_part(u(n + j) + w(n + j)), a, c)), M)
            assert lenI(Im) + Fgj(g, Im, u(n)) <= A <= lenI(Ip) + Fgj(g, Ip, u(n)), (n, a, c)
            S2.setdefault(key, []).append(abs(Fgj(g, Ip, u(n))))
        for key, vals in S2.items():                     # (1/N sum_{A_g}|F|)^2 <= pi_g (1/N) sum_{A_g} F^2
            pi_g = F(len(vals), N)
            assert (sum(vals) / N) ** 2 <= pi_g * sum(v * v for v in vals) / N
    print("  sandwich |I^-eps| + F <= block average <= |I^+eps| + F verified for %d arcs x %d starts;"
          " per-representative Cauchy-Schwarz exact" % (len(arcs), N))
    d = len(pi_counts)
    sroot = sum(sqrt_upper(F(c_, N)) for c_ in pi_counts.values())
    print("  one sparse z: d = %d distinct (M+K)-blocks, sum_g sqrt(pi_g) <= %s  (sqrt(d) = %s)"
          % (d, float(sroot), d ** 0.5))
    assert float(sroot) ** 2 <= d * 1.001
    rows = []
    W = M + K
    for smax in (4, 8, 12):                              # run-structured z, geometric run lengths
        digs = []
        for i in range(smax):
            per = i + 1
            ln = 40 * 2 ** i
            word = [1] + [0] * (per - 1)
            digs += (word * (ln // per + 1))[:ln]
        cnt: dict = {}
        tot = len(digs) - W + 1
        for n in range(tot):
            key = tuple(digs[n:n + W])
            cnt[key] = cnt.get(key, 0) + 1
        sr = sum(sqrt_upper(F(c_, tot)) for c_ in cnt.values())
        rows.append((smax, len(cnt), float(sr), len(cnt) ** 0.5))
        assert float(sr) ** 2 <= len(cnt) * 1.001
    print("  run-structured z (periods 1..smax): (smax, d, sum sqrt(pi), sqrt d) = "
          + "; ".join("(%d, %d, %.2f, %.2f)" % r for r in rows))
    for N2, M2 in ((10 ** 4, 12), (10 ** 6, 18)):       # sparse windows of growing length
        tot_w = 0
        i = 1
        while i ** 3 <= N2:
            tot_w += int(round((i ** 3) ** 0.5)) + M2 + K
            i += 1
        assert F(tot_w, N2) < 1
        print("  sparse windows e_i=i^3 (length sqrt(e_i)): N=%d, M=%d: bad-start fraction <= %s"
              % (N2, M2, float(F(tot_w, N2))))


# ---------------------------------------------------------------------------
# C7. Carry hierarchy (K3): overflow domination, sandwich, seam necessity
# ---------------------------------------------------------------------------

def carry_system(R, b):
    """Columns 1..J (R[1..J]); incoming carry 0 at column J.  c[i] is the carry INTO column i from
    the right and out of column i+1 ... convention of GF-180: R_{i+1} + c_{i+1} = d_{i+1} + b c_i."""
    J = len(R) - 1
    c = [0] * (J + 1)
    d = [0] * (J + 1)
    for i in range(J, 0, -1):
        a = R[i] + c[i]
        d[i] = a % b
        c[i - 1] = a // b
    return c, d


def zero_incoming(R, b, j, w):
    """Window system on columns j+1..j+w with zero carry entering at column j+w: returns (c0_j, digits)."""
    cin = 0
    digs = {}
    for i in range(j + w, j, -1):
        a = R[i] + cin
        digs[i] = a % b
        cin = a // b
    return cin, digs


def pos(x):
    return x if x > 0 else 0


def C7():
    print("C7: carry hierarchy: overflow domination, window sandwich, necessity of the seam hypothesis")
    rng = random.Random(5)
    tot = 0
    for b in (2, 3, 5):
        J = 260
        R = [0] + [min(rng.getrandbits(12), 1 << 12) % (4 * b) if rng.random() < 0.9 else rng.randrange(40 * b)
                   for _ in range(J)]
        c, d = carry_system(R, b)
        assert all(R[i + 1] + c[i + 1] == d[i + 1] + b * c[i] for i in range(J))
        # conservation: (b-1) sum_{j=1}^{N-1} c_j = sum_{i<=N} R_i - sum d_i + c_N - b c_0
        for N in (10, 50, 200):
            assert (b - 1) * sum(c[1:N]) == sum(R[1:N + 1]) - sum(d[1:N + 1]) + c[N] - b * c[0]
        # Lean carry_window_overflow (GF-180) as a finite instance
        for M in (0, 1, 2, 4, 8):
            for j in range(0, 120, 7):
                for w in (1, 3, 9, 30):
                    lhs = F(pos(c[j] - M))
                    rhs = sum(F(pos(R[j + i + 1] - (b - 1) * M), b ** (i + 1)) for i in range(w)) \
                        + F(pos(c[j + w] - M), b ** w)
                    assert lhs <= rhs
                    tot += 1
        # sandwich and run condition
        for j in range(0, 150, 3):
            for w in (2, 5, 9, 14):
                c0, digs = zero_incoming(R, b, j, w)
                G = c[j] - c0
                assert G >= 0
                cw = c[j + w]
                assert G <= -(-cw // b ** w)                     # ceil(c_{j+w} / b^w)
                if G >= 1:
                    assert cw >= 1
                    t0 = 0
                    while b ** t0 < cw:
                        t0 += 1
                    assert all(digs[j + i] == b - 1 for i in range(1, w - t0 + 1))
                tot += 1
    print("  %d exact instances: GF-180 window inequality, conservation, sandwich 0<=G<=ceil(c/b^w),"
          " and G>=1 => zero-incoming digits are b-1 on 1..w-ceil(log_b c)" % tot)
    # density of mismatch positions versus the two-term bound (b = 2, long random sequence)
    b, J = 2, 6000
    R = [0] + [rng.randrange(4) for _ in range(J)]
    c, d = carry_system(R, b)
    rows = []
    for w in (2, 4, 6, 8, 10, 12):
        n = J - 200
        bad = 0
        big = 0
        runs = 0
        half = (w + 1) // 2
        for j in range(n):
            c0, digs = zero_incoming(R, b, j, w)
            G = c[j] - c0
            bad += (G >= 1)
            big += (c[j + w] > b ** half)
            runlen = w - half
            runs += all(digs[j + i] == b - 1 for i in range(1, runlen + 1))
        assert bad <= big + runs
        rows.append((w, F(bad, n), F(big + runs, n)))
    print("  window w: density{G>=1} <= density{c>b^(w/2)} + density{run of b-1} :  "
          + "; ".join("w=%d: %.4f <= %.4f" % (w, float(x), float(y)) for w, x, y in rows))
    # geometric overflow domination in averaged form (GF-180 summed), Markov bound
    b = 3
    J = 700
    R = [0] + [min(int(rng.expovariate(0.7)), 60) for _ in range(J)]
    c, d = carry_system(R, b)
    N, w = 400, 40
    for M in range(0, 6):
        lhs = F(sum(pos(c[j] - M) for j in range(N)), N)
        rhs = sum(F(1, b ** i) * F(sum(pos(R[j + i] - (b - 1) * M) for j in range(N)), N) for i in range(1, w + 1)) \
            + F(1, b ** w) * F(sum(pos(c[j + w] - M) for j in range(N)), N)
        assert lhs <= rhs
        assert F(sum(1 for j in range(N) if c[j] > M), N) <= lhs      # Markov for integer carries
    print("  averaged overflow bound and Markov bound P(c>M) <= avg (c-M)_+ verified for M = 0..5")
    # Necessity of the seam hypothesis: a run of (b-1)'s of length l with a final carry-creating column
    for b in (2, 3):
        l, w = 200, 20
        R = [0] + [b - 1] * l + [b]
        c, d = carry_system(R, b)
        assert all(c[j] == 1 for j in range(0, l + 1)) and all(d[i] == 0 for i in range(1, l + 2))
        mism = 0
        for j in range(0, l - w + 1):
            c0, digs = zero_incoming(R, b, j, w)
            mism += (c0 == 0 and c[j] == 1)
            assert all(digs[j + i] == b - 1 for i in range(1, w + 1))
        assert F(mism, l) >= F(9, 10)
        print("  seam counterexample b=%d: R bounded (finite moments) but %d of %d columns have window carry 0"
              " vs true carry 1 (window digits all b-1, true digits all 0)" % (b, mism, l))


# ---------------------------------------------------------------------------
# C9. Prime powers (odds with ratio c), two primes (bracket), floor profile
# ---------------------------------------------------------------------------

def cell_of(n: int, S: int, p: int):
    """(u, k) with n in [u p^k, (u+1) p^k), u in [S, pS); None if n < S."""
    if n < S:
        return None
    k = 0
    while n // p ** (k + 1) >= S:
        k += 1
    return n // p ** k, k


def C9():
    print("C9: prime-power odds, two-prime classification of positions, floors")
    # prime power c = 9: resonant cells 18..26 of [3, 27): zeta extremes and the odds ratio c
    c_par, S = 9, 3
    R = list(range(18, 27))
    rho = len(R)

    def zeta(t):
        return (F(rho, c_par - 1) + sum(max(F(0), min(F(u + 1), t) - u) for u in R)) / t

    grid = [F(S) + F(j, 8) for j in range(0, (c_par * S - S) * 8 + 1)]
    vals = [zeta(t) for t in grid]
    m_, M_ = min(vals), max(vals)
    assert (m_, M_) == (F(1, 16), F(3, 8))
    alpha, beta = 1 - M_, 1 - m_
    assert theta(beta) == c_par * theta(alpha) == 15
    print("  c=9, weights (9,1) on (2,3): cutoff extremes 1/16, 3/8; pair (5/8, 15/16); theta(beta) = 9 theta(alpha)"
          " (single run: equality with the scale ratio c, as in the prime case with p -> c)")
    p36.S11()
    # two primes: classify positions by resonance of the p-part and the q-part
    fp = Family(3, 2, {1: 3, 2: 1})
    fq = Family(7, 2, {1: 1, 2: 1, 3: 1})
    cnt = {"RR": 0, "RN": 0, "NR": 0, "NN": 0}
    marks = {}
    for n in range(0, 700001):
        cp = cell_of(n, fp.S, 3)
        cq = cell_of(n, fq.S, 7)
        rp = cp is not None and cp[0] in fp.R
        rq = cq is not None and cq[0] in fq.R
        cnt[("R" if rp else "N") + ("R" if rq else "N")] += 1
        if n + 1 in (50000, 120000, 300000, 700000):
            marks[n + 1] = dict(cnt)
    print("  two primes p=3 (pair (1/4,1/2)), q=7 (pair (1/3,7/9)), b=2: densities (RR, RN, NR, NN) at N:")
    for N, cc in marks.items():
        dens = {k: F(v, N) for k, v in cc.items()}
        print("    N=%d: %s" % (N, ", ".join("%s=%.3f" % (k, float(v)) for k, v in dens.items())))
        assert dens["NN"] > F(1, 20)
    N = 700000
    cc = marks[N]
    low = F(cc["RN"] + cc["NR"], N)
    up = 1 - F(cc["RR"], N)
    print("  entropy bracket (units of log b) for U_3 + U_7 at N=%d: %.3f <= h <= %.3f; the NN mass is not"
          " determined without a mixed-modulus orbit estimate" % (N, float(low), float(up)))
    assert low < up


SECTIONS = {"C1": C1, "C2": C2, "C3": C3, "C4": C4, "C5": C5, "C6": C6, "C7": C7, "C8": C8, "C9": C9}


def main(argv):
    names = argv[1:] or list(SECTIONS)
    for name in names:
        SECTIONS[name]()
    print("All requested checks passed.")


if __name__ == "__main__":
    main(sys.argv)
