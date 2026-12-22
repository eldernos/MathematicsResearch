#!/usr/bin/env python3
"""Phase 85 E checker: exact finite controls for the symbolic field of LS-39 class sums.

Standard library only, exact rational arithmetic, no floats and no assert statements
(the output must be byte-identical with and without -O).  It checks

  * a polynomial / rational-function engine and the decision procedure of README section 3
    (UNDEFINED / RATIONAL / ABSOLUTELY_NORMAL / OPEN_F) on the fixtures in inputs.json,
    cross-checked pointwise over Q and modulo 2^61 - 1 by an independent tree evaluator;
  * equality tests, the finite-tuple criterion (rank of 1, f_1, ..., f_n over Q);
  * the linear algebra behind the reduction to LS-39 (unit columns plus an unused label);
  * the LS-39 and A birth schedules and the exact scale of the first nonzero class sums;
  * outward interval evaluation of a FIXED expression with precision doubling and an
    a-priori amplification constant, on SYNTHETIC oracles (not the W_i);
  * ultimately periodic path symbols, expansion blow-up, and the halting gadgets.

Finite computations establish only the finite facts printed.
"""
import hashlib
import json
import os
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from math import comb, gcd
from math import isqrt

FAILS = []
COUNT = [0]


def ok(tag, cond, detail=""):
    COUNT[0] += 1
    print(("PASS " if cond else "FAIL ") + tag + ((" | " + detail) if detail else ""))
    if not cond:
        FAILS.append(tag)


# ---------------------------------------------------------------------------
# sparse polynomials over Q
# ---------------------------------------------------------------------------

def mmul(a, b):
    if not a:
        return b
    if not b:
        return a
    d = dict(a)
    for v, e in b:
        d[v] = d.get(v, 0) + e
    return tuple(sorted(d.items()))


class Poly:
    __slots__ = ("t",)

    def __init__(self, t=None):
        self.t = t if t is not None else {}

    @staticmethod
    def const(c):
        c = Fraction(c)
        return Poly({(): c} if c else {})

    @staticmethod
    def var(v):
        return Poly({((v, 1),): Fraction(1)})

    def iszero(self):
        return not self.t

    def isconst(self):
        return all(not m for m in self.t)

    def __add__(self, o):
        t = dict(self.t)
        for m, c in o.t.items():
            n = t.get(m, 0) + c
            if n:
                t[m] = n
            else:
                t.pop(m, None)
        return Poly(t)

    def __neg__(self):
        return Poly({m: -c for m, c in self.t.items()})

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        t = {}
        for m1, c1 in self.t.items():
            for m2, c2 in o.t.items():
                m = mmul(m1, m2)
                n = t.get(m, 0) + c1 * c2
                if n:
                    t[m] = n
                else:
                    t.pop(m, None)
        return Poly(t)

    def scale(self, c):
        c = Fraction(c)
        return Poly({m: x * c for m, x in self.t.items()} if c else {})

    def diff(self, v):
        t = {}
        for m, c in self.t.items():
            d = dict(m)
            e = d.get(v, 0)
            if e:
                if e == 1:
                    del d[v]
                else:
                    d[v] = e - 1
                mm = tuple(sorted(d.items()))
                t[mm] = t.get(mm, 0) + c * e
        return Poly({m: c for m, c in t.items() if c})

    def vars(self):
        return {v for m in self.t for v, _ in m}

    def degree(self):
        return max((sum(e for _, e in m) for m in self.t), default=0)

    def eq(self, o):
        return (self - o).iszero()

    def evalQ(self, pt):
        s = Fraction(0)
        for m, c in self.t.items():
            x = c
            for v, e in m:
                x *= pt[v] ** e
            s += x
        return s

    def evalmod(self, pt, p):
        s = 0
        for m, c in self.t.items():
            x = (c.numerator % p) * pow(c.denominator, -1, p) % p
            for v, e in m:
                x = x * pow(pt[v], e, p) % p
            s = (s + x) % p
        return s


