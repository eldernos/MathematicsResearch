"""Exact finite controls for the Phase 86 E endpoint note (notes/phase86/Endpoints).

Python 3, standard library only, no input files, no network.  Every check goes
through require(), never `assert`, so `python3 -O` performs the same checks.
Run `python3 checker.py` (full) or `python3 checker.py --quick`.

Everything printed is a finite statement: certified enclosures of finitely many
partial sums with explicit tail bounds, exact polynomial identities over Q, exact
linear algebra over Q, and toy-scale prefix measurements.  No statement printed
here is an asymptotic theorem, and none concerns the digits of ln 2, pi^2 or
zeta(3) beyond the finitely many positions actually computed.
"""

import itertools
import math
import sys
from fractions import Fraction as Fr

QUICK = "--quick" in sys.argv[1:]
PREC = 160 if QUICK else 400          # target for the seven identity comparisons
CHECKS = 0


def require(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise ValueError(message)


# ---------------------------------------------------------------- intervals
class I:
    """Closed interval [c - r, c + r] with rational centre and radius."""

    __slots__ = ("c", "r")

    def __init__(self, c, r=Fr(0)):
        self.c, self.r = Fr(c), Fr(r)
        require(self.r >= 0, "negative radius")

    def rnd(self):
        s = 1 << (PREC + 8)
        c = Fr(round(self.c * s), s)
        return I(c, self.r + abs(c - self.c))

    def __add__(self, o):
        o = o if isinstance(o, I) else I(o)
        return I(self.c + o.c, self.r + o.r).rnd()

    __radd__ = __add__

    def __neg__(self):
        return I(-self.c, self.r)

    def __sub__(self, o):
        o = o if isinstance(o, I) else I(o)
        return self + (-o)

    def __rsub__(self, o):
        return I(o) - self

    def __mul__(self, o):
        o = o if isinstance(o, I) else I(o)
        return I(self.c * o.c, abs(self.c) * o.r + abs(o.c) * self.r + self.r * o.r).rnd()

    __rmul__ = __mul__

    def lo(self):
        return self.c - self.r

    def hi(self):
        return self.c + self.r


def agree(x, y, bits=PREC):
    """Check overlap and an absolute error target separately, by rational arithmetic."""
    d = abs(x.c - y.c)
    rad = x.r + y.r
    require(d <= rad, "enclosures disagree")
    require(d + rad < Fr(1, 2 ** bits), "difference exceeds target")
    return -bits


def series(term, n_max, tail):
    """Exact partial sum of term(n), n = 1..n_max, plus a tail radius."""
    s = Fr(0)
    for n in range(1, n_max + 1):
        s += term(n)
    return I(s, tail).rnd()


# ------------------------------------------------- 1. constants, identities
M = PREC + 30                              # number of dyadic terms

# Independent constants (series different from the packet sources).
def ln2_atanh():
    # ln 2 = 2 atanh(1/3) = sum_k 2/((2k+1) 3^(2k+1)); tail <= first omitted * 9/8
    K = PREC // 3 + 10
    s = sum(Fr(2, (2 * k + 1) * 3 ** (2 * k + 1)) for k in range(K))
    return I(s, Fr(2, (2 * K + 1) * 3 ** (2 * K + 1)) * Fr(9, 8)).rnd()


def atan_inv(q, terms):
    s = sum(Fr((-1) ** k, (2 * k + 1) * q ** (2 * k + 1)) for k in range(terms))
    return I(s, Fr(1, (2 * terms + 1) * q ** (2 * terms + 1))).rnd()


def pi_machin():
    t = PREC // 4 + 10
    return 16 * atan_inv(5, t) - 4 * atan_inv(239, t)


def zeta3_apery():
    # zeta(3) = (5/2) sum (-1)^(n+1) / (n^3 C(2n,n)); alternating, decreasing
    n_max = PREC // 2 + 10
    s, c = Fr(0), 1
    for n in range(1, n_max + 1):
        c = c * 2 * (2 * n - 1) // n          # C(2n, n)
        s += Fr((-1) ** (n + 1), n ** 3 * c)
    nxt = n_max + 1
    cn = c * 2 * (2 * nxt - 1) // nxt
    return I(Fr(5, 2) * s, Fr(5, 2) * Fr(1, nxt ** 3 * cn)).rnd()


L_ind = ln2_atanh()
PI = pi_machin()
PI2 = PI * PI
Z3 = zeta3_apery()

# Packet sources X_s = sum over odd m of 2^-m (m^-s + 1/(2 (m+1)^s)).
def packet(s, m):
    return Fr(1, 2 ** m) * (Fr(1, m ** s) + Fr(1, 2 * (m + 1) ** s))


def packet_sum(s, pred=lambda m: True, start=1, stop=None):
    stop = stop if stop is not None else M
    tot = Fr(0)
    for m in range(start, stop + 1, 2):
        if pred(m):
            tot += packet(s, m)
    return tot


Ltot = I(packet_sum(1), Fr(1, 2 ** M)).rnd()
Dtot = I(packet_sum(2), Fr(1, 2 ** M)).rnd()
Ttot = I(packet_sum(3), Fr(1, 2 ** M)).rnd()

# Regrouping: packets through odd m equal the plain series through m+1, exactly.
for s in (1, 2, 3):
    for cut in (1, 7, 31, 101):
        a = packet_sum(s, stop=cut)
        b = sum(Fr(1, 2 ** n * n ** s) for n in range(1, cut + 2))
        require(a == b, "packet regrouping")

e_L = agree(Ltot, L_ind)
e_D = agree(Dtot, PI2 * Fr(1, 12) - Ltot * Ltot * Fr(1, 2))
e_T = agree(Ttot, Z3 * Fr(7, 8) - PI2 * Ltot * Fr(1, 12) + Ltot * Ltot * Ltot * Fr(1, 6))
e_pi2 = agree(PI2, 12 * Dtot + 6 * Ltot * Ltot)
e_z3 = agree(Z3, Fr(8, 7) * (Ttot + Ltot * Dtot + Ltot * Ltot * Ltot * Fr(1, 3)))
print(f"identities (certified enclosures, {PREC}-bit target, {M} dyadic terms + tail <= 2^-{M}):")
print(f"  L = 2 atanh(1/3): |diff| < 2^{e_L}")
print(f"  D = pi^2/12 - L^2/2: |diff| < 2^{e_D}")
print(f"  T = 7 zeta(3)/8 - pi^2 L/12 + L^3/6: |diff| < 2^{e_T}")
print(f"  pi^2 = 12 D + 6 L^2: |diff| < 2^{e_pi2}")
print(f"  zeta(3) = (8/7)(T + L D + L^3/3): |diff| < 2^{e_z3}")
scale = 10 ** 15
lo, hi = math.floor(PI2.lo() * scale), math.ceil(PI2.hi() * scale)
print(f"  (pi by Machin, zeta(3) by the Apery series, L by atanh(1/3); "
      f"pi^2 lies in [{lo // scale}.{lo % scale:015d}, {hi // scale}.{hi % scale:015d}])")

# Rational-weight series: pi^2 = 12 sum H_n/(n 2^n), zeta(3) = (8/7) sum H_n^2/(n 2^n).
# Tail bound: H_n <= n, so H_n^k/n <= n for k <= 2, and sum_{n>M} n 2^-n = (M+2) 2^-M.
H = Fr(0)
sH, sH2 = Fr(0), Fr(0)
for n in range(1, M + 1):
    H += Fr(1, n)
    sH += H / (n * 2 ** n)
    sH2 += H * H / (n * 2 ** n)
tail = Fr(M + 2, 2 ** M)
e_h1 = agree(I(12 * sH, 12 * tail).rnd(), PI2)
e_h2 = agree(I(Fr(8, 7) * sH2, Fr(8, 7) * tail).rnd(), Z3)
print(f"  pi^2 = 12 sum H_n/(n 2^n): |diff| < 2^{e_h1}; "
      f"zeta(3) = (8/7) sum H_n^2/(n 2^n): |diff| < 2^{e_h2}")

# Exact coefficient identities behind the rational series (Cauchy products):
#   [x^n] (Li2 + l^2/2) = H_n/n,   [x^n] (Li3 + l Li2 + l^3/3) = H_n^2/n,  l = -log(1-x).
NC = 30 if QUICK else 80
inv = [Fr(0)] + [Fr(1, n) for n in range(1, NC + 1)]
inv2 = [Fr(0)] + [Fr(1, n * n) for n in range(1, NC + 1)]
inv3 = [Fr(0)] + [Fr(1, n ** 3) for n in range(1, NC + 1)]


def conv(a, b):
    return [sum(a[i] * b[n - i] for i in range(n + 1)) for n in range(NC + 1)]


l2 = conv(inv, inv)
l3 = conv(l2, inv)
lD = conv(inv, inv2)
Hn = Fr(0)
for n in range(1, NC + 1):
    Hn += Fr(1, n)
    require(inv2[n] + l2[n] / 2 == Hn / n, "Li2 + l^2/2 coefficient")
    require(inv3[n] + lD[n] + l3[n] / 3 == Hn * Hn / n, "Li3 + l Li2 + l^3/3 coefficient")
    require(lD[n] == Fr(2) * (Hn - Fr(1, n)) / n ** 2
            + sum(Fr(1, k * k) for k in range(1, n)) / n, "partial fractions")
print(f"  exact Cauchy-product coefficients checked for n = 1..{NC}")

# Positive differences used in the prefix section: totals minus each allocation on a
# set missing the packet m are positive (all weights positive).
require(Ltot.lo() > 0 and Dtot.lo() > 0 and Ttot.lo() > 0, "positive totals")


# ------------------------------------------- 2. exact polynomial algebra over Q
class P:
    """Sparse polynomial: {exponent tuple: Fraction}."""

    def __init__(self, nv, d=None):
        self.nv, self.d = nv, dict(d or {})

    @staticmethod
    def var(nv, i):
        e = [0] * nv
        e[i] = 1
        return P(nv, {tuple(e): Fr(1)})

    @staticmethod
    def const(nv, c):
        return P(nv, {(0,) * nv: Fr(c)} if c else {})

    def clean(self):
        self.d = {k: v for k, v in self.d.items() if v}
        return self

    def __add__(self, o):
        o = o if isinstance(o, P) else P.const(self.nv, o)
        d = dict(self.d)
        for k, v in o.d.items():
            d[k] = d.get(k, 0) + v
        return P(self.nv, d).clean()

    __radd__ = __add__

    def __neg__(self):
        return P(self.nv, {k: -v for k, v in self.d.items()})

    def __sub__(self, o):
        return self + (-o if isinstance(o, P) else -Fr(o))

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, P):
            return P(self.nv, {k: v * Fr(o) for k, v in self.d.items()}).clean()
        d = {}
        for k1, v1 in self.d.items():
            for k2, v2 in o.d.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                d[k] = d.get(k, 0) + v1 * v2
        return P(self.nv, d).clean()

    __rmul__ = __mul__

    def __pow__(self, n):
        r = P.const(self.nv, 1)
        for _ in range(n):
            r = r * self
        return r

    def is_zero(self):
        return not self.d

    def deriv(self, i):
        d = {}
        for k, v in self.d.items():
            if k[i]:
                kk = list(k)
                kk[i] -= 1
                d[tuple(kk)] = d.get(tuple(kk), 0) + v * k[i]
        return P(self.nv, d).clean()

    def subst(self, images):
        out = P.const(images[0].nv, 0)
        for k, v in self.d.items():
            t = P.const(images[0].nv, v)
            for i, e in enumerate(k):
                if e:
                    t = t * images[i] ** e
            out = out + t
        return out


