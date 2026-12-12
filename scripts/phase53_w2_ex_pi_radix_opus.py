#!/usr/bin/env python3
"""Phase 53 Wave II exchange lane W2-Ex-PiRad (Opus): exact verifier.

Couples W1-Pi (BBP rows, radix descent, two-digit-tail discrepancy) with
W1-W (rational-translate families, run-to-zero law, Weyl-Parseval-LeVeque).

Standard library only.  Exact int / Fraction arithmetic.  No floats, no true
division operator, no assert statements; an embedded AST audit enforces this.

Sections
  A0  AST audit of this file
  A1  static grid-window theorem (every 1/m grid hits a "good" cylinder)
  A2  translate automaton: exhaustive CSP over digit labelings
  A3  explicit rational / irrational / sparse counterexamples (direct Fraction)
  A4  Fourier (Phi_b) thresholds versus the combinatorial thresholds
  A5  pi: BBP-equivariance of translates, run-to-zero, window hits (finite)
  A6  radix descent versus direct pair constants
"""
import ast
import sys
from fractions import Fraction
from itertools import combinations, product

CHECKS = [0]
FAILS = []


def check(cond, label):
    CHECKS[0] += 1
    if not cond:
        FAILS.append(label)


def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def order(b, m):
    if m == 1:
        return 1
    t, v = 1, b % m
    while v != 1:
        v = v * b % m
        t += 1
    return t


def frac(y):
    return y - (y.numerator // y.denominator)


# ---------------------------------------------------------------- A0
ALLOWED_IMPORTS = {"ast", "sys", "fractions", "itertools"}


def audit_self():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    bad = []
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Div):
            bad.append("Div")
        if isinstance(node, ast.Assert):
            bad.append("Assert")
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            bad.append("float-literal")
        if isinstance(node, ast.Name) and node.id in ("float", "complex"):
            bad.append("float-name")
        if isinstance(node, ast.Import):
            for al in node.names:
                if al.name.split(".")[0] not in ALLOWED_IMPORTS:
                    bad.append("import " + al.name)
        if isinstance(node, ast.ImportFrom):
            if (node.module or "").split(".")[0] not in ALLOWED_IMPORTS:
                bad.append("from " + str(node.module))
    check(not bad, "A0 audit " + ",".join(bad))
    return nodes, bad


# ---------------------------------------------------------------- A1
def good_words(b, L, need):
    out = []
    for w in range(b ** L):
        ds, v = set(), w
        for _ in range(L):
            ds.add(v % b)
            v //= b
        out.append(len(ds) >= need)
    return out


