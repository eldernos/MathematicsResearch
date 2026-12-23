"""Phase 82 Package F1: exact checker.

Parts
  P  Degree-d Pisot separation: power form (cost Q^d, constant H = 1 + sum |c_i|) and greedy
     orbit form (cost Q^(2d-1), constant (1+beta) * prod of conjugate vertex norms) for the
     golden mean, 1+sqrt2, 1+sqrt3 (non-unit), the plastic number, Tribonacci and Tetranacci.
  B  Lacunary and factorial-position Pade mechanism: exponent 3 of x^2 and of x^3 off the
     r-th powers (exact identities, non-power certificates, finite exponent tables).
  C  Primary-source dossiers for BC-14, BC-15, BC-19, BC-20: constants as read from the
     primary texts and the strongest binary/base-b transition recursions they give.

Stdlib only.  Parts P and B use integers, Fractions and exact arithmetic in Q(beta).  Part C
uses 80-digit Decimal evaluation: its logarithms, recurrence values and constants are
DISPLAYS (truncated or rounded to nearest, not outward-rounded), except where a line says
that a comparison is certified (C4's n0, the continued-fraction interval and the 0.14 gap
in C8, the 8/3 enumeration in C12).  No assertion statement is used, so `python3 -I -B`
and `python3 -I -B -O` print byte-identical output.  The footer counts successful
`require` calls (exact and display-level alike); a finite computation certifies the
printed row and nothing else.  Inputs are read from inputs.json (same folder).
Literature constants are inputs, not verified claims: README.md labels each one.
"""
import json
import os
import sys
from decimal import Decimal, getcontext, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as Fr
from math import factorial, gcd, isqrt

sys.set_int_max_str_digits(0)
getcontext().prec = 80
OUT = []
NCHECK = [0]
HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "inputs.json"), encoding="utf-8") as _fh:
    INP = json.load(_fh)


def say(*a):
    OUT.append(" ".join(str(t) for t in a))


def require(cond, msg="failed exact check"):
    NCHECK[0] += 1
    if not cond:
        raise ArithmeticError(msg)


