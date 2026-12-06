#!/usr/bin/env python3
"""Phase 51 W1-B (Campaign II, Track B): Ostrowski / Zeckendorf automata on b^n.

Exact adapter.  Only int and fractions.Fraction are used (no inexact numerics at
runtime), the module contains no assertion statements, and the report printed on
stdout is byte-identical under `python -B` and `python -B -O`.

Systems.  a = 1: phi, Zeckendorf numeration, alpha' = phi - 1 = [0;1,1,1,...].
             a = 2: sqrt 2, Pell-Ostrowski numeration, alpha' = sqrt 2 - 1 = [0;2,2,...].
For N >= 1 with Ostrowski digits c_k (k >= i0; i0 = 1 for a = 1, i0 = 0 for a = 2)
    N alpha' = sum c_k p_k + Phi(N),   Phi(N) = sum c_k delta_k,
    delta_k = q_k alpha' - p_k = (-1)^k lambda^(k+1),   lambda = alpha'.
Phi(N) is the representative of N alpha' mod 1 in a fixed window of length 1.

Evidence labels are printed in the report: [Finite certificate] for every exact
computation here; [Paper proof] statements are those whose proofs are written in
notes/phase51/w1-b-ostrowski-automata-sonnet.md and merely *checked* here.
"""
from fractions import Fraction
from math import isqrt, gcd
import sys

FAILURES = []


def check(name, ok, detail=""):
    line = ("PASS " if ok else "FAIL ") + name
    if detail:
        line += " :: " + detail
    print(line)
    if not ok:
        FAILURES.append(name)


def lcm(a, b):
    return a * b // gcd(a, b)


