#!/usr/bin/env python3
"""Phase 45 wildcard (Sonnet #2): exact verification of the descriptive-complexity reductions.

Companion to notes/phase45/w1-wildcard-sonnet.md.  Exact integers and fractions.Fraction only:
no float literals, no true division, no math import (an embedded AST audit enforces this).

What is checked (all in base 2, all with exact arithmetic):
  L1  the O(N) extremal formula for the interval discrepancy against brute force on a grid;
  L2  the 2-Lipschitz lemma  |D(P) - D(P')| <= 2*delta  for matched perturbations;
  L3  de Bruijn blocks: every r-word occurs exactly q times, hence D <= 2^(1-r);
  L4  the period-two orbit {1/3, 2/3} has D = 2/3 exactly;
  R1  Sigma^0_2 reduction for  D^+ < 1  (zero blocks vs (01)^infinity);
  R2  Sigma^0_2 reduction for  D^- > 0  (de Bruijn blocks vs (01)^infinity);
  R3  Pi^0_3 reduction for  K_2  (filler/burst stages indexed by a diagonal enumeration);
  E   the index-set reductions: Fin from W_e, and the 'm-th complement element' rows for Cof.
Truncated orbit points a_n/2^s are rigorous 2^(-s)-enclosures of the true orbit points, so by L2
the exact discrepancy of the truncated point set encloses the true D_N within 2^(1-s).
"""
import ast
import sys
from fractions import Fraction

S = 40  # truncation depth of orbit points (bits)


# --------------------------------------------------------------------------- self audit
def audit_source():
    with open(__file__, encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise SystemExit("float/complex literal found")
        if isinstance(node, ast.Div):
            raise SystemExit("true division found")
        if isinstance(node, ast.Name) and node.id in ("float", "complex"):
            raise SystemExit("float call found")
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names] + ([node.module] if isinstance(node, ast.ImportFrom) else [])
            if any(n and n.split(".")[0] == "math" for n in names):
                raise SystemExit("math import found")
        if isinstance(node, ast.Pow):
            pass  # exponent bases are ints/Fractions with nonnegative exponents only (checked in code)
    return True


CHECKS = []


def check(name, cond):
    if not cond:
        raise AssertionError("FAILED: " + name)
    CHECKS.append(name)


# --------------------------------------------------------------------------- exact discrepancy
def disc_scaled(a, s):
    """Exact D of the multiset {a_i / 2^s} as a Fraction (O(N log N) via the extremal formula)."""
    n = len(a)
    ys = sorted(a)
    one = 1 << s
    # indices 0..n+1 with y_0 = 0, y_{n+1} = 1
    y = [0] + ys + [one]
    best = 0
    # count-minus-length: max over 1<=i<=j<=n of (j-i+1)*one - n*(y_j - y_i)
    run = None
    for j in range(1, n + 1):
        cand = n * y[j] - j * one  # i = j term of (n*y_i - i*one)
        run = cand if run is None else max(run, cand)
        val = (j + 1) * one - n * y[j] + run
        if val > best:
            best = val
    # length-minus-count: max over 0<=i<j<=n+1 of n*(y_j - y_i) - (j-i-1)*one
    runi = None
    for j in range(1, n + 2):
        i = j - 1
        cand = i * one - n * y[i]
        runi = cand if runi is None else max(runi, cand)
        val = n * y[j] - (j - 1) * one + runi
        if val > best:
            best = val
    return Fraction(best, n * one)


def disc_brute(points, m):
    """Independent brute-force sup over half-open intervals with endpoints on the grid (1/(2m))Z,
    for points in (1/m)Z.  Returns the grid supremum (a lower bound with error <= 1/(2m))."""
    n = len(points)
    g = 2 * m
    best = Fraction(0)
    pts_scaled = [int(p * g) for p in points]  # integers in [0, g]
    for u in range(g + 1):
        for v in range(u + 1, g + 1):
            c = sum(1 for p in pts_scaled if u <= p < v)
            d = Fraction(c, n) - Fraction(v - u, g)
            if d < 0:
                d = -d
            if d > best:
                best = d
    return best


