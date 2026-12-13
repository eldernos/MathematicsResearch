#!/usr/bin/env python3
"""Phase 64 Wave I, Team W (protected independent team, Opus).

Exact, zero-float finite checks for Appendix D of the Phase 64 brief: the even-base
invariant-measure parity threshold Pi_crit(b) = (b-2)/(2(b-1)).

Evidence label of every check below: `Finite certificate` (exact rational arithmetic).
The infinite statements (D1 upper bound, D2 Banach fixed point, D3 witness) are paper
proofs written in notes/phase64/w1-w-parity-opus.md; this program checks finite
assertions only and does not certify an infinite theorem.

Sections
  1. Knot ordering, slopes and exact identities of A, O, E for every even base 4..256.
  2. The three tail inequalities on the whole state polygon {max(cu,u-d) <= z <= u}
     (exact vertex enumeration on every z-strip), every even base 4..256.
  3. D1 arithmetic: the geometric tail chain and the equality-case Markov constraints.
  4. Exact piecewise-linear Banach iteration T^n(id) for b = 4, 6, 8, 10, 12: gluing,
     cone/upper bounds on all of [0,1], contraction, tail (preimage) identity, cell
     masses, discrepancy, plus a rational grid.
  5. Deep pointwise enclosures of the fixed point M*, and an exact proof that the
     base-4 extremal measure is NOT a one-step Markov measure.
  6. Balanced rational flows and Eulerian cyclic words approximating the extremal
     cylinder laws (b = 4, r = 2, 3; b = 6, r = 2), with exact count verification and
     rigorous l1 bounds; a two-stage witness prefix with exact parity counts.
  7. Frontier beyond P: the rigorous lower-bound function Phi and an explicit z-only
     construction with linear excess, verified on its whole state polygon.

Run:  python -I -B scripts/phase64_w1_w_parity_opus.py
      python -I -B -O scripts/phase64_w1_w_parity_opus.py
Both must exit 0 with empty stderr and identical stdout.  No `assert` is used, so -O
does not remove any check.
"""

import ast
import sys
from fractions import Fraction as F
from bisect import bisect_left
from itertools import combinations, product

COUNTS = {}


def check(cond, label):
    """Record a check; abort (exit 1) on failure.  Never stripped by -O."""
    if not cond:
        sys.stdout.write("FAIL: %s\n" % label)
        sys.stdout.flush()
        raise SystemExit(1)
    key = label.split(":")[0]
    COUNTS[key] = COUNTS.get(key, 0) + 1


def params(b):
    m = b // 2
    P = F(m - 1, 2 * m - 1)
    c = 1 - P
    d = P / b
    L = P - d
    return m, P, c, d, L


class Branches:
    """A, O, E of Appendix D2 (or the generalized z-only family of Section 7)."""

    def __init__(self, b, cp, Lp):
        self.b = b
        self.m = b // 2
        self.cp = cp      # value A(1) = O(1) = 1 - p
        self.Lp = Lp      # threshold of O

    def A(self, z):
        return min(z, self.cp)

    def O(self, z):
        return min(self.cp, max(F(0), z - self.Lp))

    def E(self, z):
        return (self.b * z - self.A(z) - (self.m - 1) * self.O(z)) / self.m

    def S(self, j, z):
        if j == 0:
            return self.A(z)
        if j % 2 == 0:
            return self.O(z)
        return self.E(z)

    def zknots(self):
        ks = {F(0), F(1), self.cp, self.Lp, self.Lp + self.cp}
        return sorted(k for k in ks if 0 <= k <= 1)


# ----------------------------------------------------------------------------------
# Section 1: knots and slopes
# ----------------------------------------------------------------------------------