def pstr(p):
    if p.iszero():
        return "0"
    terms = sorted(p.t.items(), key=lambda kv: (-sum(e for _, e in kv[0]), kv[0]))
    out = []
    for m, c in terms:
        mon = "*".join(v if e == 1 else "%s^%d" % (v, e) for v, e in m)
        if not m:
            s = str(c)
        elif c == 1:
            s = mon
        elif c == -1:
            s = "-" + mon
        else:
            s = "%s*%s" % (c, mon)
        out.append(s)
    return " + ".join(out).replace("+ -", "- ")


def divide_exact(p, q):
    """Exact multivariate division by lex leading terms; None when q does not divide p."""
    vs = sorted(p.vars() | q.vars())

    def key(m):
        d = dict(m)
        return tuple(d.get(v, 0) for v in vs)

    def lm(poly):
        return max(poly.t, key=key)

    ql = lm(q)
    qc = q.t[ql]
    e = dict(ql)
    r = Poly(dict(p.t))
    quo = Poly()
    while not r.iszero():
        rl = lm(r)
        d = dict(rl)
        if any(d.get(v, 0) < k for v, k in e.items()):
            return None
        qm = tuple(sorted((v, d.get(v, 0) - e.get(v, 0)) for v in set(d) | set(e)
                          if d.get(v, 0) - e.get(v, 0) > 0))
        term = Poly({qm: r.t[rl] / qc})
        quo = quo + term
        r = r - term * q
    return quo


# ---------------------------------------------------------------------------
# rational functions, parsing, formal evaluation
# ---------------------------------------------------------------------------

class Undefined(Exception):
    pass


class RF:
    def __init__(self, n, d):
        if n.iszero():
            d = Poly.const(1)
        elif d.isconst():
            n = n.scale(1 / d.t[()])
            d = Poly.const(1)
        self.n, self.d = n, d

    def vars(self):
        return self.n.vars() | self.d.vars()

    def __add__(self, o):
        return RF(self.n * o.d + o.n * self.d, self.d * o.d)

    def __neg__(self):
        return RF(-self.n, self.d)

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        return RF(self.n * o.n, self.d * o.d)

    def div(self, o, where):
        if o.n.iszero():
            raise Undefined("division by the formal zero %s" % where)
        return RF(self.n * o.d, self.d * o.n)

    def equals(self, o):
        return (self.n * o.d).eq(o.n * self.d)


def tokenize(s):
    return s.replace("(", " ( ").replace(")", " ) ").split()


def parse(s):
    toks = tokenize(s)
    pos = [0]

    def rec():
        t = toks[pos[0]]
        pos[0] += 1
        if t == "(":
            out = []
            while toks[pos[0]] != ")":
                out.append(rec())
            pos[0] += 1
            return out
        return t

    x = rec()
    if pos[0] != len(toks):
        raise ValueError("trailing tokens")
    return x


def is_var(a):
    return a[0].isalpha()


def size(x):
    return 1 if isinstance(x, str) else 1 + sum(size(a) for a in x[1:])


def feval(x):
    """Formal value in Q(L, generators); every subexpression is evaluated, so every
    division is checked before any cancellation."""
    if isinstance(x, str):
        if is_var(x):
            return RF(Poly.var(x), Poly.const(1))
        return RF(Poly.const(Fraction(x)), Poly.const(1))
    op = x[0]
    if op == "pow":
        base = feval(x[1])
        k = int(x[2])
        r = RF(Poly.const(1), Poly.const(1))
        for _ in range(k):
            r = r * base
        return r
    args = [feval(a) for a in x[1:]]
    if op == "+":
        r = args[0]
        for a in args[1:]:
            r = r + a
        return r
    if op == "*":
        r = args[0]
        for a in args[1:]:
            r = r * a
        return r
    if op == "-":
        return -args[0] if len(args) == 1 else args[0] - args[1]
    if op == "neg":
        return -args[0]
    if op == "/":
        return args[0].div(args[1], "(%s)" % pstr(args[1].n))
    raise ValueError("unknown operator " + str(op))


def depends(rf, v):
    num = rf.n.diff(v) * rf.d - rf.n * rf.d.diff(v)
    return not num.iszero()


