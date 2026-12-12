#!/usr/bin/env python3
"""Phase 46 wildcard (Sonnet #2, Track W): exact verification of the discrepancy-threshold atlas.

Companion to notes/phase46/w1-wildcard-sonnet.md.  Exact integers and fractions.Fraction only: no float
literals, no true division, no math import, no `assert` statement (an embedded AST audit enforces this).
Every check goes through require(...), a function that raises, so it stays active under `python -O`.

Everything is in base b (b = 2, 3, 4, 5 appear below) and checks finite instances of the lemmas and
reductions of the note:

  L1  the extremal-formula routine disc_int equals the quadratic rational reference exactly and the
      reference equals a brute-force grid supremum;
  L2  the 2*delta Lipschitz lemma (same-size matched multisets);
  LR  the replacement lemma  |D(P) - D(Q)| <= 2|P \\ Q| / |Q|  and the convexity bound;
  L3  base-b de Bruijn blocks: every r-word occurs q times, hence D <= 2 b^(-r);
  IS  the insertion-stability lemma  |D_N(x) - D_N'(beta)| <= 2 b^(-j) + 2 (B + 2 j tau) / q  on random
      insertions of bursts into random background sequences;
  BT  the background sequences beta_theta(b): the proof chain  1 - (sum over completed units of (b^r - 2))/N
      >= D_N  and  D_N >= deep-zero count/N - b^(-J)  at many N, with the decomposition counts exact;
  RU  the raising reduction  (zero bursts)  at its firing stages, in several bases/thresholds;
  RD  the lowering reduction (de Bruijn bursts) likewise, including theta = 1 (the kernel K_b);
  RS  the Sigma^0_2 reductions with beta_rho tails, in several bases;
  RL  b-adic rationals: both expansions have D_N -> 1 (real-line saturation; truncation of the alternative expansion);
  RI  the real-line image claim: the Sigma^0_2 maps never output an eventually (b-1) sequence, including the all-one
      input, whose output is 0^infinity (so the images are NOT contained in the set C0 of sequences with infinitely many
      nonzero digits, but their canonical real values reproduce them);
  AT  the atlas ledger: for every threshold of a grid (endpoints included) each set is empty, everything, a
      Pi^0_2 endpoint or complete, tested semantically on a grid of pairs (D+, D-), and complete only inside the
      range of a reduction.

The final count is the number of finite checks that were executed. They are not logically independent: several
(the atlas ledger, the enclosure of the alternative expansion) are bookkeeping, and none tests the topology or the
infinite alternative tail.

The S-digit truncation a_n / b^S of an orbit point y_n satisfies 0 <= y_n - a_n / b^S <= b^(-S).  Every
lemma is a statement about arbitrary multisets in [0,1], so it applies verbatim to the exact truncated
multiset (D_trunc), and chain inequalities are checked on D_trunc exactly.  Statements about the true
D_N use the enclosure [D_trunc - 2 b^(-S), D_trunc + 2 b^(-S)] (Lemma 1), with no relaxation.
"""
import ast
import sys
from fractions import Fraction

CHECKS = []


def require(cond, name):
    """Record a passed check; raise (also under python -O) when it fails."""
    if not cond:
        raise AssertionError("FAILED: " + name)
    CHECKS.append(name)