def section1():
    for b in range(4, 257, 2):
        m, P, c, d, L = params(b)
        check(L == F(m - 1, 2 * m), "S1 L closed form: b=%d" % b)
        check(c == F(m, b - 1), "S1 c=m/(b-1): b=%d" % b)
        check(P == F(b - 2, 2 * (b - 1)), "S1 P=(b-2)/(2(b-1)): b=%d" % b)
        # knot ordering 0 < c/b < L < c < 1-d < 1, all strict for m >= 2
        check(0 < c / b < L < c < 1 - d < 1, "S1 strict knot order: b=%d" % b)
        check((1 - d) - c == F((2 * m - 1) * (m - 1), 2 * m * (2 * m - 1)),
              "S1 (1-d)-c=(2m-1)(m-1)/(2m(2m-1)): b=%d" % b)
        check(L - c / b == F(2 * m * m - 4 * m + 1, 2 * m * (2 * m - 1)),
              "S1 L-c/b=(2m^2-4m+1)/(2m(2m-1)): b=%d" % b)
        check(2 * m * m - 4 * m + 1 > 0, "S1 2m^2-4m+1>0: b=%d" % b)
        check(L + c == 1 - d, "S1 O reaches c exactly at 1-d: b=%d" % b)
        br = Branches(b, c, L)
        knots = [F(0), L, c, 1 - d, F(1)]
        check(br.zknots() == knots, "S1 E knot set {0,L,c,1-d,1}: b=%d" % b)
        expected = [F(b - 1, m), F(1), F(m + 1, m), F(2)]
        for i in range(4):
            z0, z1 = knots[i], knots[i + 1]
            # E is affine on each knot interval: test with midpoint
            zm = (z0 + z1) / 2
            s01 = (br.E(z1) - br.E(z0)) / (z1 - z0)
            check((br.E(zm) - br.E(z0)) / (zm - z0) == s01, "S1 E affine on piece: b=%d" % b)
            check(s01 == expected[i], "S1 E slope list: b=%d i=%d" % (b, i))
            for f in (br.A, br.O):
                s = (f(z1) - f(z0)) / (z1 - z0)
                check(0 <= s <= 1, "S1 A,O slope in [0,1]: b=%d" % b)
                check((f(zm) - f(z0)) / (zm - z0) == s, "S1 A,O affine on piece: b=%d" % b)
            check(1 <= s01 <= 2, "S1 E slope in [1,2]: b=%d" % b)
        check(br.A(F(0)) == 0 and br.O(F(0)) == 0 and br.E(F(0)) == 0, "S1 zero at 0: b=%d" % b)
        check(br.A(F(1)) == c and br.O(F(1)) == c and br.E(F(1)) == 1 + P,
              "S1 end values c,c,1+P: b=%d" % b)
        for z in knots:
            check(br.A(z) + (m - 1) * br.O(z) + m * br.E(z) == b * z,
                  "S1 sum identity A+(m-1)O+mE=bz: b=%d" % b)
        check(br.E(c / b) - c / b == d, "S1 E(c/b)-c/b=d: b=%d" % b)
        check(br.E(L) - L >= d, "S1 E(L)-L>=d: b=%d" % b)
        check(br.E(c / b) == (c / b) / c, "S1 E(z)=z/c up to c/b: b=%d" % b)
        # junction gluing: S_j(1) = 1 - P*((j+1)%2) + P*(j%2) and S_j(0)=0
        for j in range(b - 1):
            lhs = (j - P * (j % 2) + br.S(j, F(1))) / b
            rhs = (j + 1 - P * ((j + 1) % 2) + br.S(j + 1, F(0))) / b
            check(lhs == rhs, "S1 junction gluing: b=%d j=%d" % (b, j))
        check((b - 1 - P + br.S(b - 1, F(1))) / b == 1, "S1 value 1 at v=1: b=%d" % b)
        # cell masses: digit b-1-j has mass S_j(1)/b
        for j in range(b):
            digit = b - 1 - j
            mass = br.S(j, F(1)) / b
            want = (1 + P) / b if digit % 2 == 0 else (1 - P) / b
            check(mass == want, "S1 digit cell mass: b=%d" % b)
    # base 2 degenerates: m = 1 gives P = 0
    m, P, c, d, L = params(2)
    check(P == 0 and c == 1 and d == 0 and L == 0, "S1 base 2 degenerate P=0: b=2")


# ----------------------------------------------------------------------------------
# Section 2: the three inequalities on the full state polygon (vertex enumeration)
# ----------------------------------------------------------------------------------