def tri(l, d, t):
    return (l, 12 * d + 6 * l * l, Fr(8, 7) * (t + l * d + l * l * l * Fr(1, 3)))


def add_alloc(l, d, t, Lsym):
    return (l, 12 * d + 6 * Lsym * l, Fr(8, 7) * (t + Lsym * d + Lsym * Lsym * l * Fr(1, 3)))


# 2a. Triangular map: polynomial inverse, constant Jacobian 96/7.
nv = 3
l, d, t = (P.var(nv, i) for i in range(3))
y = tri(l, d, t)
inv_l = l
inv_d = (d - 6 * l * l) * Fr(1, 12)
inv_t = t * Fr(7, 8) - inv_l * inv_d - inv_l ** 3 * Fr(1, 3)
comp = [c.subst([inv_l, inv_d, inv_t]) for c in y]
require(all((c - v).is_zero() for c, v in zip(comp, (l, d, t))), "Phi o Phi^-1 = id")
back = [c.subst(list(y)) for c in (inv_l, inv_d, inv_t)]
require(all((c - v).is_zero() for c, v in zip(back, (l, d, t))), "Phi^-1 o Phi = id")
J = [[y[i].deriv(j) for j in range(3)] for i in range(3)]
det = (J[0][0] * (J[1][1] * J[2][2] - J[1][2] * J[2][1])
       - J[0][1] * (J[1][0] * J[2][2] - J[1][2] * J[2][0])
       + J[0][2] * (J[1][0] * J[2][1] - J[1][1] * J[2][0]))