# --------------------------------------------------------------------------- self audit
def audit_tree(src):
    tree = ast.parse(src)
    allowed = {"ast", "sys", "fractions"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise SystemExit("float/complex literal found")
        if isinstance(node, ast.Div):
            raise SystemExit("true division found")
        if isinstance(node, ast.Assert):
            raise SystemExit("assert statement found (use require)")
        if isinstance(node, ast.Name) and node.id in ("float", "complex", "math", "random", "numpy"):
            raise SystemExit("forbidden name " + node.id)
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            if isinstance(node, ast.ImportFrom):
                names = [node.module]
            else:
                names = [a.name for a in node.names]
            for nm in names:
                if nm and nm.split(".")[0] not in allowed:
                    raise SystemExit("import outside the allowed set: " + nm)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            e = node.right
            if (isinstance(e, ast.UnaryOp) and isinstance(e.op, ast.USub)) or                     (isinstance(e, ast.Constant) and isinstance(e.value, int) and e.value < 0):
                raise SystemExit("negative literal exponent found")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "require":
            if node.args and isinstance(node.args[0], ast.Constant) and node.args[0].value is True:
                raise SystemExit("literal-true require found")
    return True


def audit_source():
    with open(__file__, encoding="utf-8") as fh:
        return audit_tree(fh.read())


def audit_selftest():
    """The audit must reject each forbidden construct (it is a test of the test)."""
    bad = ["x = 0.5", "x = 1 / 2", "assert True", "x = float(1)", "import math", "from random import randint",
           "x = 2 ** -1", "require(True, 'x')", "x = 1j"]
    for src in bad:
        rejected = False
        try:
            audit_tree(src)
        except SystemExit:
            rejected = True
        require(rejected, "audit rejects: " + src)
    require(audit_tree("from fractions import Fraction" + chr(10) + "x = Fraction(1, 2) + 3 // 2"), "audit accepts exact code")


# --------------------------------------------------------------------------- exact discrepancy
def disc_int(a, one):
    """Exact D of the multiset {a_i / one}, 0 <= a_i < one, as a Fraction (O(N log N))."""
    n = len(a)
    y = [0] + sorted(a) + [one]
    best = 0
    run = None
    for j in range(1, n + 1):
        cand = n * y[j] - j * one
        run = cand if run is None else max(run, cand)
        val = (j + 1) * one - n * y[j] + run
        if val > best:
            best = val
    runi = None
    for j in range(1, n + 2):
        i = j - 1
        cand = i * one - n * y[i]
        runi = cand if runi is None else max(runi, cand)
        val = n * y[j] - (j - 1) * one + runi
        if val > best:
            best = val
    return Fraction(best, n * one)


def disc_fraction(pts):
    """Quadratic rational reference for the extremal formula (small sets, points in [0,1])."""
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


def disc_brute(points, m):
    """Brute-force sup over half-open grid intervals of (1/(2m))Z for points in (1/m)Z; error <= 1/(2m)."""
    n = len(points)
    g = 2 * m
    best = Fraction(0)
    ps = [int(p * g) for p in points]
    for u in range(g + 1):
        for v in range(u + 1, g + 1):
            c = sum(1 for p in ps if u <= p < v)
            d = abs(Fraction(c, n) - Fraction(v - u, g))
            if d > best:
                best = d
    return best


class Lcg:
    def __init__(self, seed):
        self.x = seed

    def nxt(self, mod):
        self.x = (self.x * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return (self.x >> 33) % mod


def dec(fr, digits=4):
    """Decimal string of a non-negative Fraction, truncated (integers only)."""
    scaled = (fr.numerator * 10 ** digits) // fr.denominator
    s = str(scaled).rjust(digits + 1, "0")
    return s[:-digits] + "." + s[-digits:]


# --------------------------------------------------------------------------- orbit data
def trunc_depth(b):
    s = 1
    while b ** s < (1 << 40):
        s += 1
    return s


def orbit_ints(d, N, b, s):
    """a_n = integer of the first s digits of d[n:], n < N (d[i] is digit i+1)."""
    one = b ** s
    cur = 0
    for i in range(s):
        cur = cur * b + d[i]
    out = [cur]
    for n in range(1, N):
        cur = (cur * b) % one + d[n + s - 1]
        out.append(cur)
    return out


def d_trunc(d, N, b):
    s = trunc_depth(b)
    return disc_int(orbit_ints(d, N, b, s), b ** s)


def enclose(d, N, b):
    s = trunc_depth(b)
    dd = disc_int(orbit_ints(d, N, b, s), b ** s)
    err = Fraction(2, b ** s)
    return dd - err, dd + err


def zero_run_ahead(d):
    n = len(d)
    zr = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        zr[i] = zr[i + 1] + 1 if d[i] == 0 else 0
    return zr


def deep_zero_count(zr, N, J):
    """Number of n < N whose first J digits (d[n..n+J-1]) are all zero."""
    return sum(1 for n in range(N) if zr[n] >= J)


# --------------------------------------------------------------------------- base-b de Bruijn words
_DB = {}


def de_bruijn(b, r):
    """Cyclic base-b de Bruijn word of order r (list of b^r digits), standard FKM construction."""
    key = (b, r)
    if key in _DB:
        return _DB[key]
    a = [0] * (r + 1)
    seq = []

    def db(t, p):
        if t > r:
            if r % p == 0:
                seq.extend(a[1: p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, b):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    _DB[key] = seq
    return seq


def db_block(b, r, q):
    w = de_bruijn(b, r)
    return w * q + w[: r - 1]


# --------------------------------------------------------------------------- L1, L2, LR, L3
def check_L1():
    rng = Lcg(12345)
    for trial in range(60):
        m = 2 + rng.nxt(6)
        n = 1 + rng.nxt(6)
        pts = [Fraction(rng.nxt(m + 1), m) for _ in range(n)]
        df = disc_fraction(pts)
        db_ = disc_brute(pts, m)
        require(df >= db_, "L1 reference >= brute (trial %d)" % trial)
        require(df <= db_ + Fraction(1, 2 * m), "L1 reference <= brute + 1/(2m) (trial %d)" % trial)
    for trial in range(80):
        bb = 2 + rng.nxt(4)
        sd = 2 + rng.nxt(3)
        one = bb ** sd
        n = 1 + rng.nxt(9)
        a = [rng.nxt(one) for _ in range(n)]
        require(disc_int(a, one) == disc_fraction([Fraction(x, one) for x in a]),
                "L1 optimized routine == quadratic reference (trial %d, b=%d, s=%d, n=%d)" % (trial, bb, sd, n))


def check_L2_LR():
    rng = Lcg(777)
    for trial in range(150):
        bb = 2 + rng.nxt(4)
        s = 6 + rng.nxt(4)
        one = bb ** s
        n = 1 + rng.nxt(8)
        a = [rng.nxt(one) for _ in range(n)]
        du = rng.nxt(40)
        b2 = []
        for x in a:
            dx = rng.nxt(2 * du + 1) - du
            b2.append(min(max(x + dx, 0), one - 1))
        diff = abs(disc_int(a, one) - disc_int(b2, one))
        require(diff <= Fraction(2 * du, one), "L2 Lipschitz 2*delta (trial %d)" % trial)
    for trial in range(200):
        bb = 2 + rng.nxt(4)
        s = 6 + rng.nxt(3)
        one = bb ** s
        nq = 3 + rng.nxt(8)
        nr = rng.nxt(7)
        q = [rng.nxt(one) for _ in range(nq)]
        r = [rng.nxt(one) for _ in range(nr)]
        dq = disc_int(q, one)
        dp = disc_int(q + r, one)
        require(abs(dp - dq) <= Fraction(2 * nr, nq), "LR |D(P)-D(Q)| <= 2|R|/|Q| (trial %d)" % trial)
        require(dp <= Fraction(nq, nq + nr) * dq + Fraction(nr, nq + nr), "LR convexity D(P) <= (|Q| D(Q) + |R|)/|P| (trial %d)" % trial)
        if nr > 0:
            dr = disc_int(r, one)
            require(dp <= Fraction(nq, nq + nr) * dq + Fraction(nr, nq + nr) * dr,
                    "LR full convexity D(P) <= sum of weighted D (trial %d)" % trial)


def check_L3():
    rng = Lcg(2024)
    for (bb, rmax) in ((2, 11), (3, 6), (4, 5), (5, 4)):
        for r in range(1, rmax + 1):
            w = de_bruijn(bb, r)
            require(len(w) == bb ** r, "L3 length b=%d r=%d" % (bb, r))
            counts = {}
            for u in range(bb ** r):
                word = tuple(w[(u + i) % (bb ** r)] for i in range(r))
                counts[word] = counts.get(word, 0) + 1
            require(len(counts) == bb ** r and set(counts.values()) == {1}, "L3 every r-word once b=%d r=%d" % (bb, r))
    for (bb, rs) in ((2, (2, 3, 4, 5, 6)), (3, (2, 3, 4)), (4, (2, 3)), (5, (2,))):
        s = trunc_depth(bb)
        one = bb ** s
        for r in rs:
            for q in (1, 2, 3):
                blk = db_block(bb, r, q)
                # continuations: random digits, plus one fixed tail that is not eventually b-1
                cont = [rng.nxt(bb) for _ in range(s)]
                cont[-1] = 0
                digs = blk + cont
                a = orbit_ints(digs, q * bb ** r, bb, s)
                pref = {}
                for x in a:
                    key = x // (bb ** (s - r))
                    pref[key] = pref.get(key, 0) + 1
                require(len(pref) == bb ** r and set(pref.values()) == {q},
                        "L3 each level-%d cell holds exactly q=%d points (b=%d)" % (r, q, bb))
                require(disc_int(a, one) <= Fraction(2, bb ** r), "L3 D <= 2 b^(-r) (b=%d r=%d q=%d)" % (bb, r, q))
    # the all-(b-1) continuation breaks the half-open cell count, but the bound survives (Lemma 1 limit)
    bb, r = 3, 2
    w = de_bruijn(bb, r)
    blk = db_block(bb, r, 1)
    digs = blk + [bb - 1] * 40
    pts = []
    for u in range(bb ** r):
        v = Fraction(0)
        for i in range(40):
            v += Fraction(digs[u + i], bb ** (i + 1))
        v += Fraction(bb - 1, bb ** 40) * Fraction(1, bb - 1)   # the exact all-(b-1) tail beyond 40 digits
        pts.append(v)
    cells = [sum(1 for y in pts if Fraction(c, bb ** r) <= y < Fraction(c + 1, bb ** r)) for c in range(bb ** r)]
    require(cells != [1] * (bb ** r), "L3 all-(b-1) continuation: half-open cell counts are not one per cell %s" % cells)
    require(disc_fraction(pts) <= Fraction(2, bb ** r), "L3 all-(b-1) continuation: D <= 2 b^(-r) still holds")


# --------------------------------------------------------------------------- IS : insertion stability
def check_IS():
    rng = Lcg(31337)
    done = 0
    trial = 0
    while done < 120 and trial < 2000:
        trial += 1
        bb = 2 + rng.nxt(3)
        s = trunc_depth(bb) if bb == 2 else 14 if bb == 3 else 10     # smaller s is fine: lemma is for any multiset
        one = bb ** s
        j = 2 + rng.nxt(4)                                             # window length j <= s
        nbeta = 260
        beta = [rng.nxt(bb) for _ in range(nbeta)]
        k = 1 + rng.nxt(3)
        cuts = sorted(1 + rng.nxt(90) for _ in range(k))
        x = []
        flag = []
        prev = 0
        starts = []
        for cpos in cuts:
            x += beta[prev:cpos]
            flag += [True] * (cpos - prev)
            blen = 1 + rng.nxt(25)
            starts.append(len(x))
            x += [rng.nxt(bb) for _ in range(blen)]
            flag += [False] * blen
            prev = cpos
        x += beta[prev:]
        flag += [True] * (nbeta - prev)
        N = 50 + rng.nxt(80)
        nprime = sum(1 for n in range(N) if flag[n])
        if nprime + s + 5 > nbeta:
            continue
        q = sum(1 for n in range(N) if flag[n] and all(flag[n + i] for i in range(j)))
        tau = sum(1 for st in starts if st < N + j)
        require(q >= nprime - j * tau, "IS matched count q >= N' - j*tau, tau = #bursts starting before N+j (trial %d)" % trial)
        if q < 1:
            continue
        bcount = N - nprime
        dx = disc_int(orbit_ints(x, N, bb, s), one)
        dbeta = disc_int(orbit_ints(beta, nprime, bb, s), one)
        bound = Fraction(2, bb ** j) + Fraction(2 * (bcount + 2 * j * tau), q)
        require(abs(dx - dbeta) <= bound, "IS |D_N(x) - D_N'(beta)| <= 2 b^-j + 2(B+2 j tau)/q (trial %d, b=%d, j=%d)" % (trial, bb, j))
        done += 1
    require(done == 120, "IS completed 120 informative random trials")


# --------------------------------------------------------------------------- BT : background sequences
class Beta:
    """beta_theta(b): units U_k = 0^{a_k} w_{r_k} w_{r_k}[0..r_k-2], r_k = k+1, a_k = floor(rho b^{r_k}),
    rho = theta/(1-theta), repeated m_k = max(1, ceil(k L_{k-1}/ell_k)) times (theta < 1); for theta = 1
    the stages are 0^k 1."""

    def __init__(self, b, theta):
        self.b = b
        self.theta = Fraction(theta)
        self.d = []
        self.stages = []          # (startV, a, r, m, ell)  (theta < 1)

    def ensure(self, n):
        while len(self.d) < n:
            self._stage()

    def _stage(self):
        b = self.b
        k = len(self.stages) + 1
        start = len(self.d)
        if self.theta == 1:
            self.d += [0] * k + [1]
            self.stages.append((start, k, 0, 1, k + 1))
            return
        num, den = self.theta.numerator, self.theta.denominator
        r = k + 1
        a = (num * b ** r) // (den - num)
        w = de_bruijn(b, r)
        unit = [0] * a + w + w[: r - 1]
        ell = len(unit)
        m = max(1, -((-k * start) // ell))
        self.d += unit * m
        self.stages.append((start, a, r, m, ell))

    def chain(self, N, J):
        """(completed units, sum of b^r over them, sum of max(a-J,0) over them) for the prefix of length N."""
        self.ensure(N + 1)
        cnt = 0
        sw = 0
        sz = 0
        for (start, a, r, m, ell) in self.stages:
            if start >= N:
                break
            c = min(m, (N - start) // ell)
            cnt += c
            sw += c * b_pow(self.b, r)
            sz += c * max(a - J, 0)
        return cnt, sw, sz


def b_pow(b, r):
    return b ** r


def check_beta_chain(b, theta, Ns, J, tag):
    beta = Beta(b, theta)
    beta.ensure(max(Ns) + 80)
    zr = zero_run_ahead(beta.d)
    s = trunc_depth(b)
    a_all = orbit_ints(beta.d, max(Ns), b, s)
    one = b ** s
    out = []
    for N in Ns:
        dd = disc_int(a_all[:N], one)
        if theta < 1:
            cnt, sw, sz = beta.chain(N, J)
            upper = Fraction(2 * cnt + N - sw, N)
            require(dd <= upper, "BT %s N=%d: D_trunc <= (2 #units + N - sum b^r)/N (convexity chain)" % (tag, N))
            dz = deep_zero_count(zr, N, J)
            require(dz >= sz, "BT %s N=%d: deep-zero count >= sum over completed units of (a-J)" % (tag, N))
        else:
            dz = deep_zero_count(zr, N, J)
            upper = Fraction(1)
        require(dd >= Fraction(dz, N) - Fraction(1, b ** J), "BT %s N=%d: D_trunc >= deep-zero/N - b^-J (Lemma 2c)" % (tag, N))
        out.append((N, dd, upper, Fraction(dz, N) - Fraction(1, b ** J)))
    return out


def check_beta_params():
    """F1: 0 <= theta - a_k/ell_k <= r_k/ell_k;  F2: L_k >= (k+1) L_{k-1};  ell_k <= b^(k+1)/(1-theta) + k."""
    for (b, theta) in ((2, Fraction(1, 2)), (2, Fraction(1, 3)), (3, Fraction(1, 3)), (4, Fraction(3, 4)), (5, Fraction(0)),
                       (2, Fraction(99, 100)), (3, Fraction(1, 1000))):
        beta = Beta(b, theta)
        beta.ensure(200000)
        prevL = 0
        for k, (start, a, r, m, ell) in enumerate(beta.stages, start=1):
            require(start == prevL, "BP b=%d theta=%s k=%d: stage start bookkeeping" % (b, theta, k))
            ratio_gap = theta - Fraction(a, ell)
            require(0 <= ratio_gap <= Fraction(r, ell), "BP b=%d theta=%s k=%d: 0 <= theta - a/ell <= r/ell" % (b, theta, k))
            require(ell * (1 - theta) <= b ** (k + 1) + (k + 1) * (1 - theta) + 1, "BP b=%d theta=%s k=%d: ell <= b^(k+1)/(1-theta) + k + 1" % (b, theta, k))
            L = start + m * ell
            require(L >= (k + 1) * start or k == 1, "BP b=%d theta=%s k=%d: L_k >= (k+1) L_(k-1)" % (b, theta, k))
            require(ell >= b ** (k + 1), "BP b=%d theta=%s k=%d: ell >= b^(k+1)" % (b, theta, k))
            prevL = L


def check_beta():
    check_beta_params()
    summary = []
    for (b, theta, J) in ((2, Fraction(1, 2), 4), (2, Fraction(1, 3), 4), (3, Fraction(1, 3), 3), (4, Fraction(3, 4), 2),
                          (5, Fraction(0), 2)):
        tag = "b=%d theta=%s" % (b, theta)
        probe = Beta(b, theta)
        probe.ensure(60000)
        ends = []
        for (start, a, r, m, ell) in probe.stages:
            ends.append(start + m * ell)
        Ns = sorted(set([e for e in ends if 300 <= e <= 60000] + [e - 1 for e in ends if 300 <= e <= 60000] +
                        [(e * 7) // 5 for e in ends if 300 <= (e * 7) // 5 <= 60000]))
        res = check_beta_chain(b, theta, Ns, J, tag)
        summary.append((tag, res[-1]))
        N, dd, upper, lower = res[-1]
        require(lower <= dd <= upper, "BT %s: at N=%d the chain envelope brackets D_trunc: [%s, %s]" %
                (tag, N, dec(max(lower, Fraction(0))), dec(upper)))
    # theta = 1 background (0^k 1)
    res = check_beta_chain(2, Fraction(1), [300, 700, 2000, 6000, 20000, 60000], 4, "b=2 theta=1")
    summary.append(("b=2 theta=1", res[-1]))
    res = check_beta_chain(3, Fraction(1), [300, 2000, 20000], 3, "b=3 theta=1")
    return summary


# --------------------------------------------------------------------------- reductions: shared builder
def unpair(t):
    dgl = 2
    cnt = t
    while cnt > dgl - 1:
        cnt -= dgl - 1
        dgl += 1
    return cnt, dgl - cnt


def check_unpair():
    seen = set()
    for t in range(1, 2001):
        m, n = unpair(t)
        require(m >= 1 and n >= 1, "unpair range t=%d" % t)
        seen.add((m, n))
    require(len(seen) == 2000, "unpair injective on stages 1..2000 (finite instance)")
    need = {(m, g - m) for g in range(2, 40) for m in range(1, g)}
    require(need <= seen, "unpair hits every pair on the first 38 diagonals (finite instance)")


def ceil_div(a, c):
    return -((-a) // c)


def pick_r(b, P):
    r = 2
    while b ** (2 * (r + 1)) <= P:
        r += 1
    return r


def build_x(b, theta, kind, fire, T):
    """Stage construction of the Pi^0_3 reductions.  kind 'up' (zero bursts) or 'down' (de Bruijn bursts)."""
    beta = Beta(b, theta)
    d = []
    pos = 0
    info = {}
    Ls = [0]
    earlier_burst = 0
    firings = 0
    for t in range(1, T + 1):
        m, n = unpair(t)
        L = len(d)
        phi = t * (L + 1)
        beta.ensure(pos + phi)
        d += beta.d[pos: pos + phi]
        pos += phi
        P = len(d)
        burst = []
        if (m, n) in fire:
            if kind == "up":
                bt = ceil_div(P, (1 << (m + 1)) - 1)
                burst = [0] * bt
                r = q = 0
            else:
                r = pick_r(b, P)
                q = ceil_div(P, ((1 << (m + 1)) - 1) * b ** r)
                burst = db_block(b, r, q)
            firings += 1
            info[t] = dict(P=P, m=m, blen=len(burst), r=r, q=q, nbg=pos, earlier=earlier_burst, tau=firings)
            earlier_burst += len(burst)
        d += burst
        Ls.append(len(d))
    beta.ensure(pos + 140)
    d += beta.d[pos: pos + 140]
    return d, Ls, info, beta


def run_reduction(b, theta, kind, fire, T, J, label):
    d, Ls, info, beta = build_x(b, theta, kind, fire, T)
    s = trunc_depth(b)
    one = b ** s
    zr = zero_run_ahead(d)
    zrb = zero_run_ahead(beta.d)
    Nmax = max(v["P"] + v["blen"] for v in info.values())
    a_all = orbit_ints(d, Nmax, b, s)
    rows = []
    for t in range(1, T + 1):
        require(Ls[t] >= (t + 1) * Ls[t - 1] + t, "%s t=%d: L_t >= (t+1) L_(t-1) + t" % (label, t))
    for t, v in sorted(info.items()):
        P, m, blen = v["P"], v["m"], v["blen"]
        N = P + blen
        require(Ls[t] == N, "%s t=%d: stage end bookkeeping" % (label, t))
        require(blen * ((1 << (m + 1)) - 1) >= P if kind == "up" else v["q"] * b ** v["r"] * ((1 << (m + 1)) - 1) >= P,
                "%s t=%d: burst size >= P/(2^(m+1)-1)" % (label, t))
        dP = disc_int(a_all[:P], one)
        dN = disc_int(a_all[:N], one)
        # pre-burst insertion-stability instance against beta (j = J, tau' earlier bursts)
        nbg = v["nbg"]
        tau_prev = v["tau"]          # bursts starting before P + J include the burst of this stage
        dbeta = disc_int(orbit_ints(beta.d, nbg, b, s), one)
        qm = nbg - J * tau_prev
        if qm >= 1:
            bound = Fraction(2, b ** J) + Fraction(2 * (v["earlier"] + 2 * J * tau_prev), qm)
            require(abs(dP - dbeta) <= bound, "%s t=%d: IS instance |D_P(x) - D_N'(beta)| <= %s" % (label, t, dec(bound)))
        if kind == "up":
            cnt_x = deep_zero_count(zr, N, J)
            zb = deep_zero_count(zrb, nbg, J)
            lb_count = (blen - J) + zb - J * v["tau"]
            require(cnt_x >= lb_count, "%s t=%d: deep-zero count >= (b_t - J) + Z_beta - J tau" % (label, t))
            lb = Fraction(cnt_x, N) - Fraction(1, b ** J)
            require(dN >= lb, "%s t=%d: Lemma 2(c) at burst end, D_trunc >= %s" % (label, t, dec(max(lb, Fraction(0)))))
            chain = Fraction(lb_count, N) - Fraction(1, b ** J)
            require(dN >= chain, "%s t=%d: chain lower bound %s" % (label, t, dec(max(chain, Fraction(0)))))
            phi = Fraction(blen, N)
            require(phi >= Fraction(1, 1 << (m + 1)), "%s t=%d: burst fraction >= 2^-(m+1)" % (label, t))
            rows.append((t, m, N, dP, dN, chain, theta + phi * (1 - theta)))
        else:
            r, qq = v["r"], v["q"]
            blk = a_all[P: P + qq * b ** r]
            dblk = disc_int(blk, one)
            require(dblk <= Fraction(2, b ** r), "%s t=%d: burst block D <= 2 b^-r (r=%d, q=%d)" % (label, t, r, qq))
            upper = Fraction(P, N) * dP + Fraction(qq * b ** r, N) * Fraction(2, b ** r) + Fraction(r - 1, N)
            require(dN <= upper, "%s t=%d: convexity chain D_trunc <= %s" % (label, t, dec(upper)))
            frac = Fraction(qq * b ** r, N)
            require(frac >= Fraction(1, 1 << (m + 2)) or P < 16, "%s t=%d: block fraction >= 2^-(m+2)" % (label, t))
            rows.append((t, m, N, dP, dN, upper, theta * (1 - frac)))
    return rows


def check_reductions():
    fire = {(1, 3), (2, 2), (1, 4)}
    require([t for t in range(1, 8) if unpair(t) in fire] == [4, 5, 7], "firing pairs sit at stages 4, 5, 7")
    out = {}
    out["up 2 1/2"] = run_reduction(2, Fraction(1, 2), "up", fire, 7, 4, "RU b=2 theta=1/2")
    out["down 2 1/2"] = run_reduction(2, Fraction(1, 2), "down", fire, 7, 4, "RD b=2 theta=1/2")
    fire5 = {(1, 3), (2, 2)}
    out["up 3 1/3"] = run_reduction(3, Fraction(1, 3), "up", fire5, 5, 3, "RU b=3 theta=1/3")
    out["up 2 0"] = run_reduction(2, Fraction(0), "up", fire5, 5, 4, "RU b=2 theta=0 (normal numbers)")
    out["down 4 3/4"] = run_reduction(4, Fraction(3, 4), "down", fire5, 5, 3, "RD b=4 theta=3/4")
    out["down 3 1"] = run_reduction(3, Fraction(1), "down", fire5, 5, 3, "RD b=3 theta=1 (kernel K_3)")
    return out


# --------------------------------------------------------------------------- RS : Sigma^0_2 reductions
def build_sigma(b, rho, z, kind):
    """Stage k: z_k = 0 appends two digits of beta_rho; z_k = 1 appends a burst:
    kind 'zero': 0^{m_k}, m_k = k (L_{k-1} + 2);  kind 'db': de Bruijn block r = k, q = max(1, ceil(k L/b^k))."""
    beta = Beta(b, rho)
    d = []
    pos = 0
    Ls = [0]
    info = {}
    for k, zk in enumerate(z, start=1):
        L = len(d)
        if zk == 0:
            beta.ensure(pos + 2)
            d += beta.d[pos: pos + 2]
            pos += 2
        else:
            if kind == "zero":
                blk = [0] * (k * (L + 2))
                info[k] = (L, len(blk), 0, 0)
            else:
                q = max(1, ceil_div(k * L, b ** k))
                blk = db_block(b, k, q)
                info[k] = (L, len(blk), k, q)
            d += blk
        Ls.append(len(d))
    beta.ensure(pos + 140)
    d += beta.d[pos: pos + 140]
    return d, Ls, info, beta, pos


def check_sigma():
    for (b, rho, kind) in ((2, Fraction(1, 3), "zero"), (3, Fraction(1, 2), "zero"), (4, Fraction(2, 3), "zero"),
                           (2, Fraction(2, 3), "db"), (3, Fraction(3, 4), "db"), (5, Fraction(1, 2), "db")):
        s = trunc_depth(b)
        one = b ** s
        z = [0, 1, 0, 1, 1, 0, 1, 0] + [0] * 3 if kind == "db" else [0, 0, 1, 0, 1, 1, 0, 0]
        d, Ls, info, beta, pos = build_sigma(b, rho, z, kind)
        label = "RS b=%d rho=%s %s" % (b, rho, kind)
        a_all = orbit_ints(d, Ls[len(z)], b, s)
        for k, (L, blen, r, q) in sorted(info.items()):
            N = L + blen
            dN = disc_int(a_all[:N], one)
            if kind == "zero":
                require(L >= k, "%s k=%d: L_{k-1} >= k" % (label, k))
                if k >= 2:
                    bound = 1 - Fraction(2, k + 1) - Fraction(1, b ** k)
                    require(dN >= bound, "%s k=%d: D_trunc >= 1 - 2/(k+1) - b^-k (N=%d)" % (label, k, N))
            else:
                bound = Fraction(1, k + 1) + Fraction(2, b ** k)
                require(dN <= bound, "%s k=%d: D_trunc <= 1/(k+1) + 2 b^-k (N=%d, r=%d)" % (label, k, N, r))
                require(q * b ** r >= k * L, "%s k=%d: q b^r >= k L" % (label, k))
        # Fin side: all-zero z gives a tail of beta_rho after a finite prefix; replacement-lemma instance
        zf = [0, 1] + [0] * 400 if kind == "zero" else [1, 0] + [0] * 400
        d2, Ls2, info2, beta2, pos2 = build_sigma(b, rho, zf, kind)
        for N in (300, 600):
            a2 = orbit_ints(d2, N, b, s)
            dx = disc_int(a2, one)
            # x_n for n >= Ls2[2] are the orbit points of beta from offset pos2_off; compare with the beta prefix
            off = Ls2[2]
            tail_start = pos2 - (Ls2[len(zf)] - Ls2[2])      # beta index of the first tail digit
            nb = N - off
            require(nb > 0, "%s Fin side: N exceeds the prefix" % label)
            ab = orbit_ints(beta2.d, tail_start + nb, b, s)
            q_set = ab[tail_start: tail_start + nb]
            require(a2[off:N] == q_set, "%s Fin side: orbit points after the prefix are beta orbit points" % label)
            dq = disc_int(q_set, one)
            dfull = disc_int(ab, one)
            require(abs(dfull - dq) <= Fraction(2 * tail_start, nb), "%s Fin side: |D_{p+N}(beta) - D(tail points)| <= 2p/N" % label)
            require(abs(dx - dq) <= Fraction(2 * off, nb), "%s Fin side: prefix replaces <= off points, |D - D(tail)| <= 2 off/N" % label)


# --------------------------------------------------------------------------- RL : real line
def check_real_line():
    for b in (2, 3, 4):
        s = trunc_depth(b)
        one = b ** s
        for (e, kk) in ((3, 1), (4, 3), (5, 2)):
            kk = kk % (b ** e) or 1
            digs = []
            x = kk
            for i in range(e):
                digs.append((x // b ** (e - 1 - i)) % b)
            can = digs + [0] * 400
            # alternative expansion: decrement the last nonzero digit, then (b-1)^infinity
            alt_d = list(digs)
            i = e - 1
            while alt_d[i] == 0:
                i -= 1
            alt_d[i] -= 1
            alt = alt_d[: e] + [b - 1] * 400
            tail_ones = 400
            for N in (150, 300):
                lo, hi = enclose(can, N, b)
                require(lo >= Fraction(N - e, N) - Fraction(2, one), "RL b=%d x=%d/%d^%d canonical tail 0^inf: D_N >= (N-e)/N" % (b, kk, b, e))
                dd = d_trunc(alt, N, b)
                require(dd >= 1 - Fraction(1, one) - Fraction(e, N), "RL b=%d x=%d/%d^%d alternative tail (b-1)^inf: D_N >= 1 - e/N" % (b, kk, b, e))
                # The check above certifies the truncation of the alternative orbit to S digits, with the exact tail
                # (b-1)^infinity replaced by its S-digit truncation; it does not certify the infinite tail itself.
            del tail_ones


# --------------------------------------------------------------------------- RI : images of the Sigma^0_2 maps
def check_real_images():
    """The Sigma^0_2 reductions never output a sequence with an eventual (b-1)^infinity tail, so the canonical real
    value of the image reproduces the output.  The zero-burst map is NOT into C0: its all-one input gives 0^infinity."""
    for b in (2, 3, 4, 5):
        for kind in ("zero", "db"):
            rho = Fraction(1, 3) if kind == "zero" else Fraction(2, 3)
            for z in ([1] * 7 if kind == "zero" else [1] * 5, [0] + [1] * 6, [1, 0, 1, 0, 1, 0], [0, 0, 1, 1, 0, 1]):
                d, Ls, info, beta, pos = build_sigma(b, rho, z, kind)
                out = d[: Ls[len(z)]]           # the stage digits only: the artificial background suffix is dropped
                label = "RI b=%d %s z=%s" % (b, kind, "".join(str(x) for x in z))
                require(len(out) == Ls[len(z)], label + ": stage lengths add up")
                for k, (L, blen, r, q) in info.items():
                    block = out[L: L + blen]
                    require(len(block) == blen and 0 in block and b - 1 != 0,
                            label + ": the burst of stage %d contains a digit different from b-1" % k)
                if all(x == 1 for x in z) and kind == "zero":
                    require(all(x == 0 for x in out), label + ": the all-one input outputs only zeros (0^infinity)")
                    require(not any(x != 0 for x in out), label + ": so the image is not in C0")
                    # lengths follow L_k = (k+1) L_(k-1) + 2k: 2, 10, 46, 238, 1438, 10078, 80638
                    lengths = [0]
                    for k in range(1, len(z) + 1):
                        lengths.append((k + 1) * lengths[-1] + 2 * k)
                    require(lengths == Ls, label + ": L_k = (k+1) L_(k-1) + 2k")
                    require(disc_int([0] * 50, b ** trunc_depth(b)) == 1, label + ": 0^N has D_N = 1")
    d, Ls, info, beta, pos = build_sigma(2, Fraction(1, 3), [1] * 7, "zero")
    require(Ls[7] == 80638 and set(d[: Ls[7]]) == {0}, "RI seven-stage all-one input: 80638 zero digits")


# --------------------------------------------------------------------------- AT : atlas ledger
GRID = [Fraction(i, 4) for i in range(5)]
PAIRS = [(p, m) for p in GRID for m in GRID if m <= p]      # (D+, D-) with 0 <= D- <= D+ <= 1


def set_predicate(name, t):
    """The set as a predicate of the pair (D+, D-); the lim-exists set has no threshold."""
    return {
        "D+<t": lambda p, m: p < t,
        "D->t": lambda p, m: m > t,
        "D+>=t": lambda p, m: p >= t,
        "D-<=t": lambda p, m: m <= t,
        "D+<=t": lambda p, m: p <= t,
        "D->=t": lambda p, m: m >= t,
        "D+=t": lambda p, m: p == t,
        "D-=t": lambda p, m: m == t,
        "DN->t": lambda p, m: p == t and m == t,
        "lim": lambda p, m: p == m,
    }[name]


# (set, class when complete, reduction that proves hardness, closed/open range of t of that reduction)
RANGE = {
    "RS-zero": lambda t: 0 < t <= 1,       # tail rho = t/2 < t, burst gives D+ = 1
    "RS-db": lambda t: 0 <= t < 1,         # tail rho = (1+t)/2 > t, burst gives D- = 0
    "RU": lambda t: 0 <= t < 1,
    "RD": lambda t: 0 < t <= 1,
}
LEDGER = {
    "D+<t": ("Sigma02", ("RS-zero",)), "D->t": ("Sigma02", ("RS-db",)),
    "D+>=t": ("Pi02", ("RS-zero",)), "D-<=t": ("Pi02", ("RS-db",)),
    "D+<=t": ("Pi03", ("RU",)), "D->=t": ("Pi03", ("RD",)),
    "D+=t": ("Pi03", ("RU",)), "D-=t": ("Pi03", ("RD",)),
    "DN->t": ("Pi03", ("RU", "RD")),
}
# The Pi^0_2 endpoints: {D+ = 1} = {D+ >= 1} and {D- = 0} = {D- <= 0}.


def status(name, t):
    """Semantic status of a set at threshold t on the grid of pairs: 'empty', 'everything' or 'nontrivial'."""
    pred = set_predicate(name, t)
    hits = [pred(p, m) for (p, m) in PAIRS]
    if not any(hits):
        return "empty"
    if all(hits):
        return "everything"
    return "nontrivial"


def check_atlas():
    # Every set at every threshold of the grid, endpoints included, is empty, everything or nontrivial; it is claimed
    # complete only when it is nontrivial and some reduction whose range contains t proves it.
    for t in GRID:
        for name, (cls, reds) in LEDGER.items():
            st = status(name, t)
            proved = any(RANGE[r](t) for r in reds)
            if cls == "Pi03" and name in ("D+=t", "D-=t") and ((name == "D+=t" and t == 1) or (name == "D-=t" and t == 0)):
                # the equality at the extreme is the Pi02 set {D+ >= 1}, resp. {D- <= 0}, not a Pi03-complete set
                st2 = status("D+>=t" if name == "D+=t" else "D-<=t", t)
                require(st == st2 == "nontrivial", "AT %s at the extreme t=%s is the nontrivial Pi02 set" % (name, t))
                require(any(RANGE[r](t) for r in LEDGER["D+>=t" if name == "D+=t" else "D-<=t"][1]),
                        "AT %s at t=%s is Pi02-complete by an RS reduction" % (name, t))
                continue
            if proved:
                require(st == "nontrivial", "AT %s at t=%s: a complete set is nontrivial (status %s)" % (name, t, st))
            else:
                require(st in ("empty", "everything"), "AT %s at t=%s: outside every reduction range the set is trivial (%s)" % (name, t, st))
        # the convergence set is nontrivial for every t in [0, 1] and the existence set needs no threshold
        require(status("DN->t", t) == "nontrivial", "AT {D_N -> %s} is nontrivial" % t)
        require(RANGE["RU"](t) or RANGE["RD"](t), "AT {D_N -> %s} is covered by RU or RD" % t)
    require(status("lim", Fraction(0)) == "nontrivial" and RANGE["RU"](Fraction(1, 2)),
            "AT {lim D_N exists} uses RU at the threshold 1/2")
    # Sigma^0_2 tail thresholds strictly on the required side
    for t in GRID:
        if 0 < t <= 1:
            require(0 < t * Fraction(1, 2) < t, "AT {D+ < %s}: tail threshold rho = t/2 works" % t)
        if 0 <= t < 1:
            require(t < (1 + t) * Fraction(1, 2) < 1, "AT {D- > %s}: tail threshold rho = (1+t)/2 works" % t)


# --------------------------------------------------------------------------- main
def main():
    audit_source()
    audit_selftest()
    check_L1()
    check_L2_LR()
    check_L3()
    check_IS()
    check_unpair()
    summary = check_beta()
    reds = check_reductions()
    check_sigma()
    check_real_line()
    check_real_images()
    check_atlas()
    print("-- beta_theta(b) chain envelopes at the largest N (decimal truncation):")
    for tag, (N, dd, upper, lower) in summary:
        print("   %-18s N=%-6d D_trunc=%s  upper chain=%s  lower chain=%s" % (tag, N, dec(dd), dec(upper), dec(max(lower, Fraction(0)))))
    print("-- reductions at burst ends (t, row m, N, D_P(x), D_N(x), certified chain bound, idealised value):")
    for key, rows in reds.items():
        for (t, m, N, dP, dN, chain, pred) in rows:
            print("   %-12s t=%d m=%d N=%-7d D_P=%s D_N=%s chain=%s ideal=%s" %
                  (key, t, m, N, dec(dP), dec(dN), dec(max(chain, Fraction(0))), dec(pred)))
    print("phase46_wildcard_sonnet: %d finite checks passed, not logically independent (zero floats, no assert statements)" % len(CHECKS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