def line_intersections(lines):
    """lines: list of (a, bb, cc) meaning a*u + bb*z = cc.  Return intersection pts."""
    pts = []
    for (a1, b1, c1), (a2, b2, c2) in combinations(lines, 2):
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        u = (c1 * b2 - c2 * b1) / det
        z = (a1 * c2 - a2 * c1) / det
        pts.append((u, z))
    return pts


def polygon_vertices(halfplanes):
    """halfplanes: list of (a, bb, cc) meaning a*u + bb*z <= cc.  Exact vertices."""
    lines = [(a, bb, cc) for (a, bb, cc) in halfplanes]
    verts = set()
    for (u, z) in line_intersections(lines):
        if all(a * u + bb * z <= cc for (a, bb, cc) in halfplanes):
            verts.add((u, z))
    return sorted(verts)


def region_strips(cone, g1, zknots):
    """Convex pieces of {0<=u<=1, z<=u, z>=cone*u, z>=u-g1} cut by z-knots."""
    base = [(F(-1), F(0), F(0)),       # u >= 0
            (F(1), F(0), F(1)),        # u <= 1
            (F(-1), F(1), F(0)),       # z <= u
            (cone, F(-1), F(0)),       # z >= cone*u
            (F(1), F(-1), g1)]         # z >= u - g1
    pieces = []
    for i in range(len(zknots) - 1):
        z0, z1 = zknots[i], zknots[i + 1]
        hp = base + [(F(0), F(-1), -z0), (F(0), F(1), z1)]
        vs = polygon_vertices(hp)
        if vs:
            pieces.append(vs)
    return pieces


def verify_tail_inequalities(b, p, cp, Lp, cone, g1, alpha, tag):
    """Check, on the whole polygon, the branch inequalities for TM(v) in
    [max(cone*v, v-g1), v] where p is the contrast, cp = 1-p, Lp = O threshold,
    alpha = g1 - p/b.  Returns the number of vertex evaluations."""
    m = b // 2
    br = Branches(b, cp, Lp)
    zk = br.zknots()
    pieces = region_strips(cone, g1, zk)
    n = 0
    for vs in pieces:
        for (u, z) in vs:
            A, O, E = br.A(z), br.O(z), br.E(z)
            # branch 0 (digit b-1, odd): TM - v = (A - u)/b in [-g1, 0], A >= cone*u
            check(u - b * g1 <= A <= u, "S2 A window: %s" % tag)
            check(A >= cone * u, "S2 A cone: %s" % tag)
            # positive even j (odd digits): (O - u)/b in [-g1, 0]
            check(u - b * g1 <= O <= u, "S2 O window: %s" % tag)
            # odd j (even digits): (E - u - p)/b in [-g1, 0]
            check(u + p - b * g1 <= E <= u + p, "S2 E window: %s" % tag)
            check(A + (m - 1) * O + m * E == b * z, "S2 sum identity: %s" % tag)
            n += 1
    # later branches: v >= 1/b  =>  v - g1 >= cone*v
    check((1 - cone) / b >= g1, "S2 later-branch cone: %s" % tag)
    return n


def section2():
    total = 0
    for b in range(4, 257, 2):
        m, P, c, d, L = params(b)
        total += verify_tail_inequalities(b, P, c, L, c, d, F(0), "b=%d" % b)
        # with alpha = 0 the windows are exactly cu<=A<=u, u-P<=O<=u, u<=E<=u+P
    return total


# ----------------------------------------------------------------------------------
# Section 3: D1 arithmetic and equality-case structure
# ----------------------------------------------------------------------------------