require((det - Fr(96, 7)).is_zero(), "Jacobian")
print("algebra: triangular map Phi has polynomial inverse over Q and Jacobian 96/7 (exact)")

# 2b. Cross terms on disjoint pieces a, b (6 variables) and exact additivity of the
# additive allocation (L kept as a symbol, variable 6).
nv = 7
v = [P.var(nv, i) for i in range(nv)]
al, ad, at, bl, bd, bt, LS = v
ya, yb, yab = tri(al, ad, at), tri(bl, bd, bt), tri(al + bl, ad + bd, at + bt)
require((yab[0] - ya[0] - yb[0]).is_zero(), "L additive")
require((yab[1] - ya[1] - yb[1] - 12 * al * bl).is_zero(), "P^tri cross term")
require((yab[2] - ya[2] - yb[2]
         - Fr(8, 7) * (al * bd + bl * ad + al * bl * (al + bl))).is_zero(), "Z^tri cross term")
za, zb, zab = add_alloc(al, ad, at, LS), add_alloc(bl, bd, bt, LS), add_alloc(al + bl, ad + bd, at + bt, LS)
require(all((zab[i] - za[i] - zb[i]).is_zero() for i in range(3)), "additive allocation")
print("  disjoint S,R: P^tri(S+R)-P^tri(S)-P^tri(R) = 12 L(S)L(R); "
      "Z^tri cross = (8/7)(L(S)D(R)+L(R)D(S)+L(S)L(R)(L(S)+L(R))); additive allocation exact")