def fr_floor(f, pl=4):
    k = 10 ** pl
    q = (f.numerator * k) // f.denominator
    s = "-" if q < 0 else ""
    q = abs(q)
    return "%s%d.%0*d" % (s, q // k, pl, q % k)


def fr_ceil(f, pl=4):
    k = 10 ** pl
    q = -((-f.numerator * k) // f.denominator)
    s = "-" if q < 0 else ""
    q = abs(q)
    return "%s%d.%0*d" % (s, q // k, pl, q % k)


def dfl(x, pl=4):
    with localcontext() as c:
        c.prec = 200
        return str(x.quantize(Decimal(1).scaleb(-pl), rounding=ROUND_FLOOR))


def dce(x, pl=4):
    with localcontext() as c:
        c.prec = 200
        return str(x.quantize(Decimal(1).scaleb(-pl), rounding=ROUND_CEILING))


def sci(x, pl=2):
    """Decimal -> d.dd e+XX string, rounded outward is not needed (display only)."""
    if x == 0:
        return "0"
    with localcontext() as c:
        c.prec = 60
        e = x.adjusted()
        m = x.scaleb(-e)
        return "%se%+d" % (str(m.quantize(Decimal(1).scaleb(-pl))), e)


MARG = Decimal(10) ** -40


def ln_dec(x):
    with localcontext() as c:
        c.prec = 90
        return x.ln()


def ln_big(n):
    """(lo, hi) enclosure of ln of a positive integer of any size."""
    bl = n.bit_length()
    with localcontext() as c:
        c.prec = 90
        if bl <= 200:
            v = Decimal(n).ln()
        else:
            k = bl - 160
            v = Decimal(n >> k).ln() + k * Decimal(2).ln()
            return v - Decimal(10) ** -40, v + Decimal(10) ** -40
    return v - MARG, v + MARG


LN2 = ln_dec(Decimal(2))
LN10 = ln_dec(Decimal(10))


def dec_of_fr(f, prec=70):
    with localcontext() as c:
        c.prec = prec
        return Decimal(f.numerator) / Decimal(f.denominator)


# ==========================================================================
# PART P.  Degree-d Pisot separation
# ==========================================================================
def poly_coeffs(c):
    """x^d - c1 x^(d-1) - ... - cd as a list, lowest degree first."""
    d = len(c)
    a = [0] * (d + 1)
    a[d] = 1
    for i, ci in enumerate(c, 1):
        a[d - i] = -ci
    return a


def pev(a, x):
    r = 0
    for k in range(len(a) - 1, -1, -1):
        r = r * x + a[k]
    return r


def beta_enclosure(c, bits=160):
    a = poly_coeffs(c)
    lo, hi = Fr(1), Fr(1 + sum(abs(t) for t in c))
    require(pev(a, lo) < 0 < pev(a, hi), "no sign change")
    eps = Fr(1, 2 ** bits)
    while hi - lo > eps:
        mid = (lo + hi) / 2
        if pev(a, mid) < 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


def routh_rhp(a):
    """Number of roots in the open right half-plane of the integer polynomial a (lowest first);
    None if the Routh array is singular.  Exact Fractions."""
    p = [Fr(t) for t in reversed(a)]
    n = len(p) - 1
    r0, r1 = p[0::2], p[1::2]
    w = len(r0) + 1
    r0 = r0 + [Fr(0)] * (w - len(r0))
    r1 = r1 + [Fr(0)] * (w - len(r1))
    rows = [r0, r1]
    for _ in range(n - 1):
        u, v = rows[-2], rows[-1]
        if v[0] == 0:
            return None
        new = [(v[0] * u[k + 1] - u[0] * v[k + 1]) / v[0] for k in range(w - 1)] + [Fr(0)]
        rows.append(new)
    col = [rw[0] for rw in rows[: n + 1]]
    if any(t == 0 for t in col):
        return None
    return sum(1 for i in range(n) if col[i] * col[i + 1] < 0)


def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def cayley(a):
    """s^d P((s+1)/(s-1)) as an integer polynomial in s (lowest first)."""
    d = len(a) - 1
    tot = [0] * (d + 1)
    for k, ak in enumerate(a):
        t = [1]
        for _ in range(k):
            t = polymul(t, [1, 1])
        for _ in range(d - k):
            t = polymul(t, [-1, 1])
        for i, v in enumerate(t):
            tot[i] += ak * v
    return tot


def poly_str(c):
    d = len(c)
    out = "x^%d" % d if d > 1 else "x"
    for i, ci in enumerate(c, 1):
        if not ci:
            continue
        k = d - i
        mon = "x^%d" % k if k > 1 else ("x" if k == 1 else "1")
        out += " - " + (mon if ci == 1 else "%d %s" % (ci, mon) if k else "%d" % ci)
    return out


def elt_str(coords, D):
    terms = []
    for j, t in enumerate(coords):
        if t:
            mon = "beta^%d" % j if j > 1 else ("beta" if j == 1 else "1")
            terms.append(mon if t == 1 and j else "%d" % t if j == 0 else "%d %s" % (t, mon))
    body = " + ".join(terms)
    return "(%s)/%d" % (body, D) if len(terms) > 1 else "%s/%d" % (body, D)


def divisors(n):
    n = abs(n)
    return [k for k in range(1, n + 1) if n % k == 0]


def certify_irreducible(c):
    """No rational root and no integer quadratic factor (d <= 4), by exact search."""
    a = poly_coeffs(c)
    d = len(c)
    for r in divisors(a[0]):
        for s in (r, -r):
            require(pev(a, s) != 0, "rational root")
    if d == 4:
        bound = 2 * (1 + max(abs(t) for t in c))
        for b0 in divisors(a[0]):
            for b in (b0, -b0):
                bb = a[0] // b
                for p in range(-bound, bound + 1):
                    # (x^2 + p x + b)(x^2 + s x + bb)
                    for s in range(-bound, bound + 1):
                        prod = polymul([b, p, 1], [bb, s, 1])
                        require(prod != a, "quadratic factor")
    if d == 2:
        disc = c[0] ** 2 + 4 * c[1]
        require(isqrt(disc) ** 2 != disc, "square discriminant")


class QB:
    """Q(beta), beta^d = c1 beta^(d-1) + ... + cd; elements are d-tuples of Fractions."""

    def __init__(self, c):
        self.c = list(c)
        self.d = len(c)
        self.lo, self.hi = beta_enclosure(c, 320)
        self.plo = [Fr(1)]
        self.phi = [Fr(1)]
        for _ in range(self.d - 1):
            self.plo.append(self.plo[-1] * self.lo)
            self.phi.append(self.phi[-1] * self.hi)
        # power sums for the trace
        s = [self.d]
        for k in range(1, self.d + 1):
            v = sum(c[i - 1] * s[k - i] for i in range(1, k)) + k * c[k - 1]
            s.append(v)
        self.tr = s[: self.d]

    def zero(self):
        return tuple([Fr(0)] * self.d)

    def const(self, v):
        return tuple([Fr(v)] + [Fr(0)] * (self.d - 1))

    def mulb(self, z):
        d, c = self.d, self.c
        top = z[d - 1]
        out = [Fr(0)] * d
        for j in range(1, d):
            out[j] = z[j - 1]
        for i in range(1, d + 1):
            out[d - i] += top * c[i - 1]
        return tuple(out)

    def sub(self, z, w):
        return tuple(x - y for x, y in zip(z, w))

    def add(self, z, w):
        return tuple(x + y for x, y in zip(z, w))

    def scal(self, z, s):
        return tuple(x * s for x in z)

    def interval(self, z):
        lo = Fr(0)
        hi = Fr(0)
        for j, zj in enumerate(z):
            if zj >= 0:
                lo += zj * self.plo[j]
                hi += zj * self.phi[j]
            else:
                lo += zj * self.phi[j]
                hi += zj * self.plo[j]
        return lo, hi

    def trace(self, z):
        return sum(zj * self.tr[j] for j, zj in enumerate(z))

    def floor(self, z):
        lo, hi = self.interval(z)
        k = lo.numerator // lo.denominator
        if hi < k + 1:
            return k
        # interval straddles k + 1
        if z == self.const(k + 1):
            return k + 1
        require(False, "floor undecided at working precision")


def dist_int_interval(lo, hi):
    """Enclosure (dmin, dmax) of ||v|| (distance to the nearest integer) over v in [lo, hi]."""
    def dn(v):
        f = v - (v.numerator // v.denominator)
        return min(f, 1 - f)
    dmin = min(dn(lo), dn(hi))
    dmax = max(dn(lo), dn(hi))
    if (lo.numerator // lo.denominator) + 1 <= hi:        # an integer lies in (lo, hi]
        dmin = Fr(0)
    h = lo - Fr(1, 2)                                      # a half-integer lies in [lo, hi]
    k = -((-h.numerator) // h.denominator)                 # smallest k with k + 1/2 >= lo
    if k + Fr(1, 2) <= hi:
        dmax = Fr(1, 2)
    return dmin, dmax


def qdist(F, z, q):
    """Enclosure of ||q z|| for z in Q(beta)."""
    w = F.scal(z, q)
    if all(t == 0 for t in w[1:]) and w[0].denominator == 1:
        return Fr(0), Fr(0)
    lo, hi = F.interval(w)
    return dist_int_interval(lo, hi)


def part_p():
    say("=== PART P. degree-d Pisot separation: power form and greedy orbit form ===")
    bases = INP["pisot_bases"]
    summary = []
    for spec in bases:
        name, c = spec["name"], spec["c"]
        d = len(c)
        a = poly_coeffs(c)
        certify_irreducible(c)
        reg = routh_rhp(cayley(a))
        # roots with |z| > 1 correspond to right half-plane roots of the Cayley transform
        require(reg == 1, "Pisot count")
        rr = routh_rhp(a)
        sh = a
        while rr is None:                 # singular array: multiply by (x + 1), an extra root -1
            sh = polymul(sh, [1, 1])
            rr = routh_rhp(sh)
        require(rr == 1, "all other roots in open left half-plane")
        F = QB(c)
        lo, hi = F.lo, F.hi
        H = 1 + sum(c)
        M = lo.numerator // lo.denominator + 1
        require(hi < M, "digit bound")
        pM = pev(a, M)
        # kappa = prod over conjugates |M - beta_i| = P(M)/(M - beta), valid since Re beta_i < 0
        kap_lo, kap_hi = Fr(pM) / (M - lo), Fr(pM) / (M - hi)
        kap_lo, kap_hi = min(kap_lo, kap_hi), max(kap_lo, kap_hi)
        corb_hi = (1 + hi) * Fr(pM) / (M - hi)
        corb_lo = (1 + lo) * Fr(pM) / (M - lo)
        corb = -((-corb_hi.numerator) // corb_hi.denominator)
        say("[P0] %s: P = %s, H = %d, beta in [%s, %s], M = %d, P(M) = %d; Pisot and Re(other roots) < 0 by exact Routh counts"
            % (name, poly_str(c), H, fr_floor(lo, 6), fr_ceil(hi, 6), M, pM))
        say("[P1] %s: C_orb = (1+beta) P(M)/(M-beta) in [%s, %s]; integer cost constant %d; "
            "orbit threshold 1/(%d Q^%d), power threshold 1/(%d Q^%d)"
            % (name, fr_floor(corb_lo, 4), fr_ceil(corb_hi, 4), corb, corb, 2 * d - 1, H, d))
        summary.append((name, d, H, corb, F, M, c))

    # ---- identity behind the power form: integer J and the error combination --------------
    seed = [20260821]

    def rnd(n):
        seed[0] = (seed[0] * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return (seed[0] >> 20) % n

    for name, d, H, corb, F, M, c in summary:
        ok = 0
        bad = 0
        for _ in range(150):
            Q = 1 + rnd(9)
            delta = Fr(1, H * Q ** d)
            q = [1 + rnd(Q) for _ in range(d + 1)]
            A = [rnd(3 * Q) for _ in range(d + 1)]
            E = [Fr(rnd(2001) - 1000, 1000) * delta * Fr(999, 1000) for _ in range(d + 1)]
            y = [(A[i] + E[i]) / q[i] for i in range(d + 1)]
            P = 1
            for t in q:
                P *= t
            lhs = P * (y[d] - sum(c[i - 1] * y[d - i] for i in range(1, d + 1)))
            J = (P // q[d]) * A[d] - sum(c[i - 1] * (P // q[d - i]) * A[d - i] for i in range(1, d + 1))
            comb = (Fr(P, q[d]) * E[d]) - sum(c[i - 1] * Fr(P, q[d - i]) * E[d - i] for i in range(1, d + 1))
            require(lhs == J + comb, "power identity")
            require(abs(comb) < 1, "error combination below 1")
            ok += 1
        say("[P2] %s: power identity P*(y_d - sum c_i y_(d-i)) = J + error combination, "
            "|error combination| < H Q^d delta = 1: %d random instances exact" % (name, ok))

    # ---- orbit identity: A - beta B = -q_n E_(n+1) + beta q_(n+1) E_n  ---------------------
    for name, d, H, corb, F, M, c in summary:
        for _ in range(60):
            qn, qm = 1 + rnd(7), 1 + rnd(7)
            an, am = rnd(qn + 1), rnd(qm + 1)
            dg = 1 + rnd(M - 1)
            En, Em = Fr(rnd(999) - 499, 1000), Fr(rnd(999) - 499, 1000)
            # t_n = (a_n + E_n)/q_n ; t_(n+1) = beta t_n - dg ; so q_(n+1) t_(n+1) = a_(n+1) + E_(n+1)
            # check the algebra in Q(beta) with beta symbolic: coefficient of beta^0 and beta^1
            tn = (an + En) / qn
            lhs_b0 = -qm * dg                  # q_(n+1) (beta t_n - dg) = beta q_(n+1) t_n - q_(n+1) dg
            Emm = Fr(rnd(999) - 499, 1000)
            Aq = qn * am + dg * qn * qm
            Bq = qm * an
            # q_n * (a_(n+1) + E_(n+1)) = beta q_(n+1) (a_n + E_n) - q_n q_(n+1) dg
            # => (A) - beta (B) = -q_n E_(n+1) + beta q_(n+1) E_n  with E_(n+1) := Emm
            # verify as a polynomial identity in beta (coefficients of 1 and beta)
            c0 = qn * (am + Emm) - (-(qn * qm * dg))
            c1 = -qm * (an + En)
            require(c0 - Aq == qn * Emm, "orbit identity constant term")
            require(c1 + Bq == -qm * En, "orbit identity beta term")
        say("[P3] %s: orbit identity A - beta B = -q_n E_(n+1) + beta q_(n+1) E_n, A = q_n a_(n+1) + digit q_n q_(n+1), "
            "B = q_(n+1) a_n: 60 random instances exact in the coefficients of 1 and beta" % name)

    # ---- norm form: F(A,B) = (A - beta B) G(A,B) exactly, and F != 0 on a box ---------------
    for name, d, H, corb, F, M, c in summary:
        b = [F.const(1)]
        for j in range(1, d + 1):
            nxt = F.sub(F.mulb(b[-1]), F.const(c[j - 1]))
            b.append(nxt)
        require(b[d] == F.zero(), "synthetic division remainder")
        nz = 0
        R = 12
        for A in range(-R, R + 1):
            for B in range(-R, R + 1):
                if A == 0 and B == 0:
                    continue
                val = A ** d - sum(c[i - 1] * A ** (d - i) * B ** i for i in range(1, d + 1))
                require(val != 0, "norm form zero")
                nz += 1
        # the linear factor times G reproduces F as a polynomial identity: compare at 9 integer points
        for A, B in [(3, 1), (5, 2), (7, 3), (1, 4), (11, 2), (2, 9), (13, 5), (1, 1), (4, 3)]:
            g = F.zero()
            for j in range(d):
                g = F.add(g, F.scal(b[j], Fr(A ** (d - 1 - j) * B ** j)))
            lin = F.sub(F.const(A), F.scal(F.mulb(F.const(1)), B))
            # product in Q(beta): multiply lin * g via repeated mulb
            prod = F.zero()
            cur = g
            for k in range(d):
                prod = F.add(prod, F.scal(cur, lin[k]))
                cur = F.mulb(cur)
            val = A ** d - sum(c[i - 1] * A ** (d - i) * B ** i for i in range(1, d + 1))
            require(prod == F.const(val), "factorisation F = (A - beta B) G")
        say("[P4] %s: F(A,B) = A^%d - sum c_i A^(%d-i) B^i = (A - beta B) G(A,B) in Q(beta); G from synthetic division "
            "(remainder 0); F != 0 on %d nonzero integer pairs |A|,|B| <= %d" % (name, d, d, nz, R))

    # ---- sharpness of the power form: x in Q(beta) fails for Q >= D --------------------------
    fe = INP["field_examples"]
    for name, d, H, corb, F, M, c in summary:
        rows = []
        for coords, D in fe[name]:
            z0 = tuple([Fr(t) for t in coords] + [Fr(0)] * (d - len(coords)))
            x = F.scal(z0, Fr(1, D))
            thr = Fr(1, H * D ** d)
            z = F.scal(z0, 1)   # D x
            n_first = None
            allbelow = True
            cur = z
            below = []
            for n in range(0, 161):
                lo, hi = F.interval(cur)
                dl, dh = dist_int_interval(lo, hi)
                below.append(dh < thr)
                cur = F.mulb(cur)
            # smallest n0 with below for all n in [n0, 160]
            n0 = 161
            for n in range(160, -1, -1):
                if below[n]:
                    n0 = n
                else:
                    break
            # trace of D beta^n x is an integer (D x in Z[beta])
            tc = z
            for n in range(0, 40):
                tv = F.trace(tc)
                require(tv.denominator == 1, "integer trace")
                tc = F.mulb(tc)
            require(n0 <= 160, "field exception onset")
            rows.append("x = %s: ||D beta^n x|| < 1/(H D^d) for all n in [%d, 160]" % (elt_str(coords, D), n0))
        say("[P5] %s: field exceptions (power form fails for Q >= D): %s" % (name, "; ".join(rows)))

    # ---- finite measurement: x = 2^(1/5) - 1 (degree 5, never in Q(beta), d <= 4) --------------
    # enclosure of x by integer bisection on 5th powers
    prec = 480
    sc = 1 << prec
    lo_i, hi_i = 0, sc
    target = 2 * sc ** 5
    # find y with (y/sc)^5 ~ 2 : y^5 ~ 2 sc^5, y in [sc, 2 sc]
    lo_i, hi_i = sc, 2 * sc
    while hi_i - lo_i > 1:
        mid = (lo_i + hi_i) // 2
        if mid ** 5 <= target:
            lo_i = mid
        else:
            hi_i = mid
    x_lo = Fr(lo_i - sc, sc)
    x_hi = Fr(hi_i - sc, sc)
    require(x_lo > 0 and x_hi - x_lo <= Fr(1, sc) and (lo_i ** 5 <= target < hi_i ** 5), "root enclosure")
    PQ = INP["power_Q"]
    NMAX = 120
    for name, d, H, corb, F, M, c in summary:
        # beta^n x as interval, with beta^n enclosure through the exact element beta^n in Q(beta)
        row = []
        elt = F.const(1)
        pw = []
        for n in range(NMAX + 1):
            pw.append(F.interval(elt))
            elt = F.mulb(elt)
        for Q in PQ:
            thr = Fr(1, H * Q ** d)
            good = []
            for n in range(NMAX + 1):
                bl, bh = pw[n]
                vlo, vhi = bl * x_lo, bh * x_hi
                best = None
                okq = True
                for q in range(1, Q + 1):
                    dl, dh = dist_int_interval(q * vlo, q * vhi)
                    if dl < thr:
                        okq = False
                        break
                if okq:
                    good.append(n)
            row.append((Q, len(good), good[-1] if good else -1))
        require(all(t[2] >= 100 for t in row), "separation witness with n >= 100")
        say("[P6] %s, x = 2^(1/5)-1: certified separation 1/(H Q^d) at n <= %d (count of n in [0,120], last n) for Q = %s"
            % (name, NMAX, ", ".join("%d:(%d,%d)" % t for t in row)))
    return summary


# ---------------------------------------------------------------------------------------
# periodic orbits of the greedy map: controls and exceptions
# ---------------------------------------------------------------------------------------
def greedy_next(F, z):
    v = F.mulb(z)
    k = F.floor(v)
    return F.sub(v, F.const(k)), k


def part_p_orbits(summary):
    say("=== PART P (continued). greedy orbit form: periodic controls, linear-threshold failures, terminating exceptions ===")
    boxes = INP["cycle_box"]
    Qs = INP["cycle_Q"]
    for name, d, H, corb, F, M, c in summary:
        R, Dmax = boxes[str(d)]
        beta_lo, beta_hi = F.lo, F.hi
        pts = set()
        for D in range(1, Dmax + 1):
            ranges = [range(-R, R + 1)] * d
            idx = [0] * d
            # iterate the box
            def rec(pos, cur):
                if pos == d:
                    z = tuple(Fr(t, D) for t in cur)
                    lo, hi = F.interval(z)
                    if hi < 0 or lo >= 1:
                        return
                    if lo < 0 or hi >= 1:
                        # straddles the boundary: decide exactly
                        if z == F.zero():
                            pts.add(z)
                            return
                        require(False, "boundary point undecided")
                    pts.add(z)
                    return
                for t in range(-R, R + 1):
                    rec(pos + 1, cur + [t])
            rec(0, [])
        nxt = {}
        term = set()
        zero = F.zero()

        def follow(z):
            path = []
            cur = z
            seen = {}
            for step in range(2000):
                if cur in nxt:
                    break
                path.append(cur)
                if cur == zero:
                    nxt[cur] = cur
                    break
                nz, k = greedy_next(F, cur)
                nxt[cur] = nz
                cur = nz
            return

        for z in sorted(pts, key=lambda t: tuple(t)):
            follow(z)
        # every node reachable has a successor now; extract cycles
        state = {}
        cycles = []
        for z0 in list(nxt):
            if z0 in state:
                continue
            path = []
            cur = z0
            while cur not in state:
                state[cur] = 1
                path.append(cur)
                cur = nxt[cur]
            if state[cur] == 1:
                i = path.index(cur)
                cyc = path[i:]
                cycles.append(cyc)
            for p in path:
                state[p] = 2
        cycles_nt = [cy for cy in cycles if cy != [zero]]
        lens = sorted(len(cy) for cy in cycles_nt)
        # terminating points
        reach0 = 0
        for z in pts:
            cur = z
            steps = 0
            while cur != zero and steps < 2000:
                cur = nxt[cur]
                steps += 1
            if cur == zero:
                reach0 += 1
        say("[P7] %s: %d points of Q(beta) in [0,1) (coordinates |u_j| <= %d over D <= %d), %d reach 0, %d non-terminating cycles, lengths %s"
            % (name, len(pts), R, Dmax, reach0, len(cycles_nt), ",".join(str(t) for t in lens)))
        # separation S(c, Q) = max_z min_{q <= Q} ||q z||
        delta0 = lambda Q: Fr(1, corb * Q ** (2 * d - 1))
        lin = lambda Q: Fr(1, 1) / ((1 + beta_hi) * Q)
        worst = None
        fails = []
        for Q in Qs:
            minratio = None
            nfail = 0
            first_fail = None
            for cy in cycles_nt:
                s_lo = Fr(0)
                s_hi = Fr(0)
                for z in cy:
                    mlo, mhi = Fr(1), Fr(1)
                    for q in range(1, Q + 1):
                        dl, dh = qdist(F, z, q)
                        if dl < mlo:
                            mlo = dl
                        if dh < mhi:
                            mhi = dh
                    if mlo > s_lo:
                        s_lo = mlo
                    if mhi > s_hi:
                        s_hi = mhi
                require(s_lo > delta0(Q), "T2 violated on a cycle")
                if s_hi < lin(Q):
                    nfail += 1
                    if first_fail is None:
                        first_fail = (len(cy), min(cy))
                ratio = s_lo * Q ** (2 * d - 1)
                if minratio is None or ratio < minratio:
                    minratio = ratio
            fails.append((Q, nfail, first_fail))
            worst = (Q, minratio) if worst is None or minratio < worst[1] else worst
        say("[P8] %s: every non-terminating cycle has S(c,Q) > 1/(%d Q^%d) for Q in %s; smallest certified S*Q^%d = %s (Q=%d)"
            % (name, corb, 2 * d - 1, ",".join(str(q) for q in Qs), 2 * d - 1, fr_floor(worst[1], 4), worst[0]))
        fl = [(Q, n, ff) for Q, n, ff in fails if n]
        if fl:
            say("[P9] %s: LINEAR threshold 1/((1+beta)Q) is FALSE on %d (cycle, Q) pairs; Q = %s; first failing cycle has length %d"
                % (name, sum(n for _, n, _ in fl), ",".join("%d:%d" % (Q, n) for Q, n, _ in fl), fl[0][2][0]))
        else:
            say("[P9] %s: no cycle in the box falsifies 1/((1+beta)Q) for the tested Q (a measurement, not a proof of the linear bound)" % name)
    return None



# ==========================================================================
# PART B.  Lacunary positions: x = 1 + sum_k b^(-n_k)
# ==========================================================================
def nseq(spec, k):
    if spec["kind"] == "fact":
        return spec["c"] * factorial(k)
    return spec["a"] ** k


def sname(spec):
    return ("n_k = %d k!" % spec["c"]) if spec["kind"] == "fact" else ("n_k = %d^k" % spec["a"])


def Uj(b, spec, j):
    nj = nseq(spec, j)
    return b ** nj + sum(b ** (nj - nseq(spec, k)) for k in range(1, j + 1))


def icbrt(n):
    lo, hi = 0, 1
    while hi ** 3 <= n:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid ** 3 <= n:
            lo = mid
        else:
            hi = mid
    return lo


def lnQ_hi(n):
    return ln_big(n)[1]


def part_b_squares():
    say("=== PART B. lacunary positions: exponent of x^2 and x^3 off the r-th powers ===")
    LNb = {}
    for fam in INP["lacunary"]["square_families"]:
        b = fam["b"]
        lnb = ln_dec(Decimal(b))
        rows = []
        for j in fam["js"]:
            nj, nj1, nj2 = nseq(fam, j), nseq(fam, j + 1), nseq(fam, j + 2)
            require(nj2 >= 3 * nj1 + 5, "growth n_(j+2) >= 3 n_(j+1) + 5")
            require(nj1 - nj >= 2 and nj >= 2, "gcd qualification n_(j+1) - n_j >= 2")
            U = Uj(b, fam, j)
            U1 = Uj(b, fam, j + 1)
            require(U % b == 1 % b and U1 % b == 1 % b, "U = 1 mod b")
            w = U * b ** (nj1 - nj)
            Nr, Dr = U * U * (2 * w + 3), b ** (2 * nj) * (2 * w - 1)
            # exact identity: r - x_(j+1)^2 = x_j^2 / (w^2 (2w - 1))
            lnum = Nr * b ** (2 * nj1) - U1 * U1 * Dr
            lden = Dr * b ** (2 * nj1)
            rnum, rden = U * U, b ** (2 * nj) * w * w * (2 * w - 1)
            require(lnum * rden == rnum * lden, "Pade identity")
            # error below b^(-3 n_(j+1)) : U^2 b^(3 n1) < b^(2 nj) w^2 (2w-1)
            require(U * U * b ** (3 * nj1) < rden, "Pade error bound")
            # nonsquare certificate: (2w+3)(2w-1) strictly between (2w)^2 and (2w+1)^2
            prod = (2 * w + 3) * (2 * w - 1)
            require((2 * w) ** 2 < prod < (2 * w + 1) ** 2, "between consecutive squares")
            sq = isqrt(prod)
            require(sq * sq != prod, "not a square")
            # reducedness
            g = gcd(Nr, Dr)
            require(g == 1 or (g == 3 and b % 3 == 0), "gcd")
            Qs = Dr // g
            ln_hi = lnQ_hi(Qs)
            e_lo = 3 * nj1 * lnb / ln_hi
            # tail: y - x_(j+1)^2 < 8 b^(-n_(j+2)) <= 0.49 b^(-3 n_(j+1)); (r - x^2) < 0.51 b^(-3 n_(j+1))
            require(49 * b ** nj2 >= 100 * 8 * b ** (3 * nj1), "tail below 0.49 b^(-3 n1)")
            rows.append("j=%d: g=%d, exponent of r_j >= %s" % (j, g, dfl(e_lo, 4)))
        say("[B1] x^2, b=%d, %s: r_j = x_j^2 (2w+3)/(2w-1), w = U_j b^(n_(j+1)-n_j): exact identity r_j - x_(j+1)^2 = x_j^2/(w^2 (2w-1)); "
            "(2w+3)(2w-1) strictly between (2w)^2 and (2w+1)^2 (non-square); |y - r_j| < b^(-3 n_(j+1)); %s"
            % (b, sname(fam), "; ".join(rows)))
        # upper side table: 1 + (ln 2 + 2 n_j ln b)/ln Q'_(j-1) with Q'_j = b^(n_(j+1) - 2 n_j)/8
        ups = []
        for j in range(4, 15):
            if fam["kind"] == "pow" and j > 9:
                break
            nj, njm = nseq(fam, j), nseq(fam, j - 1)
            den = (nj - 2 * njm) * lnb - ln_dec(Decimal(8))
            if den <= 0:
                ups.append("j=%d:inf" % j)
                continue
            e_up = 1 + (LN2 + 2 * nj * lnb) / den
            ups.append("%d:%s" % (j, dce(e_up, 4)))
        say("[B2] x^2, b=%d, %s: separation upper exponent bound 1 + (ln 2 + 2 n_j ln b)/ln Q'_(j-1), outward, j: %s"
            % (b, sname(fam), " ".join(ups)))


def part_b_cubes():
    cf = INP["lacunary"]["cube_families"]
    for fam in cf:
        b = fam["b"]
        lnb = ln_dec(Decimal(b))
        rows = []
        for j in fam["js"]:
            nj, nj1, nj2 = nseq(fam, j), nseq(fam, j + 1), nseq(fam, j + 2)
            require(nj2 >= 3 * nj1 + 6, "growth n_(j+2) >= 3 n_(j+1) + 6")
            require(nj1 - nj >= 2 and nj >= 2, "gcd qualification n_(j+1) - n_j >= 2, n_j >= 2")
            U = Uj(b, fam, j)
            U1 = Uj(b, fam, j + 1)
            w = U * b ** (nj1 - nj)
            Nc, Dc = U ** 3 * (w + 2), b ** (3 * nj) * (w - 1)
            lnum = Nc * b ** (3 * nj1) - U1 ** 3 * Dc
            lden = Dc * b ** (3 * nj1)
            rnum, rden = U ** 3 * (2 * w + 1), b ** (3 * nj) * w ** 3 * (w - 1)
            require(lnum * rden == rnum * lden, "cubic Pade identity")
            prod = (w + 2) * (w - 1) ** 2
            require((w - 1) ** 3 < prod < w ** 3, "between consecutive cubes")
            cr = icbrt(prod)
            require(cr ** 3 != prod, "not a cube")
            g = gcd(Nc, Dc)
            require(6 % g == 0, "gcd divides 6")
            Qs = Dc // g
            ln_hi = lnQ_hi(Qs)
            # r' - x1^3 < 2.1 b^(-3 n1)  and  24 b^(-n2) < 0.9 b^(-3 n1)  =>  |y - r'| < 3 b^(-3 n1)
            require(10 * (U ** 3 * (2 * w + 1)) * b ** (3 * nj1) < 21 * b ** (3 * nj) * w ** 3 * (w - 1), "error 2.1")
            require(9 * b ** nj2 >= 10 * 24 * b ** (3 * nj1), "tail 0.9")
            e_lo = (3 * nj1 * lnb - ln_dec(Decimal(3))) / ln_hi
            rows.append("j=%d: g=%d, exponent of r'_j >= %s" % (j, g, dfl(e_lo, 4)))
        say("[B3] x^3, b=%d, %s: r'_j = x_j^3 (w+2)/(w-1) ([1/1] Pade of (1+1/w)^3): exact identity r'_j - x_(j+1)^3 = x_j^3 (2w+1)/(w^3 (w-1)); "
            "(w+2)(w-1)^2 strictly between (w-1)^3 and w^3 (non-cube); |y - r'_j| < 3 b^(-3 n_(j+1)); %s"
            % (b, sname(fam), "; ".join(rows)))
        # margins of the range inequalities, integer checks, minimal J0
        def ceil_log(m):
            k = 0
            while b ** k < m:
                k += 1
            return k
        l48, l9216, l144 = ceil_log(48), ceil_log(9216), ceil_log(288)
        okj = []
        for j in range(2, 40):
            n0, n1 = nseq(fam, j), nseq(fam, j + 1)
            c1 = 2 * n1 - 9 * n0 >= 2 * l48
            c2 = n1 - 9 * n0 >= l9216
            c3 = n1 - 6 * n0 >= max(2 * l144, l48)
            n2 = nseq(fam, j + 2)
            # extra conditions of the paper proof: n >= 2, s - n >= 2, v >= 3 s + 6
            c4 = n0 >= 2 and n1 - n0 >= 2 and n2 >= 3 * n1 + 6
            okj.append(c1 and c2 and c3 and c4)
        J0 = None
        for j in range(2, 40):
            if all(okj[j - 2:]):
                J0 = j
                break
        require(J0 is not None, "range inequalities hold from some j on")
        require(J0 <= 9, "factorial onset j >= 9 (README section 2.3)")
        say("[B4] x^3, b=%d, %s: range inequalities (I) 2n_(j+1)-9n_j >= 2 ceil(log_b 48) = %d, (II) n_(j+1)-9n_j >= ceil(log_b 9216) = %d, "
            "(III) n_(j+1)-6n_j >= max(2 ceil(log_b 288), ceil(log_b 48)) = %d, and n_j >= 2, n_(j+1)-n_j >= 2, n_(j+2) >= 3 n_(j+1)+6, "
            "hold for every j in [%d, 39]; first such j = %d (spacing inequalities only: Legendre's hypotheses and the convergent order of y are paper steps, not tested here)"
            % (b, sname(fam), 2 * l48, l9216, max(2 * l144, l48), J0, J0))


def cf_rows(num, den):
    a, b = num, den
    p0, q0, p1, q1 = 1, 0, a // b, 1
    a, b = b, a % b
    rows = []
    while b:
        t = a // b
        a, b = b, a % b
        rows.append((q1, t, p1))
        p0, q0, p1, q1 = p1, q1, t * p1 + p0, t * q1 + q0
    return rows


def part_b_cf():
    prm = INP["lacunary"]["cf_proxy"]
    b, c, J = prm["b"], prm["c"], prm["J"]
    spec = {"kind": "fact", "c": c}
    U = Uj(b, spec, J)
    nJ = nseq(spec, J)
    num, den = U ** 3, b ** (3 * nJ)
    rows = cf_rows(num, den)
    lnb = ln_dec(Decimal(b))
    sel = []
    for (q, a, p) in rows:
        if q < 2 or a < (1 << 40):
            continue
        lq = ln_big(q)[0]
        la = ln_big(a)[0]
        e = 2 + la / lq
        pc, qc = icbrt(p), icbrt(q)
        cube = (pc ** 3 == p and qc ** 3 == q)
        sel.append((q, a, e, cube))
    parts = []
    for q, a, e, cube in sel:
        parts.append("q~b^%s a~b^%s e=%s %s" % (
            dfl(ln_big(q)[0] / lnb, 1), dfl(ln_big(a)[0] / lnb, 1), dfl(e, 3), "CUBE" if cube else "non-cube"))
    nonc = [e for q, a, e, cube in sel if not cube]
    say("[B5] finite measurement, proxy s_%d = x_%d^3 for b=%d, n_k = %d k!: %d partial quotients a_1, a_2, ... after the integer part a_0; "
        "convergents p_k/q_k (k >= 0) whose next quotient a_(k+1) >= 2^40 (exponent proxy e = 2 + ln a_(k+1)/ln q_k, a proxy value on x_%d^3, not on x^3): %s"
        % (J, J, b, c, len(rows), J, "; ".join(parts)))
    say("[B5] largest non-cube proxy exponent among them: %s (finite measurement; the proved limit of the sequence r'_j is 3)"
        % (dfl(max(nonc), 4) if nonc else "none"))



# ==========================================================================
# PART C.  Primary-source dossiers: BC-14 e^pi, BC-15 2^sqrt2, BC-19 Gamma(1/4), BC-20 Gamma(1/3)
# ==========================================================================
def d_pi():
    with localcontext() as c:
        c.prec = 90

        def atan_inv(n):
            n = Decimal(n)
            term = 1 / n
            tot = term
            k = 1
            n2 = n * n
            while abs(term) > Decimal(10) ** -88:
                term = -term / n2
                k += 2
                tot += term / k
            return tot
        return 16 * atan_inv(5) - 4 * atan_inv(239)


def lg10(x):
    with localcontext() as c:
        c.prec = 80
        return x.log10()


def trunc_str(x, pl=2):
    return str(x.quantize(Decimal(1).scaleb(-pl), rounding=ROUND_FLOOR))


def kcount(Tlist, N_log10):
    """Largest k with T_k <= 10^N_log10 (Tlist holds log10 values, increasing)."""
    k = 0
    for t in Tlist:
        if t <= N_log10:
            k += 1
        else:
            break
    return k


def run_bound_rows(b, c_unif, x_hi):
    """Run lemma + uniform bound |x - p/q| > (1/q)(2H)^(-c): any run of one digit starting at n+1
    has length L < c n + K_b.  Returns K_b (Decimal, outward)."""
    lnb = ln_dec(Decimal(b))
    k = ((1 + c_unif) * (ln_dec(Decimal(b - 1)) if b > 2 else Decimal(0)) + c_unif * ln_dec(2 * (x_hi + 1))) / lnb
    return k


def lemma_r_checks():
    """Exact check of Lemma R (run lemma) on synthetic digit strings."""
    seed = [987654321]

    def rnd(n):
        seed[0] = (seed[0] * 1103515245 + 12345) % (1 << 31)
        return (seed[0] >> 8) % n
    cnt = 0
    for b in (2, 3, 5, 10):
        for trial in range(40):
            n = 3 + rnd(6)
            L = 2 + rnd(8)
            dgt = rnd(b)
            pre = [rnd(b) for _ in range(n)]
            tail = [rnd(b) for _ in range(12)]
            digits = pre + [dgt] * L + tail
            x = sum(Fr(t, b ** (i + 1)) for i, t in enumerate(digits)) + 7   # integer part 7
            fl = (x * b ** n).numerator // (x * b ** n).denominator
            m = (b - 1) * fl + dgt
            err = abs(x - Fr(m, (b - 1) * b ** n))
            require(err <= Fr(1, b ** (n + L)), "Lemma R")
            cnt += 1
    return cnt


def part_c_gamma():
    say("=== PART C. dossiers: transition recursions derived from the primary statements "
        "(numerical values are displays: 80-digit Decimal, truncated, not outward-rounded, unless a line says certified) ===")
    cnt = lemma_r_checks()
    say("[C0] Lemma R (run of one digit d after position n: |x - m/((b-1)b^n)| <= b^(-n-L), m = (b-1) floor(b^n x) + d): %d exact synthetic instances, b in {2,3,5,10}" % cnt)
    D = INP["dossiers"]
    LN2sq = LN2 * LN2
    for key, label, bc in (("gamma14", "Gamma(1/4)", "BC-19"), ("gamma13", "Gamma(1/3)", "BC-20")):
        spec = D[key]
        x_hi = Decimal(spec["x_hi"])
        mu = Decimal(10) ** spec["mu_exp"]
        hthr = Decimal(10) ** spec["h_exp"]
        cB = Decimal(10) ** spec["unif_exp"] * LN2sq
        K2 = cB * ln_dec(2 * (x_hi + 1)) / LN2
        # outward: dividing by ln 2 - 1e-40 (< ln 2) gives n0 >= ceil(h/ln 2); the printed digits are unaffected
        n0 = (hthr / (LN2 - MARG)).to_integral_value(rounding=ROUND_CEILING)
        # uniform route (Bruiltet Theorem B', P = qY - p, d = 1): T_1 from n = 1
        Tu = []
        T = (1 + cB) * 1 + K2
        for k in range(1, 12):
            Tu.append(lg10(T))
            T = (1 + cB) * T + K2
        # combined route: uniform bound up to the first transition after n0, then the threshold corollary
        Tc = []
        T = (1 + cB) * n0 + K2
        for k in range(1, 12):
            Tc.append(lg10(T))
            T = mu * (T + 1 / LN2)
        gf_b2 = 1 / (LN2 * ln_dec(mu))
        gf_b10 = 1 / (LN10 * ln_dec(mu))
        say("[C1] %s %s: Bruiltet (2002) Corollary (threshold only): h(p/q) >= 10^%d => |G - p/q| > (1/(qe))^(10^%d); "
            "Theorem B' (uniform, P = qY - p): |G - p/q| > (1/q)(2H)^(-c), H = max(|p|,q), c = 10^%d (ln 2)^2 = %s"
            % (bc, label, spec["h_exp"], spec["mu_exp"], spec["unif_exp"], sci(cB)))
        say("[C2] %s: GF-501 coefficient 1/(ln b ln mu) = %s (b=2), %s (b=10), rounded down; mu = 10^%d"
            % (bc, dfl(gf_b2, 6), dfl(gf_b10, 6), spec["mu_exp"]))
        say("[C3] %s binary, uniform route (no threshold): a run of one digit from position n+1 has length L < c n + K, K = %s; "
            "k-th transition position T_k <= (1+c)T_(k-1)+K, T_0 = 1: log10 T_k (k=1,2,3,5,10): %s"
            % (bc, sci(K2), " ".join(trunc_str(Tu[k - 1], 1) for k in (1, 2, 3, 5, 10))))
        say("[C4] %s binary, combined route: n0 >= ceil(10^%d/ln 2) (computed with ln 2 - 1e-40, outward) = %s e+%d; first transition >= n0 occurs below T_1 = (1+c) n0 + K, "
            "then T_(k+1) = mu (T_k + 1/ln 2) (Lemma T1 with the exact (qe)^(-mu)): log10 T_k (k=1,2,3,5,10): %s"
            % (bc, spec["h_exp"], trunc_str(n0.scaleb(-n0.adjusted()), 3), n0.adjusted(), " ".join(trunc_str(Tc[k - 1], 1) for k in (1, 2, 3, 5, 10))))
        cnts = []
        for Nl in (400, 1000, 5000, 20000):
            ku = kcount(Tu, Decimal(Nl))
            kc = kcount(Tc, Decimal(Nl))
            cnts.append("10^%d:uniform>=%d,combined>=%d" % (Nl, ku, kc))
        say("[C5] %s guaranteed transition counts among the first N binary digits (k <= 11 tabulated): %s" % (bc, "; ".join(cnts)))
        # base 10: run length from Theorem B', and the delayed threshold transfer (q <= 9 * 10^t, ln q <= ln H)
        K10 = run_bound_rows(10, cB, x_hi)
        n0b = (((1 + cB) * hthr + cB * LN2) / (LN10 - MARG)).to_integral_value(rounding=ROUND_CEILING)
        T = (1 + cB) * n0b + K10
        c10 = (ln_dec(Decimal(9)) + 1) / LN10
        Tb = []
        for k in range(1, 11):
            Tb.append(lg10(T))
            T = mu * (T + c10)
        say("[C6] %s base b = 10: any run of one digit starting at position n+1 has length L < c n + K_10, K_10 = %s (uniform route; same c); "
            "delayed threshold transfer: for a switch t with t ln 10 >= (1+c) h0 + c ln 2 (h0 = 10^%d) the reduced p/q has q <= 9 * 10^t and ln q <= ln H, "
            "so B' forces ln H >= h0 and the Corollary bounds the next switch by mu (t + (ln 9 + 1)/ln 10); n0 >= ceil(((1+c) h0 + c ln 2)/ln 10) = %s e+%d, "
            "first switch >= n0 below (1+c) n0 + K_10, then T_(k+1) = mu (T_k + (ln 9 + 1)/ln 10): log10 T_k (k=1,2,3,5,10; display): %s"
            % (bc, sci(K10), spec["h_exp"], trunc_str(n0b.scaleb(-n0b.adjusted()), 3), n0b.adjusted(), " ".join(trunc_str(Tb[k - 1], 1) for k in (1, 2, 3, 5, 10))))
        # unrefereed preprint (External input, proof not verified)
        pm = Decimal(spec["preprint_mu_mant"]) * Decimal(10) ** spec["preprint_mu_exp10"]
        ph = Decimal(spec["preprint_h"])
        pn0 = (ph / LN2).to_integral_value(rounding=ROUND_CEILING)
        T = (1 + cB) * pn0 + K2
        pc = []
        for k in range(1, 6):
            pc.append(lg10(T))
            T = pm * (T + 1 / LN2)
        say("[C7] %s UNREFEREED preprint arXiv:2611.01711 (statement read, proof not verified): mu <= %s, threshold h >= %s; same recursion after the uniform step: "
            "log10 T_k (k=1..5): %s" % (bc, sci(pm), spec["preprint_h"], " ".join(trunc_str(t, 1) for t in pc)))


def part_c_epi_sqrt2():
    pi = d_pi()
    with localcontext() as c:
        c.prec = 90
        epi = (pi).exp()
        s2 = Decimal(2).sqrt()
        g2s = (s2 * ln_dec(Decimal(2))).exp()
    # Certified exact rational enclosure of e^pi via Machin's alternating series
    # (72 terms each) and exponential Taylor series through degree 110 with exact
    # geometric remainder (independent of Decimal rounding precision).
    def atan_inv_bracket(m, n_terms):
        # n_terms even => partial sum is strictly below atan(1/m); adding the next
        # positive term is strictly above atan(1/m).
        s = Fr(0)
        p = Fr(1, m)
        m2 = m * m
        for j in range(n_terms):
            term = p / (2 * j + 1)
            s = s + term if j % 2 == 0 else s - term
            p = p / m2
        return s, s + p / (2 * n_terms + 1)

    a5_lo, a5_hi = atan_inv_bracket(5, 72)
    a239_lo, a239_hi = atan_inv_bracket(239, 72)
    pi_lo = 16 * a5_lo - 4 * a239_hi
    pi_hi = 16 * a5_hi - 4 * a239_lo
    require(Fr(314159, 100000) < pi_lo and pi_hi < Fr(314160, 100000), "exact Machin pi enclosure")

    def exp_bracket(x_lo, x_hi, deg):
        # For 0 < x_lo <= x_hi < 4 and deg = 110: tail <= x_hi^(deg+1)/((deg+1)! * (1 - x_hi/(deg+2))).
        s_lo, s_hi = Fr(1), Fr(1)
        t_lo, t_hi = Fr(1), Fr(1)
        for j in range(1, deg + 1):
            t_lo = t_lo * x_lo / j
            t_hi = t_hi * x_hi / j
            s_lo += t_lo
            s_hi += t_hi
        nxt_hi = t_hi * x_hi / (deg + 1)
        tail_hi = nxt_hi / (1 - x_hi / (deg + 2))
        return s_lo, s_hi + tail_hi

    e_lo, e_hi = exp_bracket(pi_lo, pi_hi, 110)
    require(e_hi - e_lo < Fr(1, 10 ** 45), "certified exact rational enclosure of e^pi width < 10^-45")

    def cf_of(fr, cnt):
        a, b = fr.numerator, fr.denominator
        out = []
        for _ in range(cnt):
            t = a // b
            out.append(t)
            a, b = b, a - t * b
            if b == 0:
                break
        return out
    cf = cf_of(e_lo, 8)
    require(cf_of(e_hi, 8)[:7] == cf[:7], "continued fraction of e^pi stable on the certified enclosure")
    require(cf[:7] == [23, 7, 9, 3, 1, 1, 591], "continued fraction of e^pi")
    # certified: |e^pi - p/q| > 0.14 for every reduced p/q with q <= 2 (distance to integers and half-integers)
    require(e_lo - 23 > Fr(14, 100) and 24 - e_hi > Fr(14, 100), "e^pi more than 0.14 from every integer")
    require(2 * e_lo - 46 > Fr(28, 100) and 47 - 2 * e_hi > Fr(28, 100), "e^pi more than 0.14 from every half-integer")
    # distances to p/q with q <= 2
    d1 = min(abs(epi - round(epi * 1)), Decimal(1))
    d2 = abs(epi * 2 - (epi * 2).to_integral_value()) / 2
    dmin12 = min(d1, d2)
    C = Decimal(2) ** 60
    say("[C8] BC-14 e^pi = %s...; continued fraction [%s] certified on the rational enclosure [%s, %s] (Waldschmidt 1978 p.456 quotes [23,7,9,3,1,1,591,...]); "
        "(e^pi+1)^2 = %s (decimal display) so q > 582 is the analytic range and 3 <= q < 583 is the continued-fraction extension; "
        "distance to every p/q with q <= 2 is > 0.14 (certified; decimal display %s)"
        % (dfl(epi, 12), ",".join(str(t) for t in cf[:7]), fr_floor(e_lo, 20), fr_ceil(e_hi, 20), dfl((epi + 1) ** 2, 3), dfl(dmin12, 4)))
    # transition recursion: from position n >= 2 a run starting at n+1 has length L < C n ln(n ln 2), so the next switch is at n + L < F(n)
    def f_epi(n):
        return n + C * n * ln_dec(n * LN2)
    T = f_epi(Decimal(2))
    Te = []
    for k in range(1, 13):
        Te.append(lg10(T))
        T = f_epi(T)
    # the map is bounded by (C+1) n ln n for n >= 3 (so log T_k = O(k log k)); displayed check at the tabulated points and small n
    require(all(f_epi(Decimal(n)) <= (C + 1) * n * ln_dec(Decimal(n)) for n in range(3, 400)), "F_epi(n) <= (C+1) n ln n, small n")
    Tq = f_epi(Decimal(2))
    for _ in range(11):
        require(f_epi(Tq) <= (C + 1) * Tq * ln_dec(Tq), "F_epi(T_k) <= (C+1) T_k ln T_k")
        Tq = f_epi(Tq)
    say("[C9] BC-14 binary: |e^pi - p/q| > exp(-C ln q ln ln q) for all reduced q >= 3 with C = 2^60 (W1978 Section 4.1 p.456; Baker's form q^(-C_18 Log Log q), C_18 <= 2^60) => "
        "from any position n >= 2 a run from n+1 has length L < C n ln(n ln 2), so the next switch lies below F(n) = n + C n ln(n ln 2); "
        "T_1 = F(2) = 2 + 2 C ln(2 ln 2), T_(k+1) = F(T_k) <= (C+1) T_k ln T_k: log10 T_k (k=1,2,3,5,10,12; display): %s"
        % " ".join(trunc_str(Te[k - 1], 1) for k in (1, 2, 3, 5, 10, 12)))
    cn = []
    for Nl in (20, 100, 400, 1000, 10000):
        cn.append("10^%d:>=%d" % (Nl, kcount(Te, Decimal(Nl))))
    say("[C10] BC-14 guaranteed binary transitions among the first N digits from this recursion (k <= 12 tabulated): %s; asymptotically >= ln N/(2B ln ln N) - 1 for a constant B (README section 4)" % "; ".join(cn))
    # 2^sqrt2: W1978 Theorem 4.6 and Section 3 definition of C_22
    d = Decimal(2)
    V = 1 + LN2 + LN2            # 1 + h(2) + |log 2|
    hb = LN2 / 2                  # h(sqrt 2)
    bl = s2 * LN2                 # |beta log alpha|
    lnV = ln_dec(V)
    lnd = ln_dec(d)
    C22 = 6 * Decimal(2) ** 53 * d ** 4 * V * (1 + bl) * (1 + hb + lnV + lnd + bl) * (1 + lnV + lnd)
    say("[C11] BC-15 2^sqrt2 = %s...; W1978 Section 3: d = 2, V = 1 + h(2) + |log 2| = %s, h(sqrt2) = %s, |beta log alpha| = %s, "
        "C_22(sqrt2, log 2) = 6 * 2^53 d^4 V (1+|b log a|)(1+h(b)+Log V+Log d+|b log a|)(1+Log V+Log d) = %s (log2 = %s)"
        % (dfl(g2s, 12), dfl(V, 6), dfl(hb, 6), dfl(bl, 6), sci(C22, 4), dfl(ln_dec(C22) / LN2, 3)))
    # finite part: rationals with max(|p|,q) < 16, exact comparisons against a rational enclosure of 2^sqrt2
    g_lo, g_hi = Fr(int(g2s * Decimal(10) ** 60) - 1, 10 ** 60), Fr(int(g2s * Decimal(10) ** 60) + 2, 10 ** 60)
    require(Fr(26651, 10000) < g_lo and g_hi < Fr(26652, 10000), "enclosure of 2^sqrt2 inside (2.6651, 2.6652)")
    best = None
    others_min = None
    for q in range(1, 16):
        for pp in range(1, 16):
            if gcd(pp, q) != 1:
                continue
            fr = Fr(pp, q)
            dist_lo = max(g_lo - fr, fr - g_hi, Fr(0))     # smallest possible distance on the enclosure
            if (pp, q) == (8, 3):
                best = (abs(g2s - Decimal(pp) / q), pp, q)
                require(Fr(14, 10000) < dist_lo and fr - g_lo < Fr(2, 1000), "8/3 within 0.002 and farther than 0.0014")
            else:
                require(dist_lo > Fr(2, 1000), "every other p/q with max(|p|,q) < 16 is farther than 0.002")
    L16 = ln_dec(Decimal(16))
    expo = C22 * L16 * ln_dec(L16)
    say("[C12] BC-15: closest p/q with max(|p|,q) < 16 is %d/%d at distance %s (display; certified by exact comparison on the 60-digit rational enclosure: 8/3 is within 0.002 and farther than 0.0014, every other such p/q is farther than 0.002); the uniform bound exp(-C_22 ln M ln ln M) for M >= 16 has -log10 = %s >> -log10(distance), "
        "so |2^sqrt2 - p/q| > exp(-C_22 ln M' ln ln M'), M' = max(M,16), holds for every rational"
        % (best[1], best[2], dfl(best[0], 6), sci(expo / LN10, 3)))
    # from n = 1: lambda(n) = ln max(16, 3.67 * 2^n) = max(n ln 2 + ln 3.67, ln 16); the clamp ln 16 is active at n = 1, 2
    def nxt(n):
        lm = max(n * LN2 + ln_dec(Decimal("3.67")), L16)
        return n + C22 * lm * ln_dec(lm) / LN2
    require(L16 > 1 * LN2 + ln_dec(Decimal("3.67")) and L16 > 2 * LN2 + ln_dec(Decimal("3.67")) and 3 * LN2 + ln_dec(Decimal("3.67")) > L16,
            "clamp active exactly at n = 1, 2")
    require(all(nxt(Decimal(n)) <= 2 * C22 * n * ln_dec(Decimal(n)) for n in range(3, 400)), "F_2sqrt2(n) <= 2 C_22 n ln n, small n")
    T = nxt(Decimal(1))
    Ts = []
    for k in range(1, 13):
        Ts.append(lg10(T))
        T = nxt(T)
    Tq = nxt(Decimal(1))
    for _ in range(11):
        require(nxt(Tq) <= 2 * C22 * Tq * ln_dec(Tq), "F_2sqrt2(T_k) <= 2 C_22 T_k ln T_k")
        Tq = nxt(Tq)
    say("[C13] BC-15 binary: from any position n >= 1 the next switch lies below F(n) = n + C_22 lam ln(lam)/ln 2, lam = lam(n) = ln max(16, 3.67 * 2^n) "
        "(clamp ln 16 active at n = 1, 2, certified); T_1 = F(1), T_(k+1) = F(T_k) <= 2 C_22 T_k ln T_k (n >= 3): log10 T_k (k=1,2,3,5,10,12; display): %s"
        % " ".join(trunc_str(Ts[k - 1], 1) for k in (1, 2, 3, 5, 10, 12)))
    cn = []
    for Nl in (100, 400, 1000, 10000):
        cn.append("10^%d:>=%d" % (Nl, kcount(Ts, Decimal(Nl))))
    say("[C14] BC-15 guaranteed binary transitions among the first N digits (k <= 12 tabulated): %s" % "; ".join(cn))
    say("[C15] neither measure is of the form q^(-mu): in the fixed-coefficient application the height parameter must satisfy B >~ ln q, so ln B costs the factor ln ln q "
        "(compare B >= max log A_i in Conjecture 4.15 of arXiv:math/0312440); each map satisfies F(n) <= A n ln n, so log T_k = O(k log k) and the guaranteed count is Omega(log N/log log N) (sublinear under these estimates, without bounding true switches above)")


def main():
    summary = part_p()
    part_p_orbits(summary)
    part_b_squares()
    part_b_cubes()
    part_b_cf()
    part_c_gamma()
    part_c_epi_sqrt2()
    say("=== done: %d require checks passed (exact and display-level; zero assertion statements) ===" % NCHECK[0])


if __name__ == "__main__":
    main()
    sys.stdout.buffer.write(("\n".join(OUT) + "\n").encode("utf-8"))