def section3():
    for b in range(4, 257, 2):
        m, P, c, d, L = params(b)
        # geometric chain M(u) >= (m u / b)(1 + 1/b + ...) = m u/(b-1)
        S = F(0)
        for n in range(1, 60):
            S += F(m, b ** (n + 1))
        tail = F(m, b - 1) * F(1, b ** 60)
        check(S + tail == F(m, b * (b - 1)), "S3 chain sum at u=1/b: b=%d" % b)
        # at u = 1/b:  (1-p)/b >= m/(b(b-1))  <=>  p <= P
        check(1 - F(m, b - 1) == P, "S3 threshold 1-m/(b-1)=P: b=%d" % b)
        for k in range(0, 8):
            pp = P + F(k - 4, 1000)
            if pp <= 0:
                continue
            ok = (1 - pp) / b >= F(m, b * (b - 1))
            check(ok == (pp <= P), "S3 D1 inequality <=> p<=P: b=%d" % b)
        # Equality case (p = P), one-step Markov necessary conditions:
        # P(b-1,b-1)=1/b, P(k,b-1)=0 for odd k<b-1, P(k,b-1)=1/(b(1+P)) for even k.
        pe, po = (1 + P) / b, (1 - P) / b
        col = m * pe * (1 / ((1 + P) * b)) + po * F(1, b)
        check(col == po, "S3 Markov equality-case column balance: b=%d" % b)
        check(po == F(m, b * (b - 1)), "S3 last odd cell = cone value c/b: b=%d" % b)
        # an odd cell may lose its final b^-2 piece: 1/b^2 <= d
        check(F(1, b * b) <= d, "S3 1/b^2<=d: b=%d" % b)


# ----------------------------------------------------------------------------------
# Section 4: exact piecewise-linear Banach iteration
# ----------------------------------------------------------------------------------

class PL:
    def __init__(self, xs, ys):
        self.xs = xs
        self.ys = ys

    def __call__(self, x):
        xs, ys = self.xs, self.ys
        i = bisect_left(xs, x)
        if i < len(xs) and xs[i] == x:
            return ys[i]
        x0, x1, y0, y1 = xs[i - 1], xs[i], ys[i - 1], ys[i]
        return y0 + (y1 - y0) * (x - x0) / (x1 - x0)


def simplify(xs, ys):
    ox, oy = [xs[0]], [ys[0]]
    for i in range(1, len(xs) - 1):
        x0, y0 = ox[-1], oy[-1]
        x1, y1, x2, y2 = xs[i], ys[i], xs[i + 1], ys[i + 1]
        if (y1 - y0) * (x2 - x1) == (y2 - y1) * (x1 - x0):
            continue
        ox.append(x1)
        oy.append(y1)
    ox.append(xs[-1])
    oy.append(ys[-1])
    return ox, oy


def composed_points(M, zknots):
    """Points u (sorted) containing all knots of S o M for S with given z-knots."""
    pts = set(M.xs)
    for i in range(len(M.xs) - 1):
        x0, x1, y0, y1 = M.xs[i], M.xs[i + 1], M.ys[i], M.ys[i + 1]
        if y1 == y0:
            continue
        for k in zknots:
            if y0 < k < y1:
                pts.add(x0 + (k - y0) * (x1 - x0) / (y1 - y0))
    return sorted(pts)


def apply_T(M, b, P, br, label):
    us = composed_points(M, br.zknots())
    zs = [M(u) for u in us]
    xs, ys = [], []
    for j in range(b):
        for u, z in zip(us, zs):
            v = (j + u) / b
            val = (j - P * (j % 2) + br.S(j, z)) / b
            if xs and xs[-1] == v:
                check(ys[-1] == val, "S4 gluing at junction: %s" % label)
                continue
            xs.append(v)
            ys.append(val)
    xs, ys = simplify(xs, ys)
    return PL(xs, ys), us, zs


def sup_diff(M1, M2):
    pts = sorted(set(M1.xs) | set(M2.xs))
    return max(abs(M1(x) - M2(x)) for x in pts)