# 2c. For deg f < A the alternating sum over all subsets vanishes.
def incl_excl(A, comp_index, build):
    nvv = 3 * A
    vv = [P.var(nvv, i) for i in range(nvv)]
    tot = P.const(nvv, 0)
    full = None
    for k in range(1, A + 1):
        for Iset in itertools.combinations(range(A), k):
            ll = sum((vv[3 * a] for a in Iset), P.const(nvv, 0))
            dd = sum((vv[3 * a + 1] for a in Iset), P.const(nvv, 0))
            tt = sum((vv[3 * a + 2] for a in Iset), P.const(nvv, 0))
            f = build(ll, dd, tt)[comp_index]
            if k == A:
                full = f
            else:
                tot = tot + f * ((-1) ** (A - k + 1))
    return tot, full


for A, ci, name in ((2, 0, "ln2"), (3, 1, "pi^2"), (4, 2, "zeta(3)")):
    s_, full = incl_excl(A, ci, tri)
    require((s_ - full).is_zero(), "inclusion-exclusion " + name)
s_, full = incl_excl(3, 2, tri)
diff_ = full - s_
require(not diff_.is_zero(), "3 atoms do not recover zeta(3)")
mono = {k: v for k, v in diff_.d.items()}
require(mono == {(1, 0, 0, 1, 0, 0, 1, 0, 0): Fr(16, 7)}, "3-atom zeta(3) defect is (16/7) l1 l2 l3")
s_, full = incl_excl(2, 1, tri)
require(((full - s_) - 12 * P.var(6, 0) * P.var(6, 3)).is_zero(), "2-atom pi^2 defect")
print("  inclusion-exclusion over proper unions recovers ln2 from 2 atoms, pi^2 from 3, zeta(3) from 4;"
      " defects: pi^2 from 2 atoms = 12 l1 l2, zeta(3) from 3 atoms = (16/7) l1 l2 l3")


# ---------------------------- 3. exceptional characters on the attainable space
def nullspace(rows, ncols):
    """Basis of {h in Q^ncols : row . h = 0 for every row}."""
    mat = [list(r) for r in rows if any(r)]
    piv_cols, r = [], 0
    for c in range(ncols):
        p = next((i for i in range(r, len(mat)) if mat[i][c] != 0), None)
        if p is None:
            continue
        mat[r], mat[p] = mat[p], mat[r]
        pv = mat[r][c]
        mat[r] = [x / pv for x in mat[r]]
        for i in range(len(mat)):
            if i != r and mat[i][c] != 0:
                f = mat[i][c]
                mat[i] = [a - f * b for a, b in zip(mat[i], mat[r])]
        piv_cols.append(c)
        r += 1
        if r == len(mat):
            break
    free = [c for c in range(ncols) if c not in piv_cols]
    basis = []
    for fc in free:
        vec = [Fr(0)] * ncols
        vec[fc] = Fr(1)
        for i, pc in enumerate(piv_cols):
            vec[pc] = -mat[i][fc]
        basis.append(vec)
    return basis


def rank(rows):
    if not rows:
        return 0
    return len(rows[0]) - len(nullspace(rows, len(rows[0])))