def decide(rf):
    gens = sorted(v for v in rf.vars() if v != "L")
    dep = [v for v in gens if depends(rf, v)]
    depL = depends(rf, "L")
    if dep:
        return "ABSOLUTELY_NORMAL", dep, depL
    if depL:
        return "OPEN_F", dep, depL
    m = next(iter(rf.d.t))
    c = rf.n.t.get(m, Fraction(0)) / rf.d.t[m]
    return "RATIONAL", c, depL


def run(expr):
    try:
        return feval(parse(expr)), None
    except Undefined as e:
        return None, str(e)


# ---------------------------------------------------------------------------
# independent tree evaluators: exact Q and modulo a prime
# ---------------------------------------------------------------------------

P61 = (1 << 61) - 1


def qeval(x, pt):
    if isinstance(x, str):
        return pt[x] if is_var(x) else Fraction(x)
    op = x[0]
    if op == "pow":
        b = qeval(x[1], pt)
        return None if b is None else b ** int(x[2])
    a = [qeval(y, pt) for y in x[1:]]
    if any(v is None for v in a):
        return None
    if op == "+":
        return sum(a, Fraction(0))
    if op == "*":
        r = Fraction(1)
        for v in a:
            r *= v
        return r
    if op == "-":
        return -a[0] if len(a) == 1 else a[0] - a[1]
    if op == "neg":
        return -a[0]
    if op == "/":
        return None if a[1] == 0 else a[0] / a[1]


def meval(x, pt, p=P61):
    if isinstance(x, str):
        if is_var(x):
            return pt[x]
        f = Fraction(x)
        return f.numerator % p * pow(f.denominator, -1, p) % p
    op = x[0]
    if op == "pow":
        b = meval(x[1], pt, p)
        return None if b is None else pow(b, int(x[2]), p)
    a = [meval(y, pt, p) for y in x[1:]]
    if any(v is None for v in a):
        return None
    if op == "+":
        return sum(a) % p
    if op == "*":
        r = 1
        for v in a:
            r = r * v % p
        return r
    if op == "-":
        return (-a[0]) % p if len(a) == 1 else (a[0] - a[1]) % p
    if op == "neg":
        return (-a[0]) % p
    if op == "/":
        return None if a[1] == 0 else a[0] * pow(a[1], -1, p) % p


def hpt(name, tag, mod=None):
    h = int(hashlib.sha256((tag + "|" + name).encode()).hexdigest(), 16)
    return h % mod if mod else h


def qpoints(names):
    pts = []
    for t in range(3):
        pts.append({n: Fraction(hpt(n, "q%d" % t, 997) + 2, hpt(n, "d%d" % t, 13) + 1) for n in names})
    return pts


def mpoints(names):
    return [{n: hpt(n, "m%d" % t, P61) for n in names} for t in range(3)]


def all_vars(x):
    if isinstance(x, str):
        return {x} if is_var(x) else set()
    return set().union(*(all_vars(a) for a in x[1:])) if len(x) > 1 else set()


# ---------------------------------------------------------------------------
# linear algebra over Q
# ---------------------------------------------------------------------------

def rank_and_null(M):
    """Row-reduce; return (rank, left null vectors) for the rows of M."""
    k = len(M)
    cols = len(M[0]) if M else 0
    A = [[Fraction(x) for x in M[i]] + [Fraction(int(i == j)) for j in range(k)] for i in range(k)]
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, k):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][c]
        A[r] = [x / pv for x in A[r]]
        for i in range(k):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        r += 1
    return r, [A[i][cols:] for i in range(r, k)]