def section4():
    iters = {4: 5, 6: 4, 8: 3, 10: 3, 12: 3}
    summary = []
    grid_checks = 0
    for b, nit in iters.items():
        m, P, c, d, L = params(b)
        br = Branches(b, c, L)
        M = PL([F(0), F(1)], [F(0), F(1)])
        prev_gap = None
        for n in range(1, nit + 1):
            lab = "b=%d n=%d" % (b, n)
            Mn, us, zs = apply_T(M, b, P, br, lab)
            check(Mn(F(0)) == 0 and Mn(F(1)) == 1, "S4 endpoints: %s" % lab)
            check(all(Mn.ys[i] <= Mn.ys[i + 1] for i in range(len(Mn.ys) - 1)),
                  "S4 nondecreasing: %s" % lab)
            pts = sorted(set(Mn.xs) | {F(1, b)})
            for x in pts:
                y = Mn(x)
                check(max(c * x, x - d) <= y <= x, "S4 cone/upper bound on [0,1]: %s" % lab)
            # tail identity: sum_j [Mn((j+u)/b) - Mn(j/b)] = M(u)
            for u, z in zip(us, zs):
                s = sum(Mn((j + u) / b) - Mn(F(j, b)) for j in range(b))
                check(s == z, "S4 tail preimage identity: %s" % lab)
            # cell masses
            for j in range(b):
                digit = b - 1 - j
                mass = Mn(F(j + 1, b)) - Mn(F(j, b))
                want = (1 + P) / b if digit % 2 == 0 else (1 - P) / b
                check(mass == want, "S4 cell masses exact: %s" % lab)
            # discrepancy of the (non-invariant) measure with tail function Mn
            G = [Mn(x) - x for x in pts]
            check(max(G) - min(G) == d, "S4 discrepancy span = d: %s" % lab)
            gap = sup_diff(Mn, M)
            if prev_gap is not None:
                check(gap <= F(2, b) * prev_gap, "S4 contraction factor 2/b: %s" % lab)
            check(gap <= F(2, b) ** (n - 1) * d, "S4 a-priori gap bound: %s" % lab)
            prev_gap = gap
            # rational grid
            Gd = 997
            for k in range(Gd + 1):
                x = F(k, Gd)
                y = Mn(x)
                check(max(c * x, x - d) <= y <= x, "S4 grid bound: %s" % lab)
                grid_checks += 1
            M = Mn
        summary.append((b, nit, len(M.xs), prev_gap))
    return summary, grid_checks


# ----------------------------------------------------------------------------------
# Section 5: deep pointwise enclosures and non-Markov proof (b = 4)
# ----------------------------------------------------------------------------------

def M_point(v, n, b, P, br):
    """Exact value of T^n(id) at v (recursion, O(n) operations)."""
    if n == 0:
        return v
    if v == 1:
        j = b - 1
    else:
        j = (v * b).numerator // (v * b).denominator
    u = v * b - j
    return (j - P * (j % 2) + br.S(j, M_point(u, n - 1, b, P, br))) / b


def enclose(v, n, b, P, br, c, d):
    """Interval containing M*(v): |T^n id - M*| <= (2/b)^n * d."""
    val = M_point(v, n, b, P, br)
    eps = F(2, b) ** n * d
    lo = max(val - eps, max(c * v, v - d))
    hi = min(val + eps, v)
    return lo, hi


def cyl_mass(word, b, n, P, br, c, d):
    """Enclosure of mu*([word]) = M*(1-a) - M*(1-a-b^-l)."""
    a = F(0)
    for k, w in enumerate(word):
        a += F(w, b ** (k + 1))
    h = F(1, b ** len(word))
    lo1, hi1 = enclose(1 - a, n, b, P, br, c, d)
    lo2, hi2 = enclose(1 - a - h, n, b, P, br, c, d)
    return max(F(0), lo1 - hi2), hi1 - lo2


def section5():
    b = 4
    m, P, c, d, L = params(b)
    br = Branches(b, c, L)
    n = 48
    # rigorous zero cylinder [1,3] (odd digit followed by the last digit)
    lo, hi = cyl_mass((1, 3), b, n, P, br, c, d)
    # exact: mu*([1,3]) = O(M*(1/4))/4 with M*(1/4) = c/4 <= L, so O = 0
    check(br.O(c / 4) == 0 and c / 4 <= L, "S5 [1,3] exact zero: b=4")
    # Markov test: mu[k j i] mu[j] versus mu[k j] mu[j i]
    best = None
    for k, j, i in product(range(b), repeat=3):
        a3 = cyl_mass((k, j, i), b, n, P, br, c, d)
        a1 = cyl_mass((j,), b, n, P, br, c, d)
        a2 = cyl_mass((k, j), b, n, P, br, c, d)
        a4 = cyl_mass((j, i), b, n, P, br, c, d)
        lhs = (a3[0] * a1[0], a3[1] * a1[1])
        rhs = (a2[0] * a4[0], a2[1] * a4[1])
        sep = max(lhs[0] - rhs[1], rhs[0] - lhs[1])
        if best is None or sep > best[0]:
            best = (sep, (k, j, i), lhs, rhs)
    check(best[0] > 0, "S5 rigorous one-step non-Markov separation: b=4")
    # one-step Markov at P would force P(b-1,b-1)=1/b: check mu*[3,3]/mu*[3]
    lo33, hi33 = cyl_mass((3, 3), b, n, P, br, c, d)
    check(lo33 <= F(1, 4) * F(1, 6) <= hi33, "S5 mu*[3,3]=1/24 enclosure: b=4")
    return best, n