def family_system(A, sets, construction):
    """Generic computation.  Atom coordinates y[s][a], last atom = X_s - others.
    L, D, T are independent symbols.  Returns (rows, const parts) for the
    unknowns h[j][comp]."""
    nfree = 3 * (A - 1)
    nvv = nfree + 3
    V = [P.var(nvv, i) for i in range(nvv)]
    Ls, Ds, Ts = V[nfree], V[nfree + 1], V[nfree + 2]
    tots = (Ls, Ds, Ts)
    atoms = []
    for s_ in range(3):
        row = [V[s_ * (A - 1) + a] for a in range(A - 1)]
        row.append(tots[s_] - sum(row, P.const(nvv, 0)))
        atoms.append(row)
    comps = []
    for S in sets:
        ll, dd, tt = (sum((atoms[s_][a] for a in S), P.const(nvv, 0)) for s_ in range(3))
        comps.extend(tri(ll, dd, tt) if construction == "tri" else add_alloc(ll, dd, tt, Ls))
    keys = {}
    consts = []
    for f in comps:
        for k in f.d:
            if any(k[:nfree]):
                keys.setdefault(k, len(keys))
        consts.append(P(nvv, {k: v for k, v in f.d.items() if not any(k[:nfree])}))
    rows = [[Fr(0)] * len(comps) for _ in keys]
    for j, f in enumerate(comps):
        for k, v in f.d.items():
            if k in keys:
                rows[keys[k]][j] = v
    return rows, consts, nvv, nfree


def endpoint_values(nvv, nfree):
    V = [P.var(nvv, i) for i in range(nvv)]
    Ls, Ds, Ts = V[nfree], V[nfree + 1], V[nfree + 2]
    return (Ls, 12 * Ds + 6 * Ls * Ls, Fr(8, 7) * (Ts + Ls * Ds + Ls ** 3 * Fr(1, 3)))


def value_of(const_poly, nvv, nfree):
    """Write a constant part as c1 ln2 + c2 pi^2 + c3 zeta(3); require no residual."""
    g = endpoint_values(nvv, nfree)
    e = [0] * nvv
    e[nfree + 2] = 1
    c3 = const_poly.d.get(tuple(e), Fr(0)) * Fr(7, 8)
    e = [0] * nvv
    e[nfree + 1] = 1
    c2 = const_poly.d.get(tuple(e), Fr(0)) / 12
    e = [0] * nvv
    e[nfree] = 1
    c1 = const_poly.d.get(tuple(e), Fr(0))
    resid = const_poly - g[0] * c1 - g[1] * c2 - g[2] * c3
    require(resid.is_zero(), "exceptional value outside the span of ln2, pi^2, zeta(3)")
    return (c1, c2, c3)


def patterns(A, sets):
    return sorted({tuple(1 if a in S else 0 for S in sets) for a in range(A)})


def predicted_rows(A, sets, construction):
    """Combinatorial criterion (README section 5).  Unknown order: h[j][comp]."""
    k = len(sets)
    pats = patterns(A, sets)
    rows = []

    def add_const_rows(fun_list):
        # each function of h is linear; require all values equal to the first
        base = fun_list[0]
        for f in fun_list[1:]:
            rows.append([a - b for a, b in zip(f, base)])

    for comp in range(3):
        def lin(weight):
            r = [Fr(0)] * (3 * k)
            for j in range(k):
                r[3 * j + comp] = Fr(weight[j])
            return r
        if construction == "add" or comp == 0:
            add_const_rows([lin(p) for p in pats])
        elif comp == 1:
            add_const_rows([lin([a * b for a, b in zip(p, q)]) for p in pats for q in pats])
        else:
            add_const_rows([lin([a * b * c for a, b, c in zip(p, q, r_)])
                            for p in pats for q in pats for r_ in pats])
    return rows


def check_family(A, sets, construction):
    rows, consts, nvv, nfree = family_system(A, sets, construction)
    ker = nullspace(rows, 3 * len(sets))
    pred = nullspace(predicted_rows(A, sets, construction), 3 * len(sets))
    require(len(ker) == len(pred), "criterion dimension")
    for vec in pred:
        for r in rows:
            require(sum(a * b for a, b in zip(r, vec)) == 0, "criterion vector not exceptional")
    vals = []
    for vec in ker:
        cp = P.const(nvv, 0)
        for c, w in zip(consts, vec):
            if w:
                cp = cp + c * w
        vals.append(list(value_of(cp, nvv, nfree)))
    vis = []
    for idx in range(3):
        unit = [Fr(1) if i == idx else Fr(0) for i in range(3)]
        vis.append(rank(vals + [unit]) == rank(vals) if vals else False)
    return len(ker), rank(vals) if vals else 0, vis


def proper_unions(A):
    return [frozenset(c) for k in range(1, A) for c in itertools.combinations(range(A), k)]