# --------------------------------------------------------------------------
# exact arithmetic in Q(sqrt D)
# --------------------------------------------------------------------------
class QF:
    __slots__ = ("D", "x", "y")

    def __init__(self, D, x=0, y=0):
        self.D = D
        self.x = x if isinstance(x, Fraction) else Fraction(x)
        self.y = y if isinstance(y, Fraction) else Fraction(y)

    def _c(self, o):
        if isinstance(o, QF):
            return o
        return QF(self.D, o, 0)

    def __add__(self, o):
        o = self._c(o)
        return QF(self.D, self.x + o.x, self.y + o.y)

    __radd__ = __add__

    def __neg__(self):
        return QF(self.D, -self.x, -self.y)

    def __sub__(self, o):
        o = self._c(o)
        return QF(self.D, self.x - o.x, self.y - o.y)

    def __rsub__(self, o):
        return self._c(o) - self

    def __mul__(self, o):
        o = self._c(o)
        return QF(self.D, self.x * o.x + self.D * self.y * o.y, self.x * o.y + self.y * o.x)

    __rmul__ = __mul__

    def inv(self):
        n = self.x * self.x - self.D * self.y * self.y
        return QF(self.D, self.x / n, -self.y / n)

    def div(self, o):
        return self * self._c(o).inv()

    def sign(self):
        x, y = self.x, self.y
        sx = (x > 0) - (x < 0)
        sy = (y > 0) - (y < 0)
        if sy == 0:
            return sx
        if sx == 0:
            return sy
        if sx == sy:
            return sx
        d = x * x - self.D * y * y
        return sx if d > 0 else sy

    def __eq__(self, o):
        o = self._c(o)
        return self.x == o.x and self.y == o.y

    def __hash__(self):
        return hash((self.x, self.y))

    def __lt__(self, o):
        return (self - o).sign() < 0

    def __le__(self, o):
        return (self - o).sign() <= 0

    def __gt__(self, o):
        return (self - o).sign() > 0

    def __ge__(self, o):
        return (self - o).sign() >= 0

    def floor(self):
        s = isqrt(self.D * 10 ** 40)
        P, Q = self.y.numerator, self.y.denominator
        f = (self.x.numerator // self.x.denominator) + (P * s) // (Q * 10 ** 20)
        while (self - f).sign() < 0:
            f -= 1
        while (self - (f + 1)).sign() >= 0:
            f += 1
        return f

    def __repr__(self):
        return "(%s+%s*r%d)" % (self.x, self.y, self.D)


def pw(q, k):
    r = QF(q.D, 1, 0)
    for _ in range(k):
        r = r * q
    return r


def qmax(vals):
    m = vals[0]
    for v in vals[1:]:
        if v > m:
            m = v
    return m


def qmin(vals):
    m = vals[0]
    for v in vals[1:]:
        if v < m:
            m = v
    return m


# --------------------------------------------------------------------------
# Ostrowski systems
# --------------------------------------------------------------------------
class Sys:
    """SFT states: 0 = start (a = 2 only), 1 = previous digit zero, 2 = previous nonzero."""

    def __init__(self, name, a, D, lam):
        self.name = name
        self.a = a
        self.D = D
        self.lam = QF(D, Fraction(lam[0]), Fraction(lam[1]))
        self.mu = -self.lam
        self.i0 = 1 if a == 1 else 0
        self.start = 1 if a == 1 else 0
        self.states = [1, 2] if a == 1 else [0, 1, 2]
        self.disc = a * a + 4  # alpha' = (-a + sqrt(disc)) / 2

    def allowed(self, s):
        if s == 1:
            return list(range(0, self.a + 1))
        return list(range(0, self.a))

    def nxt(self, s, x):
        return 1 if x == 0 else 2

    def qk(self, k):
        if k < 0:
            return 0
        q0, q1 = 1, self.a
        if k == 0:
            return q0
        for _ in range(k - 1):
            q0, q1 = q1, self.a * q1 + q0
        return q1

    def pk(self, k):
        p0, p1 = 0, 1
        if k == 0:
            return p0
        for _ in range(k - 1):
            p0, p1 = p1, self.a * p1 + p0
        return p1

    def delta(self, k):
        d = pw(self.lam, k + 1)
        return d if k % 2 == 0 else -d


PHI = Sys("phi", 1, 5, (Fraction(-1, 2), Fraction(1, 2)))
SQ2 = Sys("sqrt2", 2, 2, (-1, 1))


def encode(sy, N):
    """Ostrowski digits c[0..top] (list indexed by k); empty list for N = 0."""
    if N == 0:
        return []
    a = sy.a
    q = [1, a]
    while q[-1] <= N:
        q.append(a * q[-1] + q[-2])
    top = len(q) - 2
    c = [0] * (top + 1)
    rem = N
    for k in range(top, -1, -1):
        c[k] = rem // q[k]
        rem -= c[k] * q[k]
    return c


def value(sy, c):
    return sum(c[k] * sy.qk(k) for k in range(len(c)))


def admissible(sy, c):
    a = sy.a
    for k in range(len(c)):
        x = c[k]
        if x < 0 or x > a:
            return False
        if k == 0 and x > a - 1:
            return False
        if k > 0 and x == a and c[k - 1] != 0:
            return False
        if sy.i0 == 1 and k == 0 and x != 0:
            return False
    return True


def msd_word(sy, N):
    c = encode(sy, N)
    if not c:
        return []
    return [c[k] for k in range(len(c) - 1, sy.i0 - 1, -1)]


def kmin(sy, c):
    for k in range(sy.i0, len(c)):
        if c[k] != 0:
            return k
    return None


def phi_exact(sy, c, deltas):
    s = QF(sy.D, 0, 0)
    for k in range(sy.i0, len(c)):
        if c[k]:
            s = s + deltas[k] * c[k]
    return s


def delta_table(sy, n):
    out = []
    pwr = QF(sy.D, 1, 0)
    for k in range(n):
        pwr = pwr * sy.lam
        out.append(pwr if k % 2 == 0 else -pwr)
    return out


def truth_floor(sy, M):
    """floor(M * alpha'), exact integers only."""
    r = isqrt(sy.disc * M * M)
    return (r - sy.a * M) // 2


def truth_A(sy, b, M):
    return truth_floor(sy, M) % b


def truth_B(sy, b, N):
    return truth_floor(sy, b * N) - b * truth_floor(sy, N)


def indep_digits(sy, b, count):
    """Digits 1..count after the point of phi / sqrt2 via isqrt of the scaled radicand."""
    fl = []
    bp = 1
    for m in range(count + 1):
        if sy.name == "phi":
            fl.append((bp + isqrt(5 * bp * bp)) // 2)
        else:
            fl.append(isqrt(2 * bp * bp))
        bp *= b
    return [fl[m] - b * fl[m - 1] for m in range(1, count + 1)]


# --------------------------------------------------------------------------
# Moore minimisation and run helpers
# --------------------------------------------------------------------------
def moore(trans, out, alpha):
    n = len(out)
    ids = {}
    cls = []
    for s in range(n):
        key = out[s]
        if key not in ids:
            ids[key] = len(ids)
        cls.append(ids[key])
    count = len(ids)
    while True:
        ids = {}
        ncls = []
        for s in range(n):
            sig = (cls[s],) + tuple(cls[trans[s][x]] for x in alpha)
            if sig not in ids:
                ids[sig] = len(ids)
            ncls.append(ids[sig])
        if len(ids) == count:
            cls = ncls
            break
        count = len(ids)
        cls = ncls
    rep = {}
    for s in range(n):
        if cls[s] not in rep:
            rep[cls[s]] = s
    mtrans = []
    mout = []
    for c in range(count):
        s = rep[c]
        mtrans.append([cls[trans[s][x]] for x in alpha])
        mout.append(out[s])
    return mtrans, mout, cls


class Mach:
    def __init__(self, trans, out, start, alpha):
        self.trans = trans
        self.out = out
        self.start = start
        self.alpha = alpha

    def run(self, word):
        s = self.start
        for x in word:
            s = self.trans[s][x]
        return self.out[s]

    def size(self):
        return len(self.out)

    def dead_count(self):
        return sum(1 for s in range(len(self.out)) if self.out[s] is None)


def sink_count(m):
    n = 0
    for s in range(len(m.out)):
        if m.out[s] is None and all(m.trans[s][x] == s for x in m.alpha):
            n += 1
    return n


def minimise(m):
    alpha = m.alpha
    mt, mo, cls = moore(m.trans, m.out, alpha)
    return Mach(mt, mo, cls[m.start], alpha)


def reverse_machine(m, cap=400000):
    """MSD-first machine for an LSD-first machine; states are output functions h : Q -> Out."""
    alpha = m.alpha
    h0 = tuple(m.out)
    idx = {h0: 0}
    states = [h0]
    trans = []
    i = 0
    while i < len(states):
        h = states[i]
        row = []
        for x in alpha:
            hn = tuple(h[m.trans[q][x]] for q in range(len(h)))
            if hn not in idx:
                if len(states) >= cap:
                    return None
                idx[hn] = len(states)
                states.append(hn)
            row.append(idx[hn])
        trans.append(row)
        i += 1
    out = [h[m.start] for h in states]
    return Mach(trans, out, 0, alpha)


# --------------------------------------------------------------------------
# Lemma certificates: extremes, gap-freeness, order lemma
# --------------------------------------------------------------------------
class Ext:
    pass


def solve_linear(A, rhs):
    n = len(A)
    M = [A[i][:] + [rhs[i]] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col].sign() != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv = M[col][col].inv()
        M[col] = [v * inv for v in M[col]]
        for r in range(n):
            if r != col and M[r][col].sign() != 0:
                f = M[r][col]
                M[r] = [M[r][j] - f * M[col][j] for j in range(n + 1)]
    return [M[i][n] for i in range(n)]


def compute_extremes(sy):
    mu = sy.mu
    S = sy.states
    zero = QF(sy.D, 0, 0)
    hi = {s: zero for s in S}
    lo = {s: zero for s in S}
    for _ in range(48):
        nh, nl = {}, {}
        for s in S:
            nh[s] = qmax([mu * lo[sy.nxt(s, x)] + x for x in sy.allowed(s)])
            nl[s] = qmin([mu * hi[sy.nxt(s, x)] + x for x in sy.allowed(s)])
        hi, lo = nh, nl
    xh, xl = {}, {}
    for s in S:
        best = None
        for x in sy.allowed(s):
            v = mu * lo[sy.nxt(s, x)] + x
            if best is None or v > best[0]:
                best = (v, x)
        xh[s] = best[1]
        best = None
        for x in sy.allowed(s):
            v = mu * hi[sy.nxt(s, x)] + x
            if best is None or v < best[0]:
                best = (v, x)
        xl[s] = best[1]
    n = len(S)
    ix = {s: i for i, s in enumerate(S)}
    z = QF(sy.D, 0, 0)
    one = QF(sy.D, 1, 0)
    A = [[z for _ in range(2 * n)] for _ in range(2 * n)]
    rhs = []
    for s in S:
        i = ix[s]
        A[i][i] = one
        A[i][n + ix[sy.nxt(s, xh[s])]] = A[i][n + ix[sy.nxt(s, xh[s])]] - mu
        rhs.append(QF(sy.D, xh[s], 0))
    for s in S:
        i = n + ix[s]
        A[i][i] = one
        A[i][ix[sy.nxt(s, xl[s])]] = A[i][ix[sy.nxt(s, xl[s])]] - mu
        rhs.append(QF(sy.D, xl[s], 0))
    sol = solve_linear(A, rhs)
    ext = Ext()
    ext.ok = sol is not None
    if not ext.ok:
        return ext
    ext.hi = {s: sol[ix[s]] for s in S}
    ext.lo = {s: sol[n + ix[s]] for s in S}
    ext.bellman = True
    for s in S:
        if ext.hi[s] != qmax([mu * ext.lo[sy.nxt(s, x)] + x for x in sy.allowed(s)]):
            ext.bellman = False
        if ext.lo[s] != qmin([mu * ext.hi[sy.nxt(s, x)] + x for x in sy.allowed(s)]):
            ext.bellman = False
    # gap-free covering of [lo_s, hi_s] by the images of the digit choices
    ext.gapfree = True
    for s in S:
        ivs = []
        for x in sy.allowed(s):
            s2 = sy.nxt(s, x)
            ivs.append((mu * ext.hi[s2] + x, mu * ext.lo[s2] + x))
        ivs = []
        for x in sy.allowed(s):
            s2 = sy.nxt(s, x)
            cur = (mu * ext.hi[s2] + x, mu * ext.lo[s2] + x)
            pos = len(ivs)
            for j in range(len(ivs)):
                if cur[0] < ivs[j][0]:
                    pos = j
                    break
            ivs.insert(pos, cur)
        if ivs[0][0] != ext.lo[s] or qmax([p[1] for p in ivs]) != ext.hi[s]:
            ext.gapfree = False
        reach = ivs[0][1]
        for j in range(1, len(ivs)):
            if ivs[j][0] > reach:
                ext.gapfree = False
            if ivs[j][1] > reach:
                reach = ivs[j][1]
    # order lemma: first difference x < y at state s gives u >= 0
    ext.order_ok = True
    ext.order_tight = 0
    for s in S:
        al = sy.allowed(s)
        for x in al:
            for y in al:
                if x < y:
                    u = QF(sy.D, y - x, 0) + mu * (ext.hi[sy.nxt(s, y)] - ext.lo[sy.nxt(s, x)])
                    if u.sign() < 0:
                        ext.order_ok = False
                    if u.sign() == 0:
                        ext.order_tight += 1
    # Phi window
    pm = pw(sy.mu, sy.i0 + 1)
    e1 = -(pm * ext.lo[sy.start])
    e2 = -(pm * ext.hi[sy.start])
    ext.phi_lo = e1 if e1 < e2 else e2
    ext.phi_hi = e2 if e1 < e2 else e1
    return ext


def expand(sy, ext, t0, s0, limit=4000):
    """Eventually periodic admissible expansion of normalised value t0 (smallest valid digit)."""
    mu = sy.mu
    seen = {}
    digs = []
    t = t0
    s = s0
    while True:
        key = (s, t.x, t.y)
        if key in seen:
            pre = seen[key]
            return pre, len(digs) - pre, digs
        if len(digs) >= limit:
            return None
        seen[key] = len(digs)
        chosen = None
        for x in sy.allowed(s):
            s2 = sy.nxt(s, x)
            tp = (t - x).div(mu)
            if ext.lo[s2] <= tp and tp <= ext.hi[s2]:
                chosen = (x, s2, tp)
                break
        if chosen is None:
            return None
        digs.append(chosen[0])
        s = chosen[1]
        t = chosen[2]


def periodic_value(sy, pre, per, digs):
    mu = sy.mu
    v = QF(sy.D, 0, 0)
    pwr = QF(sy.D, 1, 0)
    for j in range(pre):
        v = v + pwr * digs[j]
        pwr = pwr * mu
    w = QF(sy.D, 0, 0)
    p2 = QF(sy.D, 1, 0)
    for j in range(per):
        w = w + p2 * digs[pre + j]
        p2 = p2 * mu
    tail = (w * pwr).div(QF(sy.D, 1, 0) - p2)
    return v + tail


# --------------------------------------------------------------------------
# Automaton A: input Ost(M), output floor(M alpha') mod b   (digit n from M = b^(n+1))
# --------------------------------------------------------------------------
def build_A_lsd(sy, b):
    a = sy.a
    alpha = list(range(0, a + 1))
    p_i0 = sy.pk(sy.i0) % b
    p_im1 = (1 if sy.i0 == 0 else sy.pk(sy.i0 - 1)) % b
    init = (sy.start, p_i0, p_im1, sy.i0 % 2, 0, 0)
    DEAD = ("dead",)
    keys = [DEAD, init]
    idx = {DEAD: 0, init: 1}
    trans = [[0 for _ in alpha], None]
    i = 1
    while i < len(keys):
        s, p, pp, par, sm, kc = keys[i]
        row = []
        for x in alpha:
            if x not in sy.allowed(s):
                row.append(0)
                continue
            sm2 = (sm + x * p) % b
            kc2 = kc
            if kc == 0 and x != 0:
                kc2 = 1 if par == 0 else 2
            nk = (sy.nxt(s, x), (a * p + pp) % b, p, 1 - par, sm2, kc2)
            if nk not in idx:
                idx[nk] = len(keys)
                keys.append(nk)
                trans.append(None)
            row.append(idx[nk])
        trans[i] = row
        i += 1
    out = [None]
    for k in range(1, len(keys)):
        s, p, pp, par, sm, kc = keys[k]
        out.append((sm - (1 if kc == 2 else 0)) % b)
    return Mach(trans, out, 1, alpha)


# --------------------------------------------------------------------------
# Automaton B: input Ost(N), output  floor(b N alpha') - b floor(N alpha')
# --------------------------------------------------------------------------
def build_B_lsd(sy, b, ext):
    a = sy.a
    alpha = list(range(0, a + 1))
    i0 = sy.i0
    pm = pw(sy.mu, i0 + 1)
    j0 = (ext.phi_lo * b).floor()
    j1 = (ext.phi_hi * b).floor()
    thr = []
    for j in range(j0 + 1, j1 + 1):
        t0 = QF(sy.D, -Fraction(j, b), 0).div(pm)
        res = expand(sy, ext, t0, sy.start)
        if res is None:
            return None
        pre, per, digs = res
        okv = periodic_value(sy, pre, per, digs) == t0
        thr.append({"j": j, "pre": pre, "per": per, "digs": digs, "ok": okv})
    PRE = 0
    P = 2
    for th in thr:
        PRE = max(PRE, th["pre"])
        P = lcm(P, th["per"])

    def fold(f):
        return f if f < PRE + P else PRE + ((f - PRE) % P)

    def wdig(th, p):
        if p < len(th["digs"]):
            return th["digs"][p]
        return th["digs"][th["pre"] + ((p - th["pre"]) % th["per"])]

    m = len(thr)

    def outval(key):
        s, f, st = key
        cnt = 0
        for i in range(m):
            if st[i] == 2:
                cnt += 1
            elif st[i] == 0:
                dec = None
                for p in range(f, f + PRE + P + len(thr[i]["digs"]) + 2):
                    y = wdig(thr[i], p)
                    if y != 0:
                        # c digit 0 < y at index k: Phi(c) < r iff delta_k > 0 iff k even
                        dec = 1 if (i0 + p) % 2 == 0 else 2
                        break
                if dec is None or dec == 2:
                    cnt += 1
        return (j0 + cnt) % b

    DEAD = ("dead",)
    init = (sy.start, 0, tuple([0] * m))
    keys = [DEAD, init]
    idx = {DEAD: 0, init: 1}
    trans = [[0 for _ in alpha], None]
    i = 1
    while i < len(keys):
        s, f, st = keys[i]
        row = []
        for x in alpha:
            if x not in sy.allowed(s):
                row.append(0)
                continue
            nst = list(st)
            for t in range(m):
                if st[t] == 0:
                    y = wdig(thr[t], f)
                    if x != y:
                        even = (i0 + f) % 2 == 0
                        if x > y:
                            nst[t] = 2 if even else 1
                        else:
                            nst[t] = 1 if even else 2
            nf = fold(f + 1)
            if all(v != 0 for v in nst):
                nf = 0
            nk = (sy.nxt(s, x), nf, tuple(nst))
            if nk not in idx:
                idx[nk] = len(keys)
                keys.append(nk)
                trans.append(None)
            row.append(idx[nk])
        trans[i] = row
        i += 1
    out = [None]
    for k in range(1, len(keys)):
        out.append(outval(keys[k]))
    mach = Mach(trans, out, 1, alpha)
    mach.thr = thr
    mach.PRE = PRE
    mach.P = P
    mach.j0 = j0
    return mach


# --------------------------------------------------------------------------
# multiplication-by-b relation automaton (MSD-first, synchronous)
# --------------------------------------------------------------------------
def build_relation(sy, b, B):
    a = sy.a
    alpha = [(x, y) for x in range(a + 1) for y in range(a + 1)]
    q_i0 = sy.qk(sy.i0)
    q_im1 = sy.qk(sy.i0 - 1)
    start = (0, 0, 0, 0)
    idx = {start: 0}
    keys = [start]
    edges = []
    i = 0
    while i < len(keys):
        u, v, f1, f2 = keys[i]
        row = []
        for (x, y) in alpha:
            if (f1 and x != 0) or (f2 and y != 0):
                row.append(None)
                continue
            e = b * x - y
            u2 = a * u + v + e
            v2 = u
            if abs(u2) > B or abs(v2) > B:
                row.append(None)
                continue
            nk = (u2, v2, 1 if x == a else 0, 1 if y == a else 0)
            if nk not in idx:
                idx[nk] = len(keys)
                keys.append(nk)
            row.append(idx[nk])
        edges.append(row)
        i += 1

    def accepting(key):
        u, v, f1, f2 = key
        if u * q_i0 + v * q_im1 != 0:
            return False
        if a == 2 and (f1 or f2):
            return False
        return True

    acc = [accepting(k) for k in keys]
    # trim: co-reachable states
    n = len(keys)
    rev = [[] for _ in range(n)]
    for s in range(n):
        for t in edges[s]:
            if t is not None:
                rev[t].append(s)
    co = [False] * n
    stack = [s for s in range(n) if acc[s]]
    for s in stack:
        co[s] = True
    while stack:
        t = stack.pop()
        for s in rev[t]:
            if not co[s]:
                co[s] = True
                stack.append(s)
    live = [s for s in range(n) if co[s]]
    remap = {s: j + 1 for j, s in enumerate(live)}
    trans = [[0 for _ in alpha]]
    out = [0]
    for s in live:
        trans.append([remap[t] if (t is not None and co[t]) else 0 for t in edges[s]])
        out.append(1 if acc[s] else 0)
    mach = Mach(trans, out, remap.get(0, 0), list(range(len(alpha))))
    mach.pairs = alpha
    mach.maxnorm = max([max(abs(keys[s][0]), abs(keys[s][1])) for s in live]) if live else 0
    mach.live = len(live)
    return mach


def relation_accepts(rel, a, wx, wy):
    s = rel.start
    for x, y in zip(wx, wy):
        s = rel.trans[s][rel.pairs.index((x, y))]
    return rel.out[s] == 1


def padded_words(sy, c1, c2):
    L = max(len(c1), len(c2))
    w1 = [(c1[k] if k < len(c1) else 0) for k in range(L - 1, sy.i0 - 1, -1)]
    w2 = [(c2[k] if k < len(c2) else 0) for k in range(L - 1, sy.i0 - 1, -1)]
    return w1, w2


# --------------------------------------------------------------------------
# window theorem and window graphs
# --------------------------------------------------------------------------
def K0(sy, b):
    one = QF(sy.D, 1, 0)
    half = QF(sy.D, Fraction(1, 2), 0)
    K = 1
    while True:
        tail = (pw(sy.lam, sy.i0 + K + 1) * (sy.a * b)).div(one - sy.lam)
        if tail < half:
            return K
        K += 1


def window(sy, c, K):
    return tuple((c[k] if k < len(c) else 0) for k in range(sy.i0, sy.i0 + K))


def window_labels(sy, b, K, w, w2, dtab):
    s = QF(sy.D, 0, 0)
    for j in range(K):
        k = sy.i0 + j
        e = b * w[j] - w2[j]
        if e:
            s = s + dtab[k] * e
    J = (s + Fraction(1, 2)).floor()
    km = None
    for j in range(K):
        if w2[j] != 0:
            km = sy.i0 + j
            break
    if km is None:
        return J, frozenset([J % b, (J - 1) % b])
    return J, frozenset([(J - (1 if km % 2 == 1 else 0)) % b])


def tarjan_scc(n, adj):
    index = [None] * n
    low = [0] * n
    onst = [False] * n
    stack = []
    comps = []
    counter = 0
    for root in range(n):
        if index[root] is not None:
            continue
        work = [(root, 0)]
        index[root] = low[root] = counter
        counter += 1
        stack.append(root)
        onst[root] = True
        while work:
            v, pi = work[-1]
            if pi < len(adj[v]):
                work[-1] = (v, pi + 1)
                w = adj[v][pi]
                if index[w] is None:
                    index[w] = low[w] = counter
                    counter += 1
                    stack.append(w)
                    onst[w] = True
                    work.append((w, 0))
                elif onst[w]:
                    if index[w] < low[v]:
                        low[v] = index[w]
            else:
                work.pop()
                if work:
                    u = work[-1][0]
                    if low[v] < low[u]:
                        low[u] = low[v]
                if low[v] == index[v]:
                    comp = []
                    while True:
                        w = stack.pop()
                        onst[w] = False
                        comp.append(w)
                        if w == v:
                            break
                    comps.append(comp)
    return comps


def avoid_analysis(edges, forb1, forb2):
    """edges: dict (u, v) -> frozenset(labels). Nodes of the avoiding graph are (u, last label)."""
    nodes = {}
    nlist = []

    def node(key):
        if key not in nodes:
            nodes[key] = len(nlist)
            nlist.append(key)
        return nodes[key]

    out_edges = {}
    for (u, v), labs in sorted(edges.items()):
        out_edges.setdefault(u, []).append((v, sorted(labs)))
    allverts = sorted(set([u for (u, v) in edges.keys()] + [v for (u, v) in edges.keys()]))
    # restrict last labels to those that can occur
    present = sorted(set([l for labs in edges.values() for l in labs]))
    lastvals = [-1] + present
    for u in allverts:
        for last in lastvals:
            node((u, last))
    adj = [[] for _ in nlist]
    for u in allverts:
        for last in lastvals:
            i = nodes[(u, last)]
            for (v, labs) in out_edges.get(u, []):
                for l in labs:
                    if l in forb1:
                        continue
                    if (last, l) in forb2:
                        continue
                    adj[i].append(nodes[(v, l)])
    n = len(nlist)
    comps = tarjan_scc(n, adj)
    nontrivial = []
    for comp in comps:
        if len(comp) > 1:
            nontrivial.append(comp)
        else:
            v = comp[0]
            if v in adj[v]:
                nontrivial.append(comp)
    cnt = [1] * n
    totals = {}
    for step in range(1, 41):
        ncnt = [0] * n
        for i in range(n):
            tot = 0
            for j in adj[i]:
                tot += cnt[j]
            ncnt[i] = tot
        cnt = ncnt
        if step in (10, 20, 30, 39, 40):
            totals[step] = sum(cnt)
    ratio = (1000 * totals[40]) // totals[39] if totals[39] else 0
    # nontrivial SCC that is not just the fixed zero window
    return {
        "nodes": n,
        "arcs": sum(len(x) for x in adj),
        "scc_nontrivial": len(nontrivial),
        "scc_max": max([len(c) for c in nontrivial]) if nontrivial else 0,
        "walks10": totals[10],
        "walks20": totals[20],
        "walks40": totals[40],
        "ratio_milli": ratio,
    }


# --------------------------------------------------------------------------
# forcing prefixes
# --------------------------------------------------------------------------
def forcing_prefixes(sy, b, ext, Lmax):
    """Shortest LSD prefixes whose every admissible completion yields the same digit of automaton B."""
    i0 = sy.i0
    found = {}
    lens = {}
    listing = []
    open_count = 0
    stack = [((), sy.start, QF(sy.D, 0, 0))]
    while stack:
        pre, s, phip = stack.pop()
        L = len(pre)
        if L > 0:
            pm = pw(sy.mu, i0 + L + 1)
            e1 = phip - pm * ext.lo[s]
            e2 = phip - pm * ext.hi[s]
            lo_e = e1 if e1 < e2 else e2
            hi_e = e2 if e1 < e2 else e1
            f1 = (lo_e * b).floor()
            f2 = (hi_e * b).floor()
            if f1 == f2:
                d = f1 % b
                found[d] = found.get(d, 0) + 1
                lens[(d, L)] = lens.get((d, L), 0) + 1
                listing.append((d, L, "".join(str(x) for x in pre)))
                continue
        if L >= Lmax:
            open_count += 1
            continue
        for x in sy.allowed(s):
            k = i0 + L
            nphi = phip + sy.delta(k) * x
            stack.append((pre + (x,), sy.nxt(s, x), nphi))
    return found, lens, open_count, listing


# --------------------------------------------------------------------------
# main report
# --------------------------------------------------------------------------
def fib_like_lucas(sy, N, cdigits):
    """5 N^2 (phi) or 8 N^2 (sqrt2) from the Lucas / Pell-Lucas product formula."""
    if sy.name == "phi":
        L = [2, 1]
        for _ in range(2 * len(cdigits) + 6):
            L.append(L[-1] + L[-2])

        def Lm(n):
            return L[n] if n >= 0 else (L[-n] if (-n) % 2 == 0 else -L[-n])

        tot = 0
        for i, ci in enumerate(cdigits):
            if not ci:
                continue
            for j, cj in enumerate(cdigits):
                if not cj:
                    continue
                m, n = i + 1, j + 1
                term = Lm(m + n) - (1 if n % 2 == 0 else -1) * Lm(m - n)
                tot += ci * cj * term
        return tot, 5 * N * N
    Q = [2, 2]
    for _ in range(2 * len(cdigits) + 6):
        Q.append(2 * Q[-1] + Q[-2])

    def Qm(n):
        return Q[n] if n >= 0 else (Q[-n] if (-n) % 2 == 0 else -Q[-n])

    tot = 0
    # Pell numbers P_{k+1} = q_k, so subscripts are k+1
    for i, ci in enumerate(cdigits):
        if not ci:
            continue
        for j, cj in enumerate(cdigits):
            if not cj:
                continue
            m, n = i + 1, j + 1
            term = Qm(m + n) - (1 if n % 2 == 0 else -1) * Qm(m - n)
            tot += ci * cj * term
    return tot, 8 * N * N


def pisano(a, b):
    x0, x1 = 0, 1 % b
    k = 0
    while True:
        x0, x1 = x1, (a * x1 + x0) % b
        k += 1
        if x0 == 0 and x1 == 1 % b:
            return k


def order_mod(b, M):
    if gcd(b, M) != 1:
        return None
    x = b % M
    k = 1
    while x != 1 % M:
        x = (x * b) % M
        k += 1
    return k


def main():
    print("PHASE 51 W1-B  Ostrowski / Zeckendorf automata on b^n  (exact adapter)")
    print("Evidence labels: every line below is a [Finite certificate]; proofs are in the note.")
    cases = [(PHI, 2), (PHI, 3), (PHI, 4), (SQ2, 2), (SQ2, 3)]

    # ---- test vectors quoted in arXiv:2405.02727 (External input, used only as a cross-check)
    tv2 = "".join(str(d) for d in indep_digits(PHI, 2, 16))
    tv3 = "".join(str(d) for d in indep_digits(PHI, 3, 16))
    check("phi base-2 digits 1001111000110111 (BBS test vector)", tv2 == "1001111000110111", tv2)
    check("phi base-3 digits 1212001122021210 (BBS test vector)", tv3 == "1212001122021210", tv3)

    # ---- 0. numeration sanity ------------------------------------------------
    print("\n== 0. Ostrowski numeration sanity [Finite certificate]")
    for sy in (PHI, SQ2):
        ok_adm = True
        ok_val = True
        counts = {}
        for N in range(0, 5001):
            c = encode(sy, N)
            if not admissible(sy, c):
                ok_adm = False
            if value(sy, c) != N:
                ok_val = False
        check("encode admissible+value %s N<=5000" % sy.name, ok_adm and ok_val)
        # bijection onto admissible strings of length <= L : count equals q_L
        L = 9 if sy.a == 1 else 6

        def gen(sy, L):
            res = []

            def rec(k, prev, cur):
                if k == L:
                    res.append(list(cur))
                    return
                for x in range(sy.a + 1):
                    if k == 0 and (sy.i0 == 1 and x != 0):
                        continue
                    if k == 0 and x > sy.a - 1:
                        continue
                    if k > 0 and x == sy.a and prev != 0:
                        continue
                    cur.append(x)
                    rec(k + 1, x, cur)
                    cur.pop()

            rec(0, 0, [])
            return res

        strings = gen(sy, L)
        vals = sorted(value(sy, c) for c in strings)
        check("admissible strings of length %d biject onto [0,q_%d) for %s" % (L, L, sy.name),
              vals == list(range(sy.qk(L))), "count=%d" % len(strings))

    # ---- 1. lemma certificates ---------------------------------------------
    print("\n== 1. Order-lemma / extremes / gap-freeness certificates [Finite certificate]")
    EXT = {}
    for sy in (PHI, SQ2):
        ext = compute_extremes(sy)
        EXT[sy.name] = ext
        check("linear solve %s" % sy.name, ext.ok)
        check("Bellman fixed point (unique, contraction |mu|<1) %s" % sy.name, ext.bellman)
        check("gap-free digit-image covering %s" % sy.name, ext.gapfree)
        check("order lemma u>=0 for all first differences %s" % sy.name, ext.order_ok,
              "tight cases=%d" % ext.order_tight)
        print("   %s: Phi window = [%s , %s]  length = %s" % (
            sy.name, ext.phi_lo, ext.phi_hi, ext.phi_hi - ext.phi_lo))
        check("Phi window has length exactly 1 for %s" % sy.name, ext.phi_hi - ext.phi_lo == 1)
        for s in sy.states:
            print("   tail extremes state %d: lo=%s hi=%s" % (s, ext.lo[s], ext.hi[s]))

    # ---- 2. automaton A -----------------------------------------------------
    print("\n== 2. Automaton A: input Ost(M), output floor(M alpha') mod b [proved formula; sizes exact]")
    A_MSD = {}
    for sy, b in cases:
        lsd = build_A_lsd(sy, b)
        lsd_min = minimise(lsd)
        msd = reverse_machine(lsd_min)
        msd_min = minimise(msd)
        A_MSD[(sy.name, b)] = msd_min
        ok = True
        Nmax = 30000 if b <= 3 else 15000
        for N in range(0, Nmax):
            c = encode(sy, N)
            w = msd_word(sy, N)
            e = truth_A(sy, b, N)
            if msd_min.run(w) != e or msd_min.run([0, 0] + w) != e or lsd.run(list(reversed(w))) != e:
                ok = False
                break
        check("A(%s,b=%d) equals floor(N alpha') mod b for all N<%d (MSD, LSD, leading zeros)" % (
            sy.name, b, Nmax), ok)
        print("   A(%s,b=%d): LSD raw=%d LSD min=%d MSD raw=%d MSD min=%d (true sinks=%d, output-bottom states=%d, valid-output states=%d)" % (
            sy.name, b, lsd.size(), lsd_min.size(), msd.size(), msd_min.size(),
            sink_count(msd_min), msd_min.dead_count(), msd_min.size() - msd_min.dead_count()))
        # digit n = A(b^(n+1))
        nn = 600 if b <= 3 else 300
        ind = indep_digits(sy, b, nn + 2)
        ok2 = True
        for n in range(nn):
            w = msd_word(sy, b ** (n + 1))
            if msd_min.run(w) != ind[n]:
                ok2 = False
                break
        check("A(%s,b=%d) on Ost(b^(n+1)) matches isqrt digits of %s for n<%d" % (
            sy.name, b, sy.name, nn), ok2)

    # ---- 3. automaton B -----------------------------------------------------
    print("\n== 3. Automaton B (BBS convention): input Ost(b^n), output n-th base-b digit")
    B_MSD = {}
    B_INFO = {}
    for sy, b in cases:
        ext = EXT[sy.name]
        lsd = build_B_lsd(sy, b, ext)
        if lsd is None:
            check("threshold expansions exist %s b=%d" % (sy.name, b), False)
            continue
        okexp = all(th["ok"] for th in lsd.thr)
        check("threshold expansions evaluate exactly to j/b (%s,b=%d)" % (sy.name, b), okexp,
              "thresholds=%d" % len(lsd.thr))
        for th in lsd.thr:
            print("   threshold j/b=%d/%d: pre=%d per=%d digits(LSD)=%s" % (
                th["j"], b, th["pre"], th["per"], "".join(str(d) for d in th["digs"])))
        pis = pisano(sy.a, b)
        check("threshold expansion periods divide Pisano period %d of x'=%d x+x_prev mod %d (%s)" % (pis, sy.a, b, sy.name),
              all(pis % th["per"] == 0 for th in lsd.thr), "periods=%s" % [th["per"] for th in lsd.thr])
        lsd_min = minimise(lsd)
        msd = reverse_machine(lsd_min)
        if msd is None:
            check("reversal cap %s b=%d" % (sy.name, b), False)
            continue
        msd_min = minimise(msd)
        B_MSD[(sy.name, b)] = msd_min
        B_INFO[(sy.name, b)] = (lsd, lsd_min, msd, msd_min)
        Nmax = 30000 if b <= 3 else 15000
        ok = True
        for N in range(0, Nmax):
            w = msd_word(sy, N)
            e = truth_B(sy, b, N)
            if msd_min.run(w) != e or msd_min.run([0, 0] + w) != e or lsd.run(list(reversed(w))) != e:
                ok = False
                break
        check("B(%s,b=%d) equals floor(bN alpha')-b floor(N alpha') for all N<%d" % (sy.name, b, Nmax), ok)
        nn = 600 if b <= 3 else 300
        ind = indep_digits(sy, b, nn + 2)
        ok2 = True
        for n in range(nn):
            w = msd_word(sy, b ** n)
            if msd_min.run(w) != ind[n]:
                ok2 = False
                break
        check("B(%s,b=%d) on Ost(b^n) matches isqrt digits of %s for n<%d" % (sy.name, b, sy.name, nn), ok2)
        # B(N) = A(bN)
        okc = True
        for N in range(1, 12000):
            wN = msd_word(sy, N)
            wbN = msd_word(sy, b * N)
            if msd_min.run(wN) != A_MSD[(sy.name, b)].run(wbN):
                okc = False
                break
        check("B(N) = A(bN) for all 1<=N<12000 (%s,b=%d)" % (sy.name, b), okc)
        print("   B(%s,b=%d): LSD raw=%d LSD min=%d MSD raw=%d MSD min=%d (true sinks=%d, output-bottom states=%d, valid-output states=%d)  [thr PRE=%d P=%d]" % (
            sy.name, b, lsd.size(), lsd_min.size(), msd.size(), msd_min.size(),
            sink_count(msd_min), msd_min.dead_count(), msd_min.size() - msd_min.dead_count(), lsd.PRE, lsd.P))
        # orbit census: which MSD states / outputs are visited by Ost(b^n)
        visited = {}
        for n in range(nn):
            st = msd_min.start
            for x in msd_word(sy, b ** n):
                st = msd_min.trans[st][x]
            visited[st] = visited.get(st, 0) + 1
        hist = {}
        for n in range(nn):
            hist[ind[n]] = hist.get(ind[n], 0) + 1
        print("      orbit census n<%d: final states visited=%d of %d valid-output states; digit histogram=%s" % (
            nn, len(visited), msd_min.size() - msd_min.dead_count(), sorted(hist.items())))

    print("\n== 3b. Explicit minimal MSD-first DFAO B tables (state: out | next state on digit 0..a) [Finite certificate]")
    for key in [("phi", 2), ("sqrt2", 2)]:
        mm = B_MSD.get(key)
        if mm is None:
            continue
        print("   B(%s,b=%d) start=%d" % (key[0], key[1], mm.start))
        for st in range(mm.size()):
            print("      q%d: out=%s | %s" % (st, "bot" if mm.out[st] is None else str(mm.out[st]),
                                              " ".join("q%d" % t for t in mm.trans[st])))
    print("   first values kmin(Ost(b^n)) (index of lowest nonzero digit), n=0..39:")
    for sy, b in [(PHI, 2), (PHI, 3), (SQ2, 2), (SQ2, 3)]:
        print("      %s b=%d: %s" % (sy.name, b, [kmin(sy, encode(sy, b ** n)) for n in range(40)]))

    # ---- 4. multiplication relation ------------------------------------------
    print("\n== 4. Multiplication-by-b synchronous relation R_b [Finite certificate + paper-proof bound]")
    RELS = {}
    for sy, b in cases:
        rel = build_relation(sy, b, 8 * b + 12)
        rel2 = build_relation(sy, b, 16 * b + 24)
        rmin = minimise(rel)
        r2min = minimise(rel2)
        RELS[(sy.name, b)] = rel
        check("R_b box stabilisation %s b=%d (|u|,|v|<=B vs 2B)" % (sy.name, b),
              rmin.size() == r2min.size() and rel.live == rel2.live,
              "live=%d min=%d maxnorm=%d" % (rel.live, rmin.size(), rel.maxnorm))
        ok = True
        for N in range(1, 1500):
            c1 = encode(sy, N)
            c2 = encode(sy, b * N)
            w1, w2 = padded_words(sy, c1, c2)
            if not relation_accepts(rel, sy.a, w1, w2):
                ok = False
                break
        check("R_b accepts (Ost(N),Ost(bN)) for N<1500 (%s,b=%d)" % (sy.name, b), ok)
        # functionality: for small N exactly one same-length c' is accepted
        okf = True
        for N in range(1, 90):
            c1 = encode(sy, N)
            c2 = encode(sy, b * N)
            L = max(len(c1), len(c2))
            w1, _ = padded_words(sy, c1, c2)
            acc = 0
            # enumerate all admissible second tracks of length L
            stack = [((), 0, 0)]
            while stack:
                word, k, prev = stack.pop()
                if k == L - sy.i0:
                    if relation_accepts(rel, sy.a, w1, list(word)):
                        acc += 1
                    continue
                for x in range(sy.a + 1):
                    if prev == sy.a and x != 0:
                        continue
                    stack.append((word + (x,), k + 1, x))
            if acc != 1:
                okf = False
                break
        check("R_b functional on same-length tracks, N<90 (%s,b=%d)" % (sy.name, b), okf)
        print("   R_b(%s,b=%d): trimmed live states=%d, Moore-min incl. sink=%d" % (
            sy.name, b, rel.live, rmin.size()))

    # ---- 5. two-power window theorem -----------------------------------------
    print("\n== 5. Two-power window theorem  digit_n = (J_n - [kmin(b^(n+1)) odd]) mod b  [Paper proof; checked]")
    WIN = {}
    for sy, b in cases:
        K = K0(sy, b)
        WIN[(sy.name, b)] = K
        nmax = 160 if b <= 3 else 110
        dtab = delta_table(sy, int(nmax * 3) + 12 if sy.a == 1 else int(nmax * 2) + 12)
        ok_int = True
        ok_win = True
        ok_dig = True
        ind = indep_digits(sy, b, nmax + 2)
        for n in range(nmax):
            c1 = encode(sy, b ** n)
            c2 = encode(sy, b ** (n + 1))
            p1 = phi_exact(sy, c1, dtab)
            p2 = phi_exact(sy, c2, dtab)
            J = p1 * b - p2
            if J.y != 0 or J.x.denominator != 1:
                ok_int = False
                continue
            Jint = J.x.numerator
            w1 = window(sy, c1, K)
            w2 = window(sy, c2, K)
            Jw, labs = window_labels(sy, b, K, w1, w2, dtab)
            if Jw != Jint:
                ok_win = False
            if ind[n] not in labs:
                ok_dig = False
        check("J_n = b Phi_n - Phi_(n+1) is an exact integer (%s,b=%d,n<%d)" % (sy.name, b, nmax), ok_int)
        check("window rounding recovers J_n with K=%d (%s,b=%d)" % (K, sy.name, b), ok_win)
        check("window digit label contains the true digit (%s,b=%d)" % (sy.name, b), ok_dig)

    # ---- 6. Liouville window --------------------------------------------------
    print("\n== 6. Norm-form (Liouville) lower bound |Phi_n| (b^n sqrt(a^2+4) + 1) > 1 [Paper proof; checked]")
    for sy, b in cases:
        nmax = 80 if b <= 3 else 60
        dtab = delta_table(sy, int(nmax * 3) + 12 if sy.a == 1 else int(nmax * 2) + 12)
        s_rad = QF(5, 0, 1) if sy.a == 1 else QF(2, 0, 2)
        ok = True
        for n in range(nmax):
            c1 = encode(sy, b ** n)
            p = phi_exact(sy, c1, dtab)
            ap = p if p.sign() > 0 else -p
            if not ((ap * (s_rad * (b ** n) + 1)) - 1).sign() > 0:
                ok = False
        check("Liouville window (%s,b=%d,n<%d)" % (sy.name, b, nmax), ok)

    # ---- 7. window graphs and avoidance barrier -------------------------------
    print("\n== 7. Window graphs of the multiplication-by-b dynamics; digit-avoidance barrier [Finite certificate]")
    avoid_specs = [
        (PHI, 2, "pair 00", set(), {(0, 0)}),
        (PHI, 2, "pair 11", set(), {(1, 1)}),
        (PHI, 3, "digit 1", {1}, set()),
        (PHI, 4, "digit 0", {0}, set()),
        (SQ2, 2, "pair 00", set(), {(0, 0)}),
        (SQ2, 3, "digit 1", {1}, set()),
    ]
    graphs = {}
    for sy, b in cases:
        K = WIN[(sy.name, b)]
        nscan = 12000
        dtab = delta_table(sy, K + sy.i0 + 4)
        edges = {}
        res_edges = {}
        mods = [5, 8, 13, 21] if sy.a == 1 else [5, 12, 29]
        okl = True
        for N in range(1, nscan):
            c1 = encode(sy, N)
            c2 = encode(sy, b * N)
            w1 = window(sy, c1, K)
            w2 = window(sy, c2, K)
            J, labs = window_labels(sy, b, K, w1, w2, dtab)
            if truth_B(sy, b, N) not in labs:
                okl = False
            key = (w1, w2)
            edges[key] = labs
            for M in mods:
                res_edges[(M, (w1, N % M), (w2, (b * (N % M)) % M))] = labs
        check("window labels contain true digit for all N<%d (%s,b=%d)" % (nscan, sy.name, b), okl)
        graphs[(sy.name, b)] = (edges, res_edges, mods, K)
        print("   windows K=%d (%s,b=%d): realised pair-edges=%d" % (K, sy.name, b, len(edges)))
    for sy, b, label, f1, f2 in avoid_specs:
        edges, res_edges, mods, K = graphs[(sy.name, b)]
        r = avoid_analysis(edges, f1, f2)
        print("   AVOID %s b=%d %s: nodes=%d arcs=%d nontrivial SCC=%d (max %d) walks10=%d walks20=%d walks40=%d relaxation-multiplicity ratio40/39(milli)=%d [not an entropy]" % (
            sy.name, b, label, r["nodes"], r["arcs"], r["scc_nontrivial"], r["scc_max"],
            r["walks10"], r["walks20"], r["walks40"], r["ratio_milli"]))
        check("window-level avoidance survives (%s,b=%d,%s)" % (sy.name, b, label), r["scc_nontrivial"] > 0 and r["walks40"] > 0)
        for M in mods:
            sub = {}
            for key, labs in res_edges.items():
                if key[0] == M:
                    sub[(key[1], key[2])] = labs
            rr = avoid_analysis(sub, f1, f2)
            ok = rr["scc_nontrivial"] > 0 and rr["walks40"] > 0
            print("      x residues mod %d: nodes=%d nontrivial SCC=%d (max %d) walks40=%d ratio(milli)=%d" % (
                M, rr["nodes"], rr["scc_nontrivial"], rr["scc_max"], rr["walks40"], rr["ratio_milli"]))
            check("residue-product avoidance survives (%s,b=%d,%s,mod %d)" % (sy.name, b, label, M), ok)

    print("   residue classes of n: distinct K-windows of Ost(b^n) inside each class of n mod ord_M(b) (n<260) [finite measurement]")
    for sy, b in cases:
        K = WIN[(sy.name, b)]
        wins = []
        for n in range(260):
            wins.append(window(sy, encode(sy, b ** n), K))
        row = []
        okall = True
        for M in ([5, 13, 21] if sy.a == 1 else [29, 169]):
            o = order_mod(b, M)
            if o is None or o > 40:
                continue
            mins = None
            for r in range(o):
                cnt = len(set(wins[n] for n in range(r, 260, o)))
                mins = cnt if mins is None else min(mins, cnt)
            row.append((M, o, mins))
            if mins is not None and mins < 2:
                okall = False
        print("      %s b=%d K=%d (modulus, order, min distinct windows per class): %s" % (sy.name, b, K, row))
        check("window of Ost(b^n) is not a function of n mod ord (%s,b=%d) for tested moduli" % (sy.name, b), okall)

    # ---- 8. forcing prefixes -------------------------------------------------
    print("\n== 8. d-forcing low-end prefixes of Ost(N) for automaton B [Finite certificate]")
    for sy, b in cases:
        Lmax = 9 if sy.a == 1 else 6
        found, lens, op, listing = forcing_prefixes(sy, b, EXT[sy.name], Lmax)
        print("   %s b=%d depth<=%d: forcing prefixes by digit %s ; unforced at depth: %d" % (
            sy.name, b, Lmax, sorted(found.items()), op))
        kinds = sorted(lens.items())
        print("      (digit,length)->count: %s" % kinds)
        short = sorted([t for t in listing if t[1] <= 6])
        print("      forcing prefixes of length<=6 as (digit, length, LSD-first digits from index %d): %s" % (sy.i0, short))

    # ---- 9. global arithmetic: Lucas / Pell-Lucas product identity -----------
    print("\n== 9. Lucas / Pell-Lucas square convolution identity on b^n [Paper proof; checked]")
    for sy, b in cases:
        ok = True
        for n in range(0, 40):
            N = b ** n
            c = encode(sy, N)
            cd = c if sy.a == 2 else c
            lhs, rhs = fib_like_lucas(sy, N, cd)
            if lhs != rhs:
                ok = False
        check("%s: sum c_i c_j (L_{i+j}-(-1)^j L_{i-j}) = %s N^2 for N=%d^n, n<40" % (
            sy.name, 5 if sy.a == 1 else 8, b), ok)
    print("   multiplicative orders of b modulo q_K (periodicity of b^n mod q_K):")
    for sy, b in cases:
        row = []
        for K in range(3, 9):
            M = sy.qk(K)
            row.append((M, order_mod(b, M)))
        print("      %s b=%d: %s" % (sy.name, b, row))

    print("\n== SUMMARY")
    if FAILURES:
        print("FAILED CHECKS: %d" % len(FAILURES))
        for f in FAILURES:
            print("  - " + f)
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