def window_ok(b, m, L, good):
    """True iff every grid {u + j/m} (0<=j<m) contains a point whose first L
    base-b digits form a good word.  For u in [c/(b^L m), (c+1)/(b^L m)) the
    word of u + j/m is floor((c + b^L j)/m) mod b^L, so c < b^L suffices."""
    BL = b ** L
    for c in range(BL):
        hit = False
        for j in range(m):
            if good[((c + BL * j) // m) % BL]:
                hit = True
                break
        if not hit:
            return False
    return True


def min_window(b, m, need, Lmax, cache):
    for L in range(need, Lmax + 1):
        key = (b, L, need)
        if key not in cache:
            cache[key] = good_words(b, L, need)
        if window_ok(b, m, L, cache[key]):
            return L
    return None


def run_A1():
    cache = {}
    res = {}
    # (base, need, trivial bound b^need, exceptional set, Lmax)
    specs = [
        (4, 3, 64, {3, 5, 15}, 3),
        (4, 4, 256, {3, 5, 7, 9, 11, 15, 17, 21, 35, 63, 85}, 7),
        (3, 3, 27, {2, 4, 5, 8, 10, 13}, 4),
    ]
    for (b, need, triv, exc, Lmax) in specs:
        Ls = {}
        for m in range(2, triv):
            if gcd(m, b) != 1:
                continue
            L = min_window(b, m, need, Lmax, cache)
            if m in exc:
                check(L is None, "A1 exceptional m has a window %d %d %d" % (b, need, m))
            else:
                check(L is not None, "A1 window missing %d %d %d" % (b, need, m))
                Ls[m] = L
        # trivial range m >= b^need: the cylinder of the word 0 1 ... need-1
        w = 0
        for d in range(need):
            w = w * b + d
        cyl = (Fraction(w, b ** need), Fraction(w + 1, b ** need))
        check(cyl[1] - cyl[0] == Fraction(1, triv), "A1 cylinder length")
        check(len(set(range(need))) == need, "A1 cylinder word distinct")
        # spot-check beyond the trivial bound
        for m in range(triv, triv + 40):
            if gcd(m, b) == 1:
                check(min_window(b, m, need, need, cache) == need, "A1 trivial range %d" % m)
        res[(b, need)] = Ls
    return res


# ---------------------------------------------------------------- A2
class TranslateAutomaton:
    """States (t, c): t = n mod ord_m(b), c = floor(b m u_n) in Z/(bm).
    Translate k at time n sits at grid index j = b^n k mod m and its next
    base-b digit is floor(((c + b j) mod bm)/m)."""

    def __init__(self, b, m):
        self.b, self.m = b, m
        self.T = order(b, m)
        self.M = b * m
        self.V = self.M * self.T
        pw = [pow(b, t, m) for t in range(self.T)]
        self.D = []
        self.succ = []
        for t in range(self.T):
            for c in range(self.M):
                row = []
                for k in range(m):
                    j = pw[t] * k % m
                    row.append(((c + b * j) % self.M) // m)
                self.D.append(row)
                self.succ.append([((t + 1) % self.T) * self.M + (b * c + e) % self.M for e in range(b)])
        self.pred = [[] for _ in range(self.V)]
        for v in range(self.V):
            for w in self.succ[v]:
                self.pred[w].append(v)

    def core(self, alive_list):
        V = self.V
        al = bytearray(V)
        for v in alive_list:
            al[v] = 1
        outc = [0] * V
        inc = [0] * V
        for v in alive_list:
            for w in self.succ[v]:
                if al[w]:
                    outc[v] += 1
                    inc[w] += 1
        stack = [v for v in alive_list if outc[v] == 0 or inc[v] == 0]
        while stack:
            v = stack.pop()
            if not al[v]:
                continue
            al[v] = 0
            for w in self.succ[v]:
                if al[w]:
                    inc[w] -= 1
                    if inc[w] == 0:
                        stack.append(w)
            for u in self.pred[v]:
                if al[u]:
                    outc[u] -= 1
                    if outc[u] == 0:
                        stack.append(u)
        return [v for v in alive_list if al[v]], al

    def sccs(self, verts, al):
        index, low = {}, {}
        onst = set()
        st = []
        comps = []
        counter = [0]
        for s in verts:
            if s in index:
                continue
            index[s] = low[s] = counter[0]
            counter[0] += 1
            st.append(s)
            onst.add(s)
            work = [(s, 0)]
            while work:
                v, pi = work[-1]
                ws = [w for w in self.succ[v] if al[w]]
                if pi < len(ws):
                    work[-1] = (v, pi + 1)
                    w = ws[pi]
                    if w not in index:
                        index[w] = low[w] = counter[0]
                        counter[0] += 1
                        st.append(w)
                        onst.add(w)
                        work.append((w, 0))
                    elif w in onst:
                        if index[w] < low[v]:
                            low[v] = index[w]
                else:
                    work.pop()
                    if work:
                        p = work[-1][0]
                        if low[v] < low[p]:
                            low[p] = low[v]
                    if low[v] == index[v]:
                        comp = []
                        while True:
                            w = st.pop()
                            onst.discard(w)
                            comp.append(w)
                            if w == v:
                                break
                        comps.append(comp)
        return comps

    def reduce(self, alive_list, irr):
        verts, al = self.core(alive_list)
        if not irr or not verts:
            return verts
        keep = []
        for comp in self.sccs(verts, al):
            cs = set(comp)
            edges = sum(1 for v in comp for w in self.succ[v] if w in cs)
            if edges > len(comp):
                keep.extend(comp)
        return keep

    def solve(self, cap, irr):
        """Exhaustive search for labels (a cap-subset of digits per translate)
        whose allowed graph has a cycle (irr=False) or a non-simple strongly
        connected component (irr=True).  Branching only on translates that see
        more than cap digits in the reduced graph is complete, because enlarging
        a label only enlarges the allowed graph."""
        nodes = [0]
        m = self.m

        def rec(alive):
            nodes[0] += 1
            a = self.reduce(alive, irr)
            if not a:
                return None
            seen = [set() for _ in range(m)]
            for v in a:
                row = self.D[v]
                for k in range(m):
                    seen[k].add(row[k])
            bad = [k for k in range(m) if len(seen[k]) > cap]
            if not bad:
                return a
            k = bad[0]
            for lab in combinations(sorted(seen[k]), cap):
                ls = set(lab)
                r = rec([v for v in a if self.D[v][k] in ls])
                if r:
                    return r
            return None

        return rec(list(range(self.V))), nodes[0]

    def two_cycles(self, verts):
        """Two distinct cycles through one vertex of a non-simple SCC."""
        vs = set(verts)
        for v in verts:
            outs = [w for w in self.succ[v] if w in vs]
            if len(outs) >= 2:
                paths = []
                for w0 in outs[:2]:
                    prev = {w0: None}
                    queue = [w0]
                    qi = 0
                    while qi < len(queue) and v not in prev:
                        x = queue[qi]
                        qi += 1
                        for y in self.succ[x]:
                            if y in vs and y not in prev:
                                prev[y] = x
                                queue.append(y)
                    if v not in prev:
                        break
                    path = []
                    x = v
                    while x is not None:
                        path.append(x)
                        x = prev[x]
                    path.reverse()          # w0 ... v
                    paths.append([v] + path[:-1])
                if len(paths) == 2:
                    return v, paths
        return None, None

    def word(self, cyc):
        return [(v % self.M) // self.m for v in cyc]


def run_A2():
    out = {}
    # (b, cap, m, irr, expect_found)
    jobs = [
        (4, 2, 5, True, False), (4, 2, 7, False, False), (4, 2, 9, False, False),
        (4, 2, 11, False, False), (4, 2, 13, False, False),
        (4, 2, 3, True, True), (4, 2, 15, False, True),
        (4, 3, 7, True, False), (4, 3, 11, True, False), (4, 3, 17, True, False),
        (4, 3, 13, False, False),
        (4, 3, 15, True, True), (4, 3, 9, True, True),
        (3, 2, 4, True, False), (3, 2, 5, True, False), (3, 2, 13, True, False),
        (3, 2, 7, False, False), (3, 2, 2, True, True),
    ]
    for (b, cap, m, irr, expect) in jobs:
        A = TranslateAutomaton(b, m)
        r, nodes = A.solve(cap, irr)
        check((r is not None) == expect, "A2 %d %d %d %s" % (b, cap, m, irr))
        info = {"nodes": nodes, "V": A.V, "found": r is not None}
        if r is not None and irr:
            v, cyc = A.two_cycles(r)
            check(v is not None, "A2 two cycles %d %d %d" % (b, cap, m))
            if v is not None:
                info["t0"] = v // A.M
                info["words"] = [A.word(c) for c in cyc]
        out[(b, cap, m, irr)] = info
    return out


# ---------------------------------------------------------------- A3
def tail_digit_set(y, b):
    p, q = y.numerator, y.denominator
    seen = {}
    ds = []
    r = p
    while r not in seen:
        seen[r] = len(ds)
        r *= b
        ds.append(r // q)
        r %= q
    return set(ds[seen[r]:])


def family_ok(x, m, b, cap):
    return all(len(tail_digit_set(frac(x + Fraction(k, m)), b)) <= cap for k in range(m))


def digits_of(y, b, n):
    y = frac(y)
    out = []
    p, q = y.numerator, y.denominator
    for _ in range(n):
        p *= b
        out.append(p // q)
        p %= q
    return out


def run_A3(a2):
    # rational counterexamples (x, m, base, cap)
    rat = [
        (Fraction(0), 3, 4, 2), (Fraction(0), 5, 4, 2), (Fraction(0), 15, 4, 2),
        (Fraction(0), 63, 4, 3), (Fraction(0), 11, 4, 3), (Fraction(0), 35, 4, 3),
        (Fraction(0), 15, 4, 3), (Fraction(1, 51), 17, 4, 3), (Fraction(1, 255), 85, 4, 3),
        (Fraction(0), 8, 3, 2), (Fraction(0), 13, 3, 2), (Fraction(1, 10), 5, 3, 2),
        (Fraction(1, 20), 10, 3, 2),
    ]
    for (x, m, b, cap) in rat:
        check(family_ok(x, m, b, cap), "A3 rational witness %s %d %d" % (x, m, b))
    # divisor closure of the rational exceptional sets
    exc_pair4 = {3, 5, 15}
    exc_all4 = {3, 5, 7, 9, 11, 15, 17, 21, 35, 63, 85}
    exc_all3 = {2, 4, 5, 8, 10, 13}
    for S, top in ((exc_pair4, [15]), (exc_all4, [63, 11, 35, 15, 85]), (exc_all3, [8, 13, 10])):
        gen = set()
        for t in top:
            gen |= {d for d in range(2, t + 1) if t % d == 0}
        check(gen == S, "A3 divisor closure")
    # irrational families from two cycles: verify periodic concatenations
    for key in [(4, 2, 3, True), (4, 3, 15, True), (4, 3, 9, True), (3, 2, 2, True)]:
        info = a2[key]
        b, cap, m, _ = key
        w1, w2 = info["words"]
        t0 = info["t0"]
        okall = True
        for r in range(1, 4):
            for pat in product((0, 1), repeat=r):
                wd = []
                for p in pat:
                    wd += (w1, w2)[p]
                if all(d == b - 1 for d in wd):
                    continue
                val = 0
                for d in wd:
                    val = val * b + d
                x = Fraction(val, (b ** len(wd) - 1) * b ** t0)
                if not family_ok(x, m, b, cap):
                    okall = False
        check(okall and w1 != w2, "A3 irrational family %s" % (key,))
    # sparse perturbation: x0 + sum b^{-i!} keeps every translate's
    # off-label digits inside windows [i! - P, i!]
    sparse = [(Fraction(0), 5, 4, 2), (Fraction(0), 7, 4, 3), (Fraction(0), 13, 3, 2),
              (Fraction(0), 15, 4, 2), (Fraction(0), 11, 4, 3), (Fraction(1, 51), 17, 4, 3)]
    fact = [1, 2, 6, 24, 120, 720]
    NS = 740
    for (x0, m, b, cap) in sparse:
        sig = sum(Fraction(1, b ** n) for n in fact[1:])
        good = True
        for k in range(m):
            y0 = frac(x0 + Fraction(k, m))
            base = digits_of(y0, b, NS)
            pert = digits_of(y0 + sig, b, NS)
            per = 0
            ys = set()
            # period of y0 bounds every carry chain
            p, q = y0.numerator, y0.denominator
            seen = {}
            rr = p
            while rr not in seen:
                seen[rr] = len(seen)
                rr = rr * b % q
            per = len(seen) - seen[rr] + 1
            for pos in range(NS):
                if base[pos] != pert[pos]:
                    n = pos + 1
                    if not any(f - per - 1 <= n <= f for f in fact[1:]):
                        good = False
            ys = tail_digit_set(y0, b)
            check(len(ys) <= cap, "A3 sparse base label")
        check(good, "A3 sparse windows %d %d" % (m, b))
    return len(rat)


# ---------------------------------------------------------------- A4
def prime_factors(n):
    ps, d = [], 2
    while d * d <= n:
        if n % d == 0:
            ps.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        ps.append(n)
    return ps


def Phi(b, m):
    tot = Fraction(0)
    for d in range(1, m + 1):
        if m % d:
            continue
        w = Fraction(1, d * d)
        for q in prime_factors(m // d):
            w *= 1 - Fraction(1, q * q)
        tot += w * Fraction(1, order(b, m // d))
    return tot


def min_phi(b, thr, upto):
    for m in range(2, upto):
        if gcd(m, b) == 1 and Phi(b, m) < thr:
            return m
    return None


def run_A4():
    r = {}
    r["4third"] = min_phi(4, Fraction(1, 27), 400)
    r["4all"] = min_phi(4, Fraction(1, 64), 400)
    r["3all"] = min_phi(3, Fraction(1, 27), 400)
    r["16third"] = min_phi(16, Fraction(1, 27), 400)
    r["16desc"] = min_phi(16, Fraction(8, 3375), 2000)
    # cross-checks against W1-W
    check(Phi(2, 11) == Fraction(13, 121), "A4 Phi_2(11)")
    check(Phi(4, 131) == Fraction(265, 17161), "A4 Phi_4(131)")
    check(Phi(3, 29) == Fraction(31, 841), "A4 Phi_3(29)")
    check(Phi(16, 29) == Fraction(121, 841) and Phi(16, 29) > Fraction(1, 27), "A4 Phi_16(29) fails")
    check(Phi(4, 59) == Fraction(121, 3481) and Phi(16, 59) == Fraction(121, 3481), "A4 Phi(59)")
    check(Fraction(121, 3481) < Fraction(1, 27), "A4 59 works")
    # Astra G_Delta: two-digit tails force D^- >= 1/3 in every radix 4^h
    G = {dl: max(1 - Fraction(dl, 3), Fraction(dl, 6)) for dl in (1, 2, 3)}
    check(G == {1: Fraction(2, 3), 2: Fraction(1, 3), 3: Fraction(1, 2)}, "A4 G_Delta")
    check(min(G.values()) == Fraction(1, 3), "A4 min G")
    return r


# ---------------------------------------------------------------- A5
W4 = 600            # base-4 digits of pi certified


def pi_interval():
    S = 4 ** (W4 + 40)

    def atan_inv(x):
        tot, j, n = 0, 0, 0
        while True:
            t = S // (x ** (2 * j + 1) * (2 * j + 1))
            if t == 0:
                break
            tot += t if j % 2 == 0 else -t
            j += 1
            n += 1
        return tot, n + 1

    a5, n5 = atan_inv(5)
    a239, n239 = atan_inv(239)
    P = 16 * a5 - 4 * a239
    E = 16 * n5 + 4 * n239 + 20
    return P, E, S


def translate_digits(P, E, S, k, m, b, n):
    """Certified base-b digits of frac(pi + k/m) at positions 1..n."""
    lo = (P - E) * m + k * S
    hi = (P + E) * m + k * S
    den = S * m
    il, ih = lo // den, hi // den
    if il != ih:
        return None
    lo -= il * den
    hi -= ih * den
    out = []
    for i in range(1, n + 1):
        dl = (lo * b ** i // den) % b
        dh = (hi * b ** i // den) % b
        if dl != dh or (lo * b ** i // den) != (hi * b ** i // den):
            return out
        out.append(dl)
    return out


def bbp_a(j):
    return (Fraction(4, 8 * j + 1) - Fraction(2, 8 * j + 4)
            - Fraction(1, 8 * j + 5) - Fraction(1, 8 * j + 6))


def run_A5():
    P, E, S = pi_interval()
    stats = {}
    # base-4 digits of pi and its translates
    d4 = {}
    for m in (1, 3, 7, 13, 15):
        for k in range(m):
            ds = translate_digits(P, E, S, k, m, 4, W4)
            check(ds is not None and len(ds) == W4, "A5 certified digits %d/%d" % (k, m))
            d4[(k, m)] = ds
    pi4 = d4[(0, 1)]
    check(pi4[:8] == [0, 2, 1, 0, 0, 3, 3, 3], "A5 pi base-4 prefix")
    # hex digits from base-4 pairs
    def hexd(ds):
        return [4 * ds[2 * i] + ds[2 * i + 1] for i in range(len(ds) // 2)]
    pihex = hexd(pi4)
    check(pihex[:8] == [2, 4, 3, 15, 6, 10, 8, 8], "A5 pi hex prefix")
    # BBP rows: heads via modular residues, tails bracketed; translates by
    # the phase (16^n k mod m)/m reproduce the certified translate digits.
    A = [bbp_a(j) for j in range(0, 96 + 14)]
    width = Fraction(4, 15 * 16 ** 12)
    agree = 0
    for n in range(96):
        H = Fraction(0)
        for j in range(n + 1):
            e = n - j
            H += (Fraction(4 * pow(16, e, 8 * j + 1), 8 * j + 1)
                  - Fraction(2 * pow(16, e, 8 * j + 4), 8 * j + 4)
                  - Fraction(pow(16, e, 8 * j + 5), 8 * j + 5)
                  - Fraction(pow(16, e, 8 * j + 6), 8 * j + 6))
        H = frac(H)
        Tl = sum(A[j] * Fraction(1, 16 ** (j - n)) for j in range(n + 1, n + 13))
        for (m, ks) in ((1, [0]), (7, range(7)), (13, range(13)), (15, range(15))):
            for k in ks:
                ph = Fraction(pow(16, n, m) * k % m, m)
                zl = H + Tl + ph
                zh = zl + width
                hl = (zl * 16).numerator // (zl * 16).denominator
                hh = (zh * 16).numerator // (zh * 16).denominator
                if hl == hh:
                    dd = d4[(k, m)]
                    check(hl % 16 == 4 * dd[2 * n] + dd[2 * n + 1], "A5 BBP translate row %d %d/%d" % (n, k, m))
                    agree += 1
        check(pow(16, n, 15) == 1, "A5 constant phase 1/15")
    stats["bbp_rows"] = agree
    # run-to-zero, base 16 shift 1/15 and base 4 shift 1/3
    hx15 = hexd(d4[(1, 15)])
    q4 = d4[(1, 3)]
    nh = len(pihex) - 1
    worst16 = None
    for N in range(1, nh):
        R = sum(1 for n in range(N) if pihex[n] == 15 and pihex[n + 1] != 15)
        C = sum(1 for n in range(N + 1) if hx15[n] == 0)
        check(R <= C, "A5 run-to-zero base 16 N=%d" % N)
        if N == nh - 1:
            worst16 = (R, C)
    for N in range(1, W4 - 1):
        R = sum(1 for n in range(N) if pi4[n] == 3 and pi4[n + 1] != 3)
        C = sum(1 for n in range(N + 1) if q4[n] == 0)
        check(R <= C, "A5 run-to-zero base 4 N=%d" % N)
    R4 = sum(1 for n in range(W4 - 2) if pi4[n] == 3 and pi4[n + 1] != 3)
    C4 = sum(1 for n in range(W4 - 1) if q4[n] == 0)
    stats["rtz16"] = worst16
    stats["rtz4"] = (R4, C4)
    # window hits: m = 7, L = 3 (three distinct digits); m = 13, L = 6 (all four)
    for (m, L, need) in ((7, 3, 3), (13, 6, 4)):
        own = 0
        per_k = [0] * m
        for n in range(W4 - L):
            hits = [k for k in range(m) if len(set(d4[(k, m)][n:n + L])) >= need]
            check(len(hits) >= 1, "A5 window theorem row %d m=%d" % (n, m))
            if 0 in hits:
                own += 1
            for k in hits:
                per_k[k] += 1
        stats["win%d" % m] = (own, W4 - L, min(per_k))
    # pi^2 separation exponent: 2^(711/200) < 139/10 < 7 + 4 sqrt 3
    check(2 ** 711 * 10 ** 200 < 139 ** 200, "A5 2^(eta/2) < 139/10")
    check(69 * 69 < 48 * 100, "A5 4 sqrt3 > 69/10")
    return stats


# ---------------------------------------------------------------- A6
def disc_periodic(points):
    """Exact extreme discrepancy of the uniform measure on a finite multiset of
    rationals in [0,1) (equals D^- of the periodic orbit)."""
    n = len(points)
    pts = sorted(points)
    sup, inf = Fraction(0), Fraction(0)
    i = 0
    cnt = 0
    while i < n:
        p = pts[i]
        j = i
        while j < n and pts[j] == p:
            j += 1
        left = Fraction(cnt, n) - p
        cnt += j - i
        right = Fraction(cnt, n) - p
        if left < inf:
            inf = left
        if right > sup:
            sup = right
        i = j
    return sup - inf


def orbit(x, b):
    x = frac(x)
    pts, seen = [], set()
    while x not in seen:
        seen.add(x)
        pts.append(x)
        x = frac(b * x)
    return pts


def clipped(b, k, D):
    return sum((min(Fraction(1), b ** r * D) for r in range(k)), Fraction(0)) * Fraction(1, k)


def run_A6():
    out = {}
    for b in range(2, 11):
        # W1-W witness: pair constant b/(b+1) at x = 1/(b^2-1)
        x = Fraction(1, b * b - 1)
        check(disc_periodic(orbit(x, b)) == Fraction(b, b + 1), "A6 W1-W witness %d" % b)
        for k in range(2, 7):
            Dk = Fraction(b ** k, b ** k + 1)
            val = clipped(b, k, Dk)
            check(val == 1 - Fraction(1, k * (b ** k + 1)), "A6 clipped identity %d %d" % (b, k))
            check(val > Fraction(b, b + 1), "A6 descent loses %d %d" % (b, k))
            check(Fraction(b ** k - 1, k * (b - 1)) * Dk > 1, "A6 linear descent vacuous %d %d" % (b, k))
    # small-D regime: base 16 -> base 4 third-digit threshold
    thr = Fraction(2, 15)
    check(clipped(4, 2, thr) == Fraction(1, 3), "A6 clipped(2/15) = 1/3")
    check(Fraction(1, 3) == Fraction(5, 2) * thr, "A6 factor C_{4,2}")
    # same-pair witnesses (x, x + 1/(b^k+1)) evaluated in base b
    for (b, k) in ((2, 2), (2, 3), (3, 2), (4, 2)):
        xk = Fraction(1, b ** (2 * k) - 1)
        yk = Fraction(b ** k, b ** (2 * k) - 1)
        check(yk - xk == Fraction(1, b ** k + 1), "A6 same-pair shift")
        check(disc_periodic(orbit(xk, b ** k)) == Fraction(b ** k, b ** k + 1), "A6 base b^k value")
        out[("wit", b, k)] = (disc_periodic(orbit(xk, b)), disc_periodic(orbit(yk, b)))
    # exhaustive periodic search: sup over x = a/q of min of the two base-b
    # periodic discrepancies, for the shift 1/(b^k+1)
    for (b, k, P) in ((2, 2, 4), (2, 2, 8), (2, 2, 12), (3, 2, 4), (3, 2, 8), (4, 2, 4), (2, 3, 6), (2, 3, 12)):
        q = b ** P - 1
        s = Fraction(1, b ** k + 1)
        check((s * q).denominator == 1, "A6 shift in grid")
        best = Fraction(0)
        arg = None
        cacheD = {}
        for a in range(q):
            x = Fraction(a, q)
            vals = []
            for y in (x, frac(x + s)):
                key = y
                if key not in cacheD:
                    pts = orbit(y, b)
                    dval = disc_periodic(pts)
                    for z in pts:
                        cacheD[z] = dval
                vals.append(cacheD[key])
            v = min(vals)
            if v > best:
                best, arg = v, x
        out[("search", b, k, P)] = (best, arg)
    # closed form of the witness value and the exact crossing index k0(b):
    # w(b,k) = max_j [(j+1)/(2k) - (b^j - 1)/(b^(2k) - 1)], and w > b/(b+1)
    # for every k > b^2 (b+1) / (2 (b^2 - b - 1)) by the choice j = 2k - 2.
    k0s = {}
    for b in range(2, 11):
        bound = (b * b * (b + 1)) // (2 * (b * b - b - 1))
        kk = bound + 1
        check(Fraction(1, 2 * kk) + Fraction(1, b * b) < Fraction(1, b + 1), "A6 tail inequality %d" % b)
        k0 = None
        for k in range(1, bound + 2):
            Q = b ** (2 * k) - 1
            w = max(Fraction(j + 1, 2 * k) - Fraction(b ** j - 1, Q) for j in range(2 * k))
            if k >= 2:
                check(disc_periodic(orbit(Fraction(1, Q), b)) == w, "A6 witness formula %d %d" % (b, k))
            if w > Fraction(b, b + 1):
                if k0 is None:
                    k0 = k
            else:
                check(k0 is None, "A6 crossing monotone %d %d" % (b, k))
        check(k0 is not None and k0 >= 2, "A6 k0 exists %d" % b)
        k0s[b] = (k0, bound + 1)
    out[("k0",)] = k0s
    return out


# ---------------------------------------------------------------- main
def main():
    nodes, bad = audit_self()
    a1 = run_A1()
    a2 = run_A2()
    nrat = run_A3(a2)
    a4 = run_A4()
    a5 = run_A5()
    a6 = run_A6()
    print("W2-Ex-PiRad verifier (exact, zero-float)")
    print("A0 AST nodes=%d violations=%d" % (nodes, len(bad)))
    for (b, need), Ls in sorted(a1.items()):
        hist = {}
        for m, L in Ls.items():
            hist[L] = hist.get(L, 0) + 1
        small = sorted(Ls)[:6]
        print("A1 base %d need %d: windows for %d moduli, L-histogram %s, first %s" % (
            b, need, len(Ls), sorted(hist.items()), [(m, Ls[m]) for m in small]))
    for key in sorted(a2):
        info = a2[key]
        extra = ""
        if "words" in info:
            extra = " t0=%d words=%s|%s" % (info["t0"], "".join(map(str, info["words"][0])),
                                            "".join(map(str, info["words"][1])))
        print("A2 b=%d cap=%d m=%d %s V=%d nodes=%d found=%s%s" % (
            key[0], key[1], key[2], "irr" if key[3] else "all", info["V"], info["nodes"],
            info["found"], extra))
    print("A3 rational witnesses=%d (+irrational families, sparse perturbations)" % nrat)
    print("A4 min m Phi: 4third=%s 4all=%s 3all=%s 16third=%s 16descent=%s" % (
        a4["4third"], a4["4all"], a4["3all"], a4["16third"], a4["16desc"]))
    print("A5 BBP translate rows agreeing=%d rtz16(R,C)=%s rtz4(R,C)=%s" % (
        a5["bbp_rows"], a5["rtz16"], a5["rtz4"]))
    print("A5 windows m=7: pi-own=%d/%d min_k=%d; m=13: pi-own=%d/%d min_k=%d" % (
        a5["win7"] + a5["win13"]))
    for key in sorted(a6, key=str):
        v = a6[key]
        if key[0] == "k0":
            print("A6 k0(b) [exact, analytic from]: %s" % sorted(v.items()))
        elif key[0] == "wit":
            print("A6 witness b=%d k=%d base-b D=(%s, %s)" % (key[1], key[2], v[0], v[1]))
        else:
            print("A6 search b=%d k=%d P=%d sup-min=%s at x=%s" % (key[1], key[2], key[3], v[0], v[1]))
    print("checks=%d failures=%d" % (CHECKS[0], len(FAILS)))
    if FAILS:
        for f in FAILS[:20]:
            print("FAIL", f)
        sys.exit(1)


if __name__ == "__main__":
    main()