# ----------------------------------------------------------------------------------
# Section 6: balanced rational flows, Eulerian cyclic words, witness prefix
# ----------------------------------------------------------------------------------

def euler_cycle(b, r, counts):
    """Hierholzer on the order-(r-1) de Bruijn multigraph with edge multiplicities
    counts[w] (w a tuple of length r).  Returns cyclic word of edge last-symbols."""
    adj = {}
    for w, k in counts.items():
        adj.setdefault(w[:-1], []).extend([w[-1]] * k)
    for v in adj:
        adj[v].sort(reverse=True)
    start = tuple([0] * (r - 1))
    stack = [(start, None)]
    out = []
    while stack:
        v, sym = stack[-1]
        if adj.get(v):
            a = adj[v].pop()
            stack.append((v[1:] + (a,), a))
        else:
            stack.pop()
            if sym is not None:
                out.append(sym)
    out.reverse()
    return out


def cyclic_counts(word, r):
    L = len(word)
    cnt = {}
    ext = word + word[:r - 1]
    for i in range(L):
        w = tuple(ext[i:i + r])
        cnt[w] = cnt.get(w, 0) + 1
    return cnt


def balanced_flow(b, r, n, Q0, pad, P, br, c, d):
    words = list(product(range(b), repeat=r))
    enc = {w: cyl_mass(w, b, n, P, br, c, d) for w in words}
    cnt = {}
    for w in words:
        lo, hi = enc[w]
        mid = (lo + hi) / 2
        cnt[w] = (Q0 * mid).numerator // (Q0 * mid).denominator + pad
    # imbalance ex(v) = in(v) - out(v) on vertices A^(r-1)
    verts = list(product(range(b), repeat=r - 1))
    ex = {v: 0 for v in verts}
    for w, k in cnt.items():
        ex[w[1:]] += k
        ex[w[:-1]] -= k
    root = tuple([0] * (r - 1))
    routed = 0
    for v in verts:
        e = ex[v]
        if v == root or e == 0:
            continue
        if e > 0:   # extra out-flow v -> root by shifting in zeros
            path = v + root
        else:       # extra in-flow root -> v by shifting in v's letters
            path = root + v
        for i in range(r - 1):
            w = tuple(path[i:i + r])
            cnt[w] += abs(e)
            routed += abs(e)
    for v in verts:
        ex[v] = 0
    for w, k in cnt.items():
        ex[w[1:]] += k
        ex[w[:-1]] -= k
    check(all(e == 0 for e in ex.values()), "S6 balanced after routing: b=%d r=%d" % (b, r))
    check(all(k >= 1 for k in cnt.values()), "S6 strictly positive counts: b=%d r=%d" % (b, r))
    Q = sum(cnt.values())
    # rigorous l1 distance of cnt/Q from mu*|A^r
    l1 = F(0)
    for w in words:
        lo, hi = enc[w]
        q = F(cnt[w], Q)
        l1 += max(abs(q - lo), abs(q - hi))
    return cnt, Q, l1, routed