NAMES = ("ln2", "pi^2", "zeta(3)")
print("exceptional characters (generic: L, D, T independent symbols; criterion of README section 5 "
      "compared exactly):")
for construction in ("tri", "add"):
    require(check_family(1, [{0}], construction) == (3, 3, [True] * 3), "all labels")
    print(f"  {construction} all labels: kernel dim 3, value rank 3")
    for A in (2, 3, 4):
        sets = proper_unions(A)
        kdim, vdim, vis = check_family(A, sets, construction)
        require(all(set(range(A)) - s in sets for s in sets), "complement closure")
        if construction == "tri":
            require((kdim, vdim) == {2: (1, 1), 3: (5, 2), 4: (17, 3)}[A]
                    and vis == [i < A - 1 for i in range(3)], "triangular pairs")
        seen = ",".join(n for n, f in zip(NAMES, vis) if f) or "none"
        print(f"  {construction} A={A} atoms, all {len(sets)} proper unions: kernel dim {kdim}, "
              f"value rank {vdim}, visible rows: {seen}")

# Complementary pair (A = 2) in detail, and multiple complementary pairs (A = 4 atoms
# from two independent splittings S1, S2): sets S1, S1^c, S2, S2^c.
cp_sets = [frozenset({0, 1}), frozenset({2, 3}), frozenset({0, 2}), frozenset({1, 3})]
for construction in ("tri", "add"):
    kdim, vdim, vis = check_family(4, cp_sets, construction)
    seen = ",".join(n for n, f in zip(NAMES, vis) if f) or "none"
    print(f"  {construction}: two complementary pairs (S1,S1^c,S2,S2^c), 4 atoms: kernel dim {kdim}, "
          f"visible: {seen}")
dup = [frozenset({0}), frozenset({0}), frozenset({1})]
kdim, vdim, vis = check_family(2, dup, "tri")
print(f"  tri: duplicate set (S,S,S^c): kernel dim {kdim}, value rank {vdim} (extra kernel has value 0)")

# Criterion compared with the generic computation on every nonempty subfamily for A = 3
# and on deterministic subfamilies for A = 4.
count = 0
for A in ((3,) if QUICK else (3, 4)):
    U = proper_unions(A)
    if A == 3:
        fams = [list(c) for k in range(1, len(U) + 1) for c in itertools.combinations(U, k)]
    else:
        fams = [[U[i] for i in range(len(U)) if (seed >> i) & 1] for seed in range(1, 1 << len(U), 409)]
    for fam in fams:
        for construction in ("tri", "add"):
            check_family(A, fam, construction)
            count += 1
print(f"  criterion = generic kernel on {count} (family, construction) cases")


# Minimal families making pi^2 (order 2) or zeta(3) (order 3) visible in the
# triangular construction, by the combinatorial criterion (validated above).
def visible_order(A, fam, order):
    pats = patterns(A, fam)
    k = len(fam)
    # unknowns: mu_1..mu_k, c ; equations: mu(p cap q [cap r]) - c = 0
    rows = []
    tuples = itertools.product(pats, repeat=order)
    for tup in tuples:
        w = [1] * k
        for p in tup:
            w = [a * b for a, b in zip(w, p)]
        rows.append([Fr(x) for x in w] + [Fr(-1)])
    ns = nullspace(rows, k + 1)
    return any(vec[-1] != 0 for vec in ns)


def minimal_family(order, atom_counts):
    best = None
    for A in atom_counts:
        U = proper_unions(A)
        for size in range(1, len(U) + 1):
            if best is not None and size >= best[0]:
                break
            hit = next((c for c in itertools.combinations(U, size) if visible_order(A, list(c), order)), None)
            if hit is not None:
                best = (size, A, hit)
                break
    return best


for order, name, counts in ((2, "pi^2", (3, 4)), (3, "zeta(3)", (4,))):
    if QUICK and order == 3:
        print("  minimal family for zeta(3): skipped in --quick")
        continue
    size, A, fam = minimal_family(order, counts)
    pretty = " ".join("{" + ",".join(str(a + 1) for a in sorted(S)) + "}" for S in fam)
    print(f"  minimal triangular family exposing {name}: {size} proper unions of {A} atoms: {pretty}")
    require(not any(visible_order(A2, list(c), order)
                    for A2 in counts for s2 in range(1, size)
                    for c in itertools.combinations(proper_unions(A2), s2)), "minimality")