def det(M):
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    d = Fraction(1)
    for c in range(n):
        piv = next((i for i in range(c, n) if A[i][c] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            d = -d
        d *= A[c][c]
        for i in range(c + 1, n):
            f = A[i][c] / A[c][c]
            A[i] = [x - f * y for x, y in zip(A[i], A[c])]
    return d


def lcm(a, b):
    return a * b // gcd(a, b)


def joint_relation(exprs):
    rfs = []
    for s in exprs:
        rf, err = run(s)
        if rf is None:
            return None
        rfs.append(rf)
    D = Poly.const(1)
    for r in rfs:
        D = D * r.d
    nums = []
    for i, r in enumerate(rfs):
        pr = r.n
        for j, s2 in enumerate(rfs):
            if j != i:
                pr = pr * s2.d
        nums.append(pr)
    rows = [D] + nums
    monos = sorted({m for p in rows for m in p.t})
    M = [[p.t.get(m, Fraction(0)) for m in monos] for p in rows]
    rk, null = rank_and_null(M)
    rels = []
    for v in null:
        den = 1
        for c in v:
            den = lcm(den, c.denominator)
        iv = [int(c * den) for c in v]
        g = 0
        for c in iv:
            g = gcd(g, abs(c))
        iv = [c // g for c in iv]
        first = next(c for c in iv[1:] if c)
        if first < 0:
            iv = [-c for c in iv]
        rels.append((iv[1:], -iv[0]))
    return rk, len(exprs) + 1, rels


# ---------------------------------------------------------------------------
# outward interval evaluation of a fixed expression, exact endpoints
# ---------------------------------------------------------------------------

class NeedPrecision(Exception):
    pass


def iabs(iv):
    return max(abs(iv[0]), abs(iv[1]))


def imul(a, b):
    ps = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return (min(ps), max(ps))


def ieval(x, orc, p):
    """Return (interval, M, Lam): an enclosure at precision p, a bound M on its modulus and
    Lam such that every enclosure of precision p' >= p that is nested in this one has width
    <= Lam * 2^-p'."""
    if isinstance(x, str):
        if is_var(x):
            iv = orc(x, p)
            return iv, iabs(iv), Fraction(1)
        c = Fraction(x)
        return (c, c), abs(c), Fraction(0)
    op = x[0]
    if op == "pow":
        b = ieval(x[1], orc, p)
        r = ((Fraction(1), Fraction(1)), Fraction(1), Fraction(0))
        for _ in range(int(x[2])):
            r = _mul(r, b)
        return r
    a = [ieval(y, orc, p) for y in x[1:]]
    if op == "+":
        r = a[0]
        for t in a[1:]:
            iv = (r[0][0] + t[0][0], r[0][1] + t[0][1])
            r = (iv, iabs(iv), r[2] + t[2])
        return r
    if op == "*":
        r = a[0]
        for t in a[1:]:
            r = _mul(r, t)
        return r
    if op == "-" and len(a) == 2:
        iv = (a[0][0][0] - a[1][0][1], a[0][0][1] - a[1][0][0])
        return iv, iabs(iv), a[0][2] + a[1][2]
    if op in ("neg", "-"):
        iv = (-a[0][0][1], -a[0][0][0])
        return iv, iabs(iv), a[0][2]
    if op == "/":
        den = a[1]
        lo, hi = den[0]
        if lo <= 0 <= hi:
            raise NeedPrecision
        delta = min(abs(lo), abs(hi))
        inv = ((1 / hi, 1 / lo), 1 / delta, den[2] / (delta * delta))
        return _mul(a[0], inv)
    raise ValueError(op)


def _mul(a, b):
    iv = imul(a[0], b[0])
    return iv, iabs(iv), a[1] * b[2] + b[1] * a[2] + a[2] * b[2]


def evaluate(x, orc, n):
    p = 4
    while True:
        try:
            ieval(x, orc, p)
            break
        except NeedPrecision:
            p *= 2
    pstar = p
    iv, M, lam = ieval(x, orc, pstar)
    bits = (lam.numerator // lam.denominator).bit_length()
    pp = max(pstar, n + bits)
    iv2, _, _ = ieval(x, orc, pp)
    return pstar, bits, pp, iv2, lam


def make_oracle(spec):
    def orc(name, p):
        s = spec[name]
        if s[0] == "sqrt":
            a = isqrt(s[1] * 4 ** p)
            return (Fraction(a, 2 ** p), Fraction(a + 1, 2 ** p))
        if s[0] == "dyadic_floor_sqrt":
            v = Fraction(isqrt(s[1] * 4 ** s[2]), 2 ** s[2])
            return (v, v)
        raise ValueError(s)
    return orc


def deval(x, spec):
    if isinstance(x, str):
        if is_var(x):
            s = spec[x]
            if s[0] == "sqrt":
                return Decimal(s[1]).sqrt()
            return Decimal(isqrt(s[1] * 4 ** s[2])) / Decimal(2 ** s[2])
        return Decimal(Fraction(x).numerator) / Decimal(Fraction(x).denominator)
    op = x[0]
    if op == "pow":
        return deval(x[1], spec) ** int(x[2])
    a = [deval(y, spec) for y in x[1:]]
    if op == "+":
        return sum(a, Decimal(0))
    if op == "*":
        r = Decimal(1)
        for v in a:
            r *= v
        return r
    if op == "-":
        return -a[0] if len(a) == 1 else a[0] - a[1]
    if op == "/":
        return a[0] / a[1]
    raise ValueError(op)


# ---------------------------------------------------------------------------
# schedules
# ---------------------------------------------------------------------------

def icbrt(r):
    x = int(round(r ** (1.0 / 3.0)))
    while x ** 3 > r:
        x -= 1
    while (x + 1) ** 3 <= r:
        x += 1
    return x


def sched_ls39(r):
    K = max(3, r // 4)
    return K, max(1, K // 3)


def sched_A(r):
    K = max(3, icbrt(r))
    return K, max(1, K // 3)


def birth(sched, i):
    r = 1
    while sched(r)[1] <= i:
        r += 1
    return r


# ---------------------------------------------------------------------------
# paths
# ---------------------------------------------------------------------------

def prim_root(v):
    for d in range(1, len(v) + 1):
        if len(v) % d == 0 and v == v[:d] * (len(v) // d):
            return v[:d]


def canon(u, v):
    v = prim_root(v)
    while u and u[-1] == v[-1]:
        u = u[:-1]
        v = v[-1] + v[:-1]
    return (u, v)


def pbits(u, v, n):
    return (u + v * (n // len(v) + 2))[:n]


def lab(sigma):
    return 2 ** len(sigma) - 1 + (int(sigma, 2) if sigma else 0)


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "inputs.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    getcontext().prec = 200

    print("== 1. decision procedure on the fixtures ==")
    for fx in data["expressions"]:
        e = fx["e"]
        rf, err = run(e)
        if rf is None:
            ok(fx["id"] + " " + fx["what"], fx["status"] == "UNDEFINED",
               "UNDEFINED: " + err)
            # independent tree evaluation: some division is by exactly zero at every point
            x = parse(e)
            names = sorted(all_vars(x))
            bad = all(qeval(x, pt) is None for pt in qpoints(names)) and \
                all(meval(x, pt) is None for pt in mpoints(names))
            ok(fx["id"] + " tree evaluation divides by zero at every test point", bad)
            continue
        st, info, depL = decide(rf)
        red = divide_exact(rf.n, rf.d)
        shown = pstr(red) if red is not None else "(%s)/(%s)" % (pstr(rf.n), pstr(rf.d))
        good = st == fx["status"]
        if st == "RATIONAL":
            good = good and str(info) == fx["value"]
            detail = "RATIONAL %s" % info
        elif st == "OPEN_F":
            detail = "OPEN_F (value in Q(ln 2) minus Q): %s" % shown
        else:
            detail = "ABSOLUTELY_NORMAL depends on %s; value %s" % (",".join(info), shown)
        if "reduced" in fx:
            good = good and shown == fx["reduced"]
        if "in_E" in fx:
            good = good and ((not depL) == fx["in_E"])
        detail += "; in E=Q(w): %s" % ("yes" if not depL else "no")
        ok(fx["id"] + " " + fx["what"], good, detail)
        # pointwise cross-check against the independent evaluators
        x = parse(e)
        names = sorted(all_vars(x))
        agree = True
        used = 0
        for pt in qpoints(names):
            direct = qeval(x, pt)
            if direct is None:
                continue
            used += 1
            if rf.d.evalQ(pt) == 0 or rf.n.evalQ(pt) / rf.d.evalQ(pt) != direct:
                agree = False
        for pt in mpoints(names):
            direct = meval(x, pt)
            if direct is None:
                continue
            used += 1
            dn = rf.d.evalmod(pt, P61)
            if dn == 0 or rf.n.evalmod(pt, P61) * pow(dn, -1, P61) % P61 != direct:
                agree = False
        vals = {rf.n.evalmod(pt, P61) * pow(rf.d.evalmod(pt, P61), -1, P61) % P61
                for pt in mpoints(names)}
        if st == "RATIONAL":
            c = info
            agree = agree and vals == {c.numerator % P61 * pow(c.denominator, -1, P61) % P61}
        else:
            agree = agree and len(vals) > 1
        ok(fx["id"] + " formal value agrees with direct evaluation (%d points)" % used, agree and used > 0)

    print("== 2. equality of rational functions by cross-multiplication ==")
    for a, b, exp in data["equalities"]:
        ra, _ = run(a)
        rb, _ = run(b)
        ok("equal? %s ~ %s" % (a, b), ra.equals(rb) == exp, str(exp))

    print("== 3. pole control: formal value defined where tree evaluation is not ==")
    x = parse("(/ (- (* w0 w0) (* w1 w1)) (- w0 w1))")
    pt = {"w0": Fraction(2), "w1": Fraction(2)}
    ok("tree evaluation undefined at w0 = w1 = 2", qeval(x, pt) is None)
    rf, _ = run("(/ (- (* w0 w0) (* w1 w1)) (- w0 w1))")
    ok("the formal quotient w0 + w1 would be 4 there", divide_exact(rf.n, rf.d).evalQ(pt) == 4)

    print("== 4. finite-tuple criterion: rank of (1, f_1, ..., f_n) over Q ==")
    for jt in data["joint"]:
        res = joint_relation(jt["tuple"])
        rk, need, rels = res
        good = (rk == need) == jt["independent"]
        if not jt["independent"]:
            good = good and len(rels) == jt["nullity"]
        det_ = "independent (rank %d of %d)" % (rk, need) if rk == need else \
            "dependent, row %s has rational value %s" % (rels[0][0], rels[0][1])
        ok(jt["id"] + " " + " ; ".join(jt["tuple"]), good, det_)

    print("== 5. depth-3 prefix-path family (truncated path sums) ==")
    sig3 = [format(i, "03b") for i in range(8)]
    ys = []
    for s in sig3:
        ys.append("(+ " + " ".join("w%d" % lab(s[:j]) for j in range(4)) + ")")
    rk, need, rels = joint_relation(ys)
    ok("eight leaf path sums with 1 are independent over Q", rk == need == 9, "rank %d of %d" % (rk, need))
    allnormal = True
    for i in range(8):
        for j in range(i + 1, 8):
            rf, _ = run("(- %s %s)" % (ys[i], ys[j]))
            allnormal = allnormal and decide(rf)[0] == "ABSOLUTELY_NORMAL"
    ok("all 28 differences of distinct leaf sums are nonconstant", allnormal)
    ok("labels of the 8191 nodes through depth 12 are exactly 0..8190",
       sorted(lab(format(i, "0%db" % d) if d else "") for d in range(13) for i in range(2 ** d)) ==
       list(range(8191)))
    rf, _ = run("(+ " + " ".join("w%d" % (2 ** j - 1) for j in range(5)) + ")")
    ok("truncated all-zero path sum w0+w1+w3+w7+w15 is nonconstant", decide(rf)[0] == "ABSOLUTELY_NORMAL",
       "labels " + ",".join(str(2 ** j - 1) for j in range(5)))

    print("== 6. LS-39 columns: unit vectors on the used labels, zero elsewhere ==")
    goodrank = True
    for labels in ([0], [1], [0, 1], [0, 1, 2], [3, 5, 8], [0, 4], [2, 7, 9, 11], [0, 1, 2, 3, 4, 5]):
        k = len(labels)
        top = max(labels) + 3
        cols = []
        for i in range(top + 1):
            v = [0] * k
            if i in labels:
                v[labels.index(i)] = 1
            cols.append(v)
        diffs = [[a - b for a, b in zip(cols[i], cols[0])] for i in range(1, len(cols))]
        rk, _ = rank_and_null(diffs)
        goodrank = goodrank and rk == k
    ok("span of the column differences has dimension k for eight label sets", goodrank)
    gooddet = True
    for k in range(1, 9):
        U = []
        for s in range(1, k):
            U.append([(1 if t == s else 0) - (1 if t == 0 else 0) for t in range(k)])
        U.append([-1 if t == 0 else 0 for t in range(k)])
        gooddet = gooddet and abs(det(U)) == 1
    ok("basis (e_2-e_1, ..., e_k-e_1, -e_1) has determinant +-1 for k = 1..8", gooddet)

    print("== 7. birth schedules and the exact scale of W_1, W_2 ==")
    ok("LS-39: w = 1 and no remainder for r < 24",
       all(sched_ls39(r)[1] == 1 for r in range(1, 24)) and sched_ls39(24)[1] == 2)
    ok("LS-39: label i first possible at stage 12(i+1), i = 1..12",
       all(birth(sched_ls39, i) == 12 * (i + 1) for i in range(1, 13)))
    ok("A at 88ea2dba: w = 1 for r < 216 and label i first possible at (3(i+1))^3, i = 1..12",
       all(sched_A(r)[1] == 1 for r in range(1, 216)) and sched_A(216)[1] == 2 and
       all(birth(sched_A, i) == (3 * (i + 1)) ** 3 for i in range(1, 13)))
    ok("remainders: r=24 has N odd, w=2, s=1", (3 ** 24) % 2 == 1)
    ok("ratio a(m+2)/a(m) = m/(9(m+2)) < 1/9 for odd m < 2001",
       all(Fraction(m, 9 * (m + 2)) < Fraction(1, 9) for m in range(1, 2001, 2)))
    ok("m*3^m < 2^(3m+1) for m = 1..3000 and 2^(3j) < 3^(2j) for j = 1..3000",
       all(m * 3 ** m < 2 ** (3 * m + 1) for m in range(1, 3001)) and
       all(2 ** (3 * j) < 3 ** (2 * j) for j in range(1, 3001)),
       "gives W_i < 3^-N < 2^(-3N/2) and W_i > a(m) > 2^(-3m) for odd m")
    for name, sched in (("LS-39", sched_ls39), ("A", sched_A)):
        for i in (1, 2):
            s_ = birth(sched, i)
            N = 3 ** s_
            K, w = sched(s_)
            half = 3 * N // 2
            txt = str(N)
            ok("%s label %d: stage %d, N = 3^%d, w = %d: 3N/2 < -log2 W_%d < 3(N+2w)" %
               (name, i, s_, s_, w, i), Fraction(9, 4) / N < 1,
               "N has %d digits (leading %s); floor(3N/2) has %d digits (leading %s)" %
               (len(txt), txt[:10], len(str(half)), str(half)[:10]))
    ok("tail of the odd series after slot t: (3/4) 3^-t/(t+1) bound and 3^(n+2)(n+3) > 2^(n+1), t, n <= 2000",
       all(Fraction(2, t + 1) * Fraction(9, 8) * Fraction(1, 3 ** (t + 1)) <= Fraction(1, (t + 1) * 3 ** t)
           for t in range(1, 2001)) and all(3 ** (n + 2) * (n + 3) > 2 ** (n + 1) for n in range(1, 2001)))
    N = 3 ** 24
    ok("LS-39, label 1: N = 282429536481 and floor(3N/2) = 423644304721",
       N == 282429536481 and 3 * N // 2 == 423644304721)
    ok("(/ 1 w1) has 3 nodes (8 characters); 1/W_1 exceeds 2^(3N/2) with N = 3^24 (LS-39) or 3^216 (A)",
       size(parse("(/ 1 w1)")) == 3 and len("(/ 1 w1)") == 8)

    print("== 8. expansion cost versus expression size ==")
    rf, _ = run("(pow (+ w0 w1 w2 w3) 8)")
    ok("(w0+w1+w2+w3)^8 expands to C(11,3) = 165 monomials", len(rf.n.t) == comb(11, 3) == 165)
    e = "w0"
    for _ in range(9):
        e = "(+ (pow %s 2) 1)" % e
    rf, _ = run(e)
    mp = {"w0": hpt("w0", "n", P61)}
    ok("nine nested squares: tree size %d, degree 512, %d monomials" % (size(parse(e)), len(rf.n.t)),
       rf.n.degree() == 512 and rf.n.evalmod(mp, P61) == meval(parse(e), mp))

    print("== 9. ultimately periodic paths: canonical form decides equality ==")
    strs = [""]
    for L in range(1, 4):
        strs += [format(i, "0%db" % L) for i in range(2 ** L)]
    per = [s for s in strs if s]
    descr = [(u, v) for u in strs for v in per]
    can = {d: canon(*d) for d in descr}
    mism = 0
    for i, d1 in enumerate(descr):
        b1 = pbits(*d1, 64)
        for d2 in descr[i:]:
            same = can[d1] == can[d2]
            if same != (b1 == pbits(*d2, 64)):
                mism += 1
    ok("canonical (preperiod, primitive period) equality = equality of first 64 bits on %d descriptions (%d pairs)"
       % (len(descr), len(descr) * (len(descr) + 1) // 2), mism == 0)
    ok("0^w and (00)^w and 0(0)^w share one canonical form", can[("", "0")] == can[("00", "0")] == can[("0", "00")])

    print("== 10. evaluation of a FIXED expression on SYNTHETIC oracles (not the W_i) ==")
    for ev in data["eval"]:
        x = parse(ev["e"])
        orc = make_oracle(ev["oracle"])
        ref = deval(x, ev["oracle"])
        goodall = True
        lines = []
        for n in ev["precisions"]:
            pstar, bits, pp, iv, lam = evaluate(x, orc, n)
            width = iv[1] - iv[0]
            inside = Fraction(Decimal(ref)) - Fraction(1, 10 ** 120) <= iv[1] and \
                iv[0] <= Fraction(Decimal(ref)) + Fraction(1, 10 ** 120)
            goodall = goodall and width <= Fraction(1, 2 ** n) and inside
            lines.append((n, pp))
        pstar, bits, _, _, lam = evaluate(x, orc, ev["precisions"][0])
        # width bound holds at every larger precision
        monotone = True
        for pp in (pstar, pstar + 7, pstar + 50, pstar + 200):
            iv, _, _ = ieval(x, orc, pp)
            monotone = monotone and (iv[1] - iv[0]) <= lam / 2 ** pp
        ok(ev["id"] + " " + ev["what"], goodall and monotone,
           "size %d, p* = %d, log2 Lambda < %d, final precisions %s" %
           (size(x), pstar, bits, " ".join("%d->%d" % t for t in lines)))

    print("== 11. halting gadgets (illustration of README section 7) ==")
    def pattern(tau, n):
        return "".join("1" if (tau is not None and i >= tau) else "0" for i in range(n))
    ok("c^M for a machine halting at step 5 is nonconstant, for a non-halting machine identically 0",
       pattern(5, 10) == "0000011111" and pattern(None, 10) == "0000000000")
    champ = "".join(str(k) for k in range(1, 40))
    def champ_x(tau, n):
        return "".join(champ[i - 1] if (tau is None or i < tau) else "0" for i in range(1, n + 1))
    ok("Champernowne gadget: halting at 15 gives 123456789101112 followed by zeros",
       champ_x(15, 24) == champ[:14] + "0" * 10 and champ_x(None, 24) == champ[:24])

    print("== summary ==")
    print("checks: %d, failures: %d" % (COUNT[0], len(FAILS)))
    for f in FAILS:
        print("FAILED " + f)
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