def section6():
    out = []
    stage = {}
    for (b, r, Q0, pad) in [(4, 2, 4000, 1), (4, 3, 20000, 1), (6, 2, 6000, 1)]:
        m, P, c, d, L = params(b)
        br = Branches(b, c, L)
        cnt, Q, l1, routed = balanced_flow(b, r, 40, Q0, pad, P, br, c, d)
        W = euler_cycle(b, r, cnt)
        check(len(W) == Q, "S6 Euler circuit length: b=%d r=%d" % (b, r))
        cc = cyclic_counts(W, r)
        check(cc == cnt, "S6 cyclic r-word counts exact: b=%d r=%d" % (b, r))
        # digit parity contrast of the cyclic word versus P
        pi = sum((1 if a % 2 == 0 else -1) for a in W)
        out.append((b, r, Q, routed, l1, F(pi, Q)))
        stage[(b, r)] = W
    # two-stage witness prefix for b = 4: W_2^{R_2} W_3^{R_3}, lookahead R_2 >= 3 L_3/L_2
    b = 4
    m, P, c, d, L = params(b)
    W2, W3 = stage[(4, 2)], stage[(4, 3)]
    R2 = -(-3 * len(W3) // len(W2))
    T2 = R2 * len(W2)
    R3 = -(-3 * (T2 + 3) // len(W3))
    seq_len = T2 + R3 * len(W3)
    # exact parity counts at the two stage ends
    par2 = sum(1 if a % 2 == 0 else -1 for a in W2)
    par3 = sum(1 if a % 2 == 0 else -1 for a in W3)
    Pi_T2 = F(R2 * par2, T2)
    Pi_T3 = F(R2 * par2 + R3 * par3, seq_len)
    check(T2 >= 3 * len(W3), "S6 lookahead T_2 >= 3 L_3: b=4")
    out.append(("prefix", R2, T2, R3, seq_len, Pi_T2, Pi_T3, P))
    return out


# ----------------------------------------------------------------------------------
# Section 7: frontier beyond P
# ----------------------------------------------------------------------------------

def Phi(eta, b):
    """delta <= Phi(eta): b(m-1)eta + bm * sum_{n>=1} min(b^{-n-1}, eta)."""
    m = b // 2
    if eta <= 0:
        return F(0)
    s = F(0)
    n = 1
    while F(1, b ** (n + 1)) > eta:
        s += eta
        n += 1
    s += F(1, b ** n) / (b - 1)          # sum_{k>=n} b^{-k-1} = b^{-n}/(b-1)
    return b * (m - 1) * eta + b * m * s


def section7():
    rows = []
    for b in (4, 6, 10):
        m, P, c, d, L = params(b)
        deltas = [(F(1, 10 ** k), "1e-%d" % k) for k in (1, 2, 3, 4, 6)]
        deltas += [(P / 2, "P/2"), (P * F(99, 100), "0.99P")]
        for delta, k in deltas:
            if not 0 < delta < P:
                continue
            p = P + delta
            # z-only construction with the exact minimal x = b*alpha = delta/(bc-1):
            # constraint (c) then holds with EQUALITY, c(p-(b-1)x) = P c'.
            x = delta / (b * c - 1)
            alpha = x / b
            check(alpha == delta * (2 * m - 1) / (2 * m * (2 * m * m - 2 * m + 1)),
                  "S7 alpha closed form delta(2m-1)/(2m(2m^2-2m+1)): b=%d" % b)
            check(c * (p - (b - 1) * x) == P * (c - delta - x), "S7 (c) equality case: b=%d" % b)
            g1 = p / b + alpha
            cone = c - delta - x                     # c' = 1 - p - b*alpha
            cp = 1 - p
            Lp = (c / P) * (p / b - (b - 1) * alpha)
            # exact constraints (a)-(d) of the note
            check(cone > 0, "S7 c'>0: b=%d" % b)
            check(Lp <= (b - 1) * g1, "S7 (a) O lower: b=%d" % b)
            check(Lp * (1 / cone - 1 / c) <= x, "S7 (c) E lower z<=L': b=%d" % b)
            check(0 < Lp < cp and Lp <= p, "S7 (d) knot order: b=%d" % b)
            brg = Branches(b, cp, Lp)
            for j in range(b - 1):
                check((j - p * (j % 2) + brg.S(j, F(1))) == (j + 1 - p * ((j + 1) % 2) + brg.S(j + 1, F(0))),
                      "S7 junction gluing: b=%d" % b)
            check(brg.E(F(1)) == 1 + p and brg.O(F(1)) == cp, "S7 cell masses (1+p)/b,(1-p)/b: b=%d" % b)
            nv = verify_tail_inequalities(b, p, cp, Lp, cone, g1, alpha,
                                          "frontier b=%d delta=%s" % (b, k))
            # rigorous lower bound: eta must satisfy Phi(eta) >= delta.  Bisection on
            # dyadic rationals gives an exact certified eta_lo with Phi(eta_lo) < delta.
            lo, hi = F(0), F(1)
            for _ in range(60):
                mid = (lo + hi) / 2
                if Phi(mid, b) < delta:
                    lo = mid
                else:
                    hi = mid
            check(Phi(lo, b) < delta, "S7 certified lower bound: b=%d" % b)
            check(lo < alpha, "S7 window nonempty lower<upper: b=%d" % b)
            rows.append((b, k, lo, alpha, nv))
    return rows


# ----------------------------------------------------------------------------------

def fmt_lo(q, digits=12):
    """Exact rational rounded downward (toward -infinity) to fixed-point decimal (no floats)."""
    scale = 10 ** digits
    scaled = (q.numerator * scale) // q.denominator
    sign = "-" if scaled < 0 else ""
    mag = -scaled if scaled < 0 else scaled
    ip, fp = divmod(mag, scale)
    return "%s%d.%0*d" % (sign, ip, digits, fp)


def fmt_hi(q, digits=12):
    """Exact rational rounded upward (toward +infinity) to fixed-point decimal (no floats)."""
    scale = 10 ** digits
    scaled = -((-q.numerator * scale) // q.denominator)
    sign = "-" if scaled < 0 else ""
    mag = -scaled if scaled < 0 else scaled
    ip, fp = divmod(mag, scale)
    return "%s%d.%0*d" % (sign, ip, digits, fp)


def zero_float_audit():
    """AST audit of this file: no float literals, no float()/math/random imports."""
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            check(not isinstance(node.value, (float, complex)), "S0 no float literal")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            check(node.func.id not in ("float", "complex", "round"), "S0 no float()/round()")
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names] + [getattr(node, "module", None) or ""]
            check(not any(n in ("math", "random", "numpy", "decimal", "cmath") for n in names),
                  "S0 no float-bearing imports")


def main():
    out = sys.stdout.write
    out("Phase 64 W1-W parity threshold (Opus) -- exact zero-float checks\n")
    zero_float_audit()
    out("[0] zero-float AST audit OK\n")
    section1()
    out("[1] knots/slopes: even bases 4..256 OK\n")
    nv = section2()
    out("[2] three tail inequalities on full polygon: %d vertex evaluations OK\n" % nv)
    section3()
    out("[3] D1 chain and equality-case identities OK\n")
    summary, gchecks = section4()
    for (b, nit, nk, gap) in summary:
        out("[4] b=%d iterations=%d knots=%d last sup-gap<=%s\n" % (b, nit, nk, fmt_hi(gap)))
    out("[4] grid checks %d OK\n" % gchecks)
    best, n = section5()
    sep, trip, lhs, rhs = best
    out("[5] b=4 non-Markov: triple %s, mu[kji]mu[j] in [%s,%s], mu[kj]mu[ji] in [%s,%s] (n=%d)\n"
        % (trip, fmt_lo(lhs[0]), fmt_hi(lhs[1]), fmt_lo(rhs[0]), fmt_hi(rhs[1]), n))
    for row in section6():
        if row[0] == "prefix":
            _, R2, T2, R3, N, p2, p3, P = row
            out("[6] b=4 prefix: R2=%d T2=%d R3=%d N=%d Pi_T2~%s Pi_N~%s P~%s\n"
                % (R2, T2, R3, N, fmt_lo(p2), fmt_lo(p3), fmt_lo(P)))
        else:
            b, r, Q, routed, l1, pi = row
            out("[6] b=%d r=%d Euler length Q=%d routed=%d l1<=%s (%s) parity~%s\n"
                % (b, r, Q, routed, fmt_hi(l1), l1, fmt_lo(pi)))
    for (b, k, lo, alpha, nv) in section7():
        out("[7] b=%d delta=%s  excess in [%s, %s] (alpha=%s)  (%d vertices)\n"
            % (b, k, fmt_lo(lo, 14), fmt_hi(alpha, 14), alpha, nv))
    total = sum(COUNTS.values())
    out("check families: %d, total exact checks: %d\n" % (len(COUNTS), total))
    for k in sorted(COUNTS):
        out("  %-55s %d\n" % (k, COUNTS[k]))
    out("ALL CHECKS PASSED\n")


if __name__ == "__main__":
    main()