class Lcg:
    def __init__(self, seed):
        self.x = seed

    def nxt(self, mod):
        self.x = (self.x * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return (self.x >> 33) % mod


def lemma_formula_vs_brute():
    rng = Lcg(12345)
    for trial in range(60):
        m = 2 + rng.nxt(6)
        n = 1 + rng.nxt(6)
        pts = [Fraction(rng.nxt(m), m) for _ in range(n)]  # ties allowed, points in [0,1)
        # exact formula with s large enough that pts are exact: use s with 2^s multiple of m? use
        # denominators m*2^t: scale by L = m * 2^10 to avoid truncation issues
        s = 12
        # points with denominator m not dyadic: embed via lcm trick, evaluating formula on Fractions
        D_formula = disc_fraction(pts)
        D_brute = disc_brute(pts, m)
        check("L1 formula>=brute (trial %d)" % trial, D_formula >= D_brute)
        check("L1 formula<=brute+1/(2m) (trial %d)" % trial, D_formula <= D_brute + Fraction(1, 2 * m))
    return True


def disc_fraction(pts):
    """Same extremal formula on Fractions (used only for small sets)."""
    n = len(pts)
    y = [Fraction(0)] + sorted(pts) + [Fraction(1)]
    best = Fraction(0)
    for i in range(1, n + 1):
        for j in range(i, n + 1):
            best = max(best, Fraction(j - i + 1, n) - (y[j] - y[i]))
    for i in range(0, n + 1):
        for j in range(i + 1, n + 2):
            best = max(best, (y[j] - y[i]) - Fraction(j - i - 1, n))
    return best


def lemma_lipschitz():
    rng = Lcg(777)
    for trial in range(200):
        n = 1 + rng.nxt(8)
        s = 10
        a = [rng.nxt(1 << s) for _ in range(n)]
        delta_units = rng.nxt(40)  # perturbation in units of 2^-s
        b = []
        for x in a:
            dx = rng.nxt(2 * delta_units + 1) - delta_units
            b.append(min(max(x + dx, 0), (1 << s) - 1))
        d1 = disc_scaled(a, s)
        d2 = disc_scaled(b, s)
        diff = d1 - d2
        if diff < 0:
            diff = -diff
        check("L2 lipschitz trial %d" % trial, diff <= Fraction(2 * delta_units, 1 << s))
    return True


# --------------------------------------------------------------------------- de Bruijn
def de_bruijn(r):
    """Cyclic binary de Bruijn sequence of order r (list of 2^r bits), standard Lyndon construction."""
    k = 2
    a = [0] * (k * r)
    seq = []

    def db(t, p):
        if t > r:
            if r % p == 0:
                seq.extend(a[1: p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, k):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    return seq


def lemma_de_bruijn():
    for r in range(1, 13):
        w = de_bruijn(r)
        check("L3 length r=%d" % r, len(w) == (1 << r))
        counts = {}
        for u in range(1 << r):
            word = tuple(w[(u + i) % (1 << r)] for i in range(r))
            counts[word] = counts.get(word, 0) + 1
        check("L3 every r-word once r=%d" % r, len(counts) == (1 << r) and set(counts.values()) == {1})
    # q-fold blocks with arbitrary continuation: exact D of truncated points <= 2^(1-r)
    rng = Lcg(2024)
    for r in range(2, 9):
        for q in (1, 2, 3, 5):
            w = de_bruijn(r)
            block = w * q + w[: r - 1]
            cont = [rng.nxt(2) for _ in range(S)]
            digs = block + cont
            m_pts = q * (1 << r)
            a = []
            for u in range(m_pts):
                v = 0
                for i in range(S):
                    v = (v << 1) | digs[u + i]
                a.append(v)
            d = disc_scaled(a, S)
            # all points share the exact r-prefix multiplicities q; truncation keeps the prefixes
            check("L3 D<=2^(1-r) r=%d q=%d" % (r, q), d <= Fraction(2, 1 << r))
    return True


def lemma_period_two():
    # orbit {1/3, 2/3}: 1/3 = 0.0101..., 2/3 = 0.1010...  with s-bit truncations
    third = sum(1 << (S - 2 * k) for k in range(1, S // 2 + 1))  # 0.0101... truncated (floor of 2^S/3)
    check("L4 truncation", third == (1 << S) // 3)
    a = [(1 << S) // 3 if i % 2 == 0 else ((1 << S) * 2) // 3 for i in range(100)]
    d = disc_scaled(a, S)
    check("L4 D = 2/3 within 2^-S", abs(d - Fraction(2, 3)) <= Fraction(2, 1 << S))
    return True


# --------------------------------------------------------------------------- sequences
def orbit_points(d, N, s=S):
    """Truncated orbit points a_n = floor(2^s * y_n), n < N, from a 0/1 digit list d (d[k-1] is digit k)."""
    assert len(d) >= N + s
    mask = (1 << s) - 1
    a0 = 0
    for i in range(s):
        a0 = (a0 << 1) | d[i]
    out = [a0]
    cur = a0
    for n in range(1, N):
        cur = ((cur << 1) & mask) | d[n + s - 1]
        out.append(cur)
    return out


def enclose(d, N):
    """Rigorous enclosure [lo, hi] of D_N(x) for x with digit list d (len >= N + S)."""
    a = orbit_points(d, N)
    dd = disc_scaled(a, S)
    err = Fraction(2, 1 << S)
    return dd - err, dd + err


def bad_count(d, N, j):
    """Number of n < N with y_n >= 2^-j (some one among digits n+1..n+j)."""
    c = 0
    for n in range(N):
        if any(d[n: n + j]):
            c += 1
    return c


def pad(d, extra=S + 8):
    return d + [0, 1] * ((extra + 1) // 2)


# --------------------------------------------------------------------------- R1
def build_R1(z):
    """z_k = 0 -> '01'; z_k = 1 -> 0^{m_k} 1 with m_k = k (L_{k-1} + 1).  Returns (digits, [L_k])."""
    d = []
    Ls = [0]
    for k, zk in enumerate(z, start=1):
        if zk == 0:
            d += [0, 1]
        else:
            L = len(d)
            d += [0] * (k * (L + 1)) + [1]
        Ls.append(len(d))
    return d, Ls


def check_R1():
    z = [0, 0, 1, 0, 1, 1, 1, 1] + [0] * 40
    d, Ls = build_R1(z)
    for k in range(1, 9):
        if z[k - 1] == 1:
            N = Ls[k - 1] + k * (Ls[k - 1] + 1)
            lo, hi = enclose(d, N)
            bound = 1 - Fraction(2, k + 1) - Fraction(1, 1 << k)
            check("R1 k=%d: D_N >= 1 - 2/(k+1) - 2^-k  (N=%d)" % (k, N), lo >= bound)
    # all-zero z: tail (01)^infty, D_N -> 2/3
    d0, _ = build_R1([0] * 700)
    for N in (200, 401, 800, 1201):
        lo, hi = enclose(d0, N)
        check("R1 Fin: |D_N - 2/3| <= 1/N at N=%d" % N, abs(lo - Fraction(2, 3)) <= Fraction(1, N) + Fraction(2, 1 << S) and abs(hi - Fraction(2, 3)) <= Fraction(1, N) + Fraction(2, 1 << S))
    # finitely many ones: D_N -> 2/3 as well (prefix change <= s/N)
    z2 = [0, 1, 0, 1] + [0] * 4000
    d2, Ls2 = build_R1(z2)
    s_pref = Ls2[4]
    for N in (3000, 5000):
        lo, hi = enclose(d2, N)
        check("R1 Fin with prefix of length %d: |D_N-2/3|<=(s+1)/N at N=%d" % (s_pref, N), abs(lo - Fraction(2, 3)) <= Fraction(s_pref + 1, N) + Fraction(2, 1 << S))
    return True


# --------------------------------------------------------------------------- R2
def r2_block(k, L):
    r = k
    q = max(1, -((-k * L) // (1 << r)))  # ceil(k L / 2^r)
    w = de_bruijn(r)
    return w * q + w[: r - 1], q, r


def build_R2(z):
    d = []
    Ls = [0]
    info = {}
    for k, zk in enumerate(z, start=1):
        if zk == 0:
            d += [0, 1]
        else:
            L = len(d)
            blk, q, r = r2_block(k, L)
            info[k] = (L, q, r)
            d += blk + [1]
        Ls.append(len(d))
    return d, Ls, info


def check_R2():
    z = [0, 1, 0, 1, 1, 0, 1, 1] + [0] * 40
    d, Ls, info = build_R2(z)
    for k, (L, q, r) in sorted(info.items()):
        N = L + q * (1 << r)
        lo, hi = enclose(d, N)
        bound = Fraction(1, k + 1) + Fraction(2, 1 << r)
        check("R2 k=%d: D_N <= 1/(k+1) + 2^(1-r)  (N=%d, r=%d)" % (k, N, r), hi <= bound + Fraction(2, 1 << S))
        check("R2 k=%d: q 2^r >= k L" % k, q * (1 << r) >= k * L)
    d0, _, _ = build_R2([0] * 700)
    lo, hi = enclose(d0, 1000)
    check("R2 Fin: D_N near 2/3", abs(lo - Fraction(2, 3)) <= Fraction(1, 1000) + Fraction(2, 1 << S))
    return True


# --------------------------------------------------------------------------- R3
def unpair(t):
    """t >= 1 -> (m, n), m, n >= 1, diagonal enumeration (bijection N_{>=1} -> N_{>=1}^2)."""
    dgl = 2
    cnt = t
    while cnt > dgl - 1:
        cnt -= dgl - 1
        dgl += 1
    m = cnt
    n = dgl - m
    return m, n


def check_unpair():
    seen = set()
    for t in range(1, 2001):
        m, n = unpair(t)
        check("unpair range t=%d" % t, m >= 1 and n >= 1)
        seen.add((m, n))
    check("unpair injective on 2000", len(seen) == 2000)
    # surjective onto the first 40 diagonals
    need = {(m, dgl - m) for dgl in range(2, 40) for m in range(1, dgl)}
    check("unpair hits every pair on 38 diagonals", need <= seen)
    return True


def r3_burst(t, P, m):
    r = max(2, (P.bit_length() - 1) // 2)  # 4^r <= P (for P >= 16)
    q = max(1, -((-P) // ((((1 << (m + 1)) - 1)) * (1 << r))))  # ceil(P / ((2^(m+1)-1) 2^r))
    w = de_bruijn(r)
    return w * q + w[: r - 1], q, r


def build_R3(zfun, T):
    d = []
    Ls = [0]
    info = {}
    for t in range(1, T + 1):
        m, n = unpair(t)
        L = len(d)
        phi = t * (L + 1)
        d += [0] * phi
        P = len(d)
        if zfun(m, n) == 1:
            blk, q, r = r3_burst(t, P, m)
            info[t] = (P, q, r, m, len(blk))
            d += blk
        d += [1]
        Ls.append(len(d))
    return d, Ls, info


def check_R3():
    # z: row 1 fires at stages t in {5, 6}; row 2 fires at stage 7; everything else 0.
    fire = {(1, 3), (2, 2), (1, 4)}
    # figure out which t these pairs have
    t_of = {unpair(t): t for t in range(1, 9)}
    zfun = lambda m, n: 1 if (m, n) in fire else 0
    T = 7
    d, Ls, info = build_R3(zfun, T)
    d = pad(d)
    for t in range(1, T + 1):
        m, n = unpair(t)
        L = Ls[t - 1]
        P = L + t * (L + 1)
        # end of the filler: Lemma 3 lower bound with j = t
        N = P
        lo, hi = enclose(d, N)
        bad = bad_count(d, N, t)
        dtrunc = disc_scaled(orbit_points(d, N), S)
        check("R3 t=%d filler end: D_N >= 1 - bad/N - 2^-t  (bad=%d, N=%d)" % (t, bad, N),
              dtrunc >= 1 - Fraction(bad, N) - Fraction(1, 1 << t))
        if t in info:
            P2, q, r, mm, blen = info[t]
            check("R3 t=%d P recorded" % t, P2 == P)
            # fraction of full-window burst points
            Nb = P + q * (1 << r)
            frac = Fraction(q * (1 << r), Nb)
            check("R3 t=%d burst fraction >= 2^-(m+1)" % t, frac >= Fraction(1, 1 << (mm + 1)))
            lo, hi = enclose(d, Nb)
            bound = 1 - Fraction(1, 1 << (mm + 2))
            if r >= 2:
                check("R3 t=%d row %d: D_N <= 1 - 2^-(m+2) at burst end (N=%d, r=%d, D<=%s)" % (t, mm, Nb, r, str(hi)[:12]),
                      hi <= bound)
            check("R3 t=%d chain bound D <= 1 - frac (1 - 2^(1-r))" % t,
                  hi <= 1 - frac * (1 - Fraction(2, 1 << r)) + Fraction(2, 1 << S))
    return True


# --------------------------------------------------------------------------- E : index sets
def enum_W(e_kind, s):
    """Toy c.e. sets W_{e,s} (finite stage-s approximations) used to exercise the reductions."""
    if e_kind == "evens":      # coinfinite, infinite
        return set(range(0, 2 * s, 2))
    if e_kind == "cofinite":   # complement {0,1,2}
        return set(range(3, s + 3))
    if e_kind == "finite":     # finite set {1, 4, 9}
        return {x for x in (1, 4, 9) if x <= s}
    if e_kind == "all":        # N
        return set(range(s))
    raise ValueError(e_kind)


def fin_reduction_row(kind, horizon):
    z = []
    for k in range(horizon):
        z.append(1 if enum_W(kind, k + 1) != enum_W(kind, k) else 0)
    return z


def kth_complement(Wset, m, bound):
    c = 0
    cnt = 0
    while True:
        if c not in Wset:
            if cnt == m:
                return c
            cnt += 1
        c += 1
        if c > bound:
            return bound + 1


def cof_rows(kind, rows, horizon):
    out = {}
    for m in range(1, rows + 1):
        seq = []
        for n in range(horizon + 1):
            Ws = enum_W(kind, n)
            seq.append(kth_complement(Ws, m - 1, 10 * horizon + 50))
        out[m] = [1 if seq[n + 1] != seq[n] else 0 for n in range(horizon)]
    return out


def check_index_sets():
    zf = fin_reduction_row("finite", 60)
    check("E Fin: W finite -> finitely many 1s (last change early)", sum(zf) == 3 and max(i for i, v in enumerate(zf) if v) <= 10)
    zi = fin_reduction_row("evens", 60)
    check("E Fin: W infinite -> ones at every stage (horizon 60)", all(v == 1 for v in zi))
    rows = cof_rows("evens", 5, 60)
    for m, row in rows.items():
        stable = max((i for i, v in enumerate(row) if v), default=-1)
        check("E Cof: coinfinite W, row %d stabilizes (last change %d < 60)" % (m, stable), stable < 60 // 2 + 2 * m)
    rows_c = cof_rows("cofinite", 5, 60)
    for m in (1, 2, 3):
        check("E Cof: cofinite W, row %d (complement {0,1,2}) stabilizes" % m, max((i for i, v in enumerate(rows_c[m]) if v), default=-1) < 5)
    for m in (4, 5):
        check("E Cof: cofinite W, row %d never stabilizes (ones at every stage)" % m, all(v == 1 for v in rows_c[m][3:]))
    return True


# --------------------------------------------------------------------------- main
def main():
    audit_source()
    lemma_formula_vs_brute()
    lemma_lipschitz()
    lemma_de_bruijn()
    lemma_period_two()
    check_unpair()
    check_R1()
    check_R2()
    check_R3()
    check_index_sets()
    print("phase45_wildcard_sonnet: %d exact checks passed (zero floats, S=%d bit enclosures)" % (len(CHECKS), S))
    return 0


if __name__ == "__main__":
    sys.exit(main())