# ------------------------------------------ 4. numerical checked examples (toy)
# Toy partition of the packets by (m-1)/2 mod A (deterministic, NOT the random law).
def atom_sums(A, a, s):
    return I(packet_sum(s, lambda m: ((m - 1) // 2) % A == a), Fr(1, 2 ** M)).rnd()


for A, name, target in ((3, "pi^2", PI2), (4, "zeta(3)", Z3)):
    X = [[atom_sums(A, a, s) for s in (1, 2, 3)] for a in range(A)]
    acc = I(0)
    for k in range(1, A):
        for Iset in itertools.combinations(range(A), k):
            ll = sum((X[a][0] for a in Iset), I(0))
            dd = sum((X[a][1] for a in Iset), I(0))
            tt = sum((X[a][2] for a in Iset), I(0))
            val = 12 * dd + 6 * ll * ll if A == 3 else Fr(8, 7) * (tt + ll * dd + ll * ll * ll * Fr(1, 3))
            acc = acc + val * ((-1) ** (A - 1 - k))
    e_ = agree(acc, target, PREC + 1)
    print(f"toy residue-class partition, {A} atoms: alternating sum of {2 ** A - 2} triangular "
          f"{'P' if A == 3 else 'Z'}-values vs {name}: |diff| < 2^{e_}")

Sx = [atom_sums(2, 0, s) for s in (1, 2, 3)]
Rx = [atom_sums(2, 1, s) for s in (1, 2, 3)]
Ptri = lambda x: 12 * x[1] + 6 * x[0] * x[0]
Padd = lambda x: 12 * x[1] + 6 * Ltot * x[0]
cross = Ptri([a + b for a, b in zip(Sx, Rx)]) - Ptri(Sx) - Ptri(Rx)
agree(cross, 12 * Sx[0] * Rx[0])
agree(Padd(Sx) + Padd(Rx), PI2)
print(f"toy complementary pair (m = 1 mod 4 | m = 3 mod 4, approximate): P^tri(S)={float(Ptri(Sx).c):.12f}, "
      f"P^tri(R)={float(Ptri(Rx).c):.12f}, defect 12 L(S)L(R)={float(cross.c):.12f}; "
      f"|P^add(S)+P^add(R)-pi^2| < 2^-{PREC}")


# ------------------------------------------------ 5. prefix boundary (toy scale)
def floor_iv(x):
    lo, hi = math.floor(x.lo()), math.floor(x.hi())
    require(lo == hi, "ambiguous floor; raise PREC")
    return lo


def prefix(gamma, delta, b, kmax):
    """Largest k <= kmax with floor(b^k gamma) = floor(b^k (gamma - delta))."""
    y = gamma - delta
    require(floor_iv(gamma) == floor_iv(y), "integer parts")
    best = 0
    for k in range(kmax + 1):
        if floor_iv(gamma * Fr(b) ** k) == floor_iv(y * Fr(b) ** k):
            best = k
        else:
            break
    for k in range(best + 1, kmax + 1):          # monotonicity: never agrees again
        require(floor_iv(gamma * Fr(b) ** k) != floor_iv(y * Fr(b) ** k), "prefix monotone")
    return best


def ilog_b_inv(delta, b):
    """J = floor(log_b(1/delta)) for a positive enclosure."""
    j = 0
    while Fr(b) ** (j + 1) * delta.hi() <= 1:
        j += 1
    require(Fr(b) ** (j + 1) * delta.lo() > 1, "ambiguous J")
    return j


m0s = (61, 125) if QUICK else (61, 125, 251)
print("prefix boundary toy (complement = packets m >= m0, m = m0 mod 4; finite measurement):")
for m0 in m0s:
    dL = I(packet_sum(1, lambda m: m % 4 == m0 % 4, start=m0), Fr(1, 2 ** M)).rnd()
    dD = I(packet_sum(2, lambda m: m % 4 == m0 % 4, start=m0), Fr(1, 2 ** M)).rnd()
    dT = I(packet_sum(3, lambda m: m % 4 == m0 % 4, start=m0), Fr(1, 2 ** M)).rnd()
    require(dL.lo() >= Fr(1, 2 ** m0 * m0) and dL.hi() <= Fr(2, 2 ** m0 * m0), "delta_L bounds")
    h, a, c = Fr(0), Fr(0), Fr(0)
    for n in range(1, M + 1):
        h += Fr(1, n)
        if n >= m0 and (n - m0) % 4 in (0, 1):
            a += h / (n * 2 ** n)
            c += h ** 2 / (n * 2 ** n)
    l_sel = Ltot - dL
    deltas = {"ln2": (Ltot, dL),
              "pi^2(add)": (PI2, 12 * dD + 6 * Ltot * dL),
              "pi^2(tri)": (PI2, 12 * dD + 6 * dL * (2 * Ltot - dL)),
              "pi^2(harm)": (PI2, 12 * I(a, tail)),
              "zeta3(harm)": (Z3, Fr(8, 7) * I(c, tail)),
              "zeta3(tri)": (Z3, Fr(8, 7) * (dT + dL * Dtot + l_sel * dD
                             + dL * (Ltot * Ltot + Ltot * l_sel + l_sel * l_sel) * Fr(1, 3))),
              "zeta3(add)": (Z3, Fr(8, 7) * (dT + Ltot * dD + Ltot * Ltot * dL * Fr(1, 3)))}
    parts = []
    for name, (g, dl) in deltas.items():
        require(dl.lo() > 0, "positive defect")
        for b in (2, 10):
            Jb = ilog_b_inv(dl, b)
            cpb = prefix(g, dl, b, Jb + 3)
            digits = floor_iv(g * b ** Jb)
            z = 0
            while z < Jb and digits % b == 0:
                z += 1
                digits //= b
            require(Jb - z - 1 <= cpb <= Jb, "zero-run bound")
            parts.append(f"{name} b={b}: J={Jb} z={z} cp={cpb}")
    print(f"  m0={m0}: " + "; ".join(parts))

# Weyl comparison and the head-oblivious model -delta (b = 2, h = 1, eps = 1/4, beta = 1/2).
m0 = 125
dL = I(packet_sum(1, lambda m: m % 4 == m0 % 4, start=m0), Fr(1, 2 ** M)).rnd()
J2 = ilog_b_inv(dL, 2)
eps, beta = Fr(1, 4), Fr(1, 2)
# 2^4 < 2*pi/eps <= 2^5. Certify via Lipschitz, even when n exceeds PREC.
require(16 * eps < 2 * PI.lo() and 2 * PI.hi() <= 32 * eps, "clock rounding")
Jp = J2 - 5
require(Jp == 126, "comparison horizon")
require(2 * PI.hi() * 2 ** (Jp - 1) * dL.hi() <= eps, "all first J' phases")
n_hi = 3 * J2
for n in range(1, n_hi + 1):
    lower = min(n, Jp) * (1 - eps) - max(0, n - Jp)
    require((lower + max(0, n - Jp)) / min(n, Jp) + eps >= 1, "transfer")
    if n * (1 + beta) < Jp * (2 - eps):
        require(lower > n * beta, "early onset excluded")
print(f"  Weyl (b=2,h=1,m0={m0}): J={J2}, J'={Jp}; phase distance <= 1/4 through J' terms;"
      f" model bound min(n,J')(1-eps)-max(0,n-J') tested in transfer for 1 <= n <= {n_hi}")

# A pair of conjugate nontrivial cube roots sums to -1.
ctrl = []
for eta in ((1, 0, 0), (0, 1, 0), (1, 1, 0)):
    residues = [(3 * eta[0] + eta[1]) * 2 ** k % 3 for k in range(600)]
    require(residues.count(1) == residues.count(2), "conjugate counts")
    avg = Fr(residues.count(0) - residues.count(1), len(residues))
    require(avg == (1 if eta[1] == 0 else Fr(-1, 2)), "rational control average")
    ctrl.append(f"eta={eta}: {avg}")
print("constant control (rational triple (1,1/3,0), b=2, 600 terms): exceptional-row averages " + ", ".join(ctrl))


# ----------------------------------------------- 6. schedule facts (exact)
def icbrt(n):
    k = int(round(n ** (1.0 / 3.0)))
    while k ** 3 > n:
        k -= 1
    while (k + 1) ** 3 <= n:
        k += 1
    return k


def Kw(r):
    K = max(3, icbrt(r))
    return K, K // 3


out = []
for i in range(1, 7):
    r_i = (3 * (i + 1)) ** 3
    K, w = Kw(r_i)
    K0, w0 = Kw(r_i - 1)
    require(w == i + 1 and w0 == i, "first appearance shell")
    require(all(Kw(r)[1] <= i for r in range(1, r_i)), "label absent before r_i")
    out.append(f"label {i}: r={r_i} (K,w)={K},{w}")
N216 = 3 ** 216
require(N216.bit_length() == 343, "log2 3^216 in (342,343)")
print("schedule: " + "; ".join(out))
print(f"  S={{0}}: first index outside S is 3^216 or 3^216+2; 3^216 has 343 bits, so "
      f"J_2 = floor(log2(1/(ln2 - L({{0}})))) lies in [m+341, m+342]")

print(f"checks passed: {CHECKS} ({'quick' if QUICK else 'full'} mode)")
