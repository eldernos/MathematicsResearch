"""Phase 54 W2-Ex-Log: paired ln 2 representations versus carry automata, information and two clocks.

Exact replay for notes/phase54/w2-ex-log-carry-opus.md.  Standard library only; exact integers
and fractions; the embedded AST audit rejects inexact literals and constructors, true division,
infix powers and assertions.  Output is ASCII with LF line endings.
"""

import ast
import sys
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt
from pathlib import Path

OUT = []


def emit(line):
    OUT.append(line)


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


# ---------------------------------------------------------------- audit

ALLOWED_IMPORTS = {
    "fractions": {"Fraction"},
    "itertools": {"combinations", "product"},
    "math": {"gcd", "isqrt"},
    "pathlib": {"Path"},
}


def audit(source):
    for node in ast.walk(ast.parse(source)):
        require(not isinstance(node, (ast.Assert, ast.Div, ast.Pow)), "inexact syntax")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ in {"int", "str", "bool", "NoneType"}, "inexact literal")
        if isinstance(node, ast.Name):
            require(node.id not in {"float", "complex", "eval", "exec", "__import__", "compile"}, "unsafe name")
        if isinstance(node, ast.Attribute):
            require(node.attr not in {"float", "complex"}, "unsafe attribute")
        if isinstance(node, ast.Import):
            require(all(alias.name in {"ast", "sys"} for alias in node.names), "unsafe import")
        if isinstance(node, ast.ImportFrom):
            names = {alias.name for alias in node.names}
            require(node.level == 0 and names <= ALLOWED_IMPORTS.get(node.module, set()), "unsafe import")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "pow":
            if len(node.args) == 2:
                exp = node.args[1]
                if isinstance(exp, ast.UnaryOp) and isinstance(exp.op, ast.USub):
                    require(False, "inexact negative pow")
                if isinstance(exp, ast.Constant) and isinstance(exp.value, int) and exp.value < 0:
                    require(False, "inexact negative pow")


def audit_selftest():
    bad = ["y = 1.5", "y = 2j", "y = float(3)", "y = complex(1, 2)", "y = a / b", "a /= b",
           "assert y", "y = a ** b", "y = a ** -1", "y = pow(2, -1)", "import os", "from math import sqrt", "y = math.float"]
    rejected = 0
    for snippet in bad:
        try:
            audit(snippet)
        except ArithmeticError:
            rejected += 1
    require(rejected == len(bad), "audit self-test")
    audit("y = a // b\nz = pow(a, b)\nw = Fraction(1, 3)\nv = pow(a, -1, 7)")
    return rejected


# ---------------------------------------------------------------- integer helpers

def val(n, p):
    require(n != 0, "valuation of zero")
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def odd(n):
    return n >> val(n, 2)


def primes_upto(n):
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return [i for i in range(n + 1) if sieve[i]]


PRIMES = primes_upto(3000)


def floor(v):
    return v.numerator // v.denominator


def ceil(v):
    return -((-v.numerator) // v.denominator)


def fpart(v):
    return v - floor(v)


# ---------------------------------------------------------------- enclosures

PREC = 1600


def ln2_bounds():
    total = 0
    count = 0
    j = 1
    while pow(3, j) <= (1 << (PREC + 8)):
        total += (2 << PREC) // (j * pow(3, j))
        count += 1
        j += 2
    return Fraction(total, 1 << PREC), Fraction(total + count + 1, 1 << PREC)


def stoneham_bounds():
    s = Fraction(0)
    i = 1
    while pow(3, i) <= PREC:
        s += Fraction(1, pow(3, i) * pow(2, pow(3, i)))
        i += 1
    return s, s + Fraction(2, pow(2, pow(3, i)))


XLO, XHI = ln2_bounds()
SLO, SHI = stoneham_bounds()


def log_bounds(r, terms=60):
    """Rational enclosure of ln r for a rational r > 1 via 2 atanh((r-1)/(r+1))."""
    z = (r - 1) * Fraction(1, 1) * recip(Fraction(r + 1))
    z2 = z * z
    s = Fraction(0)
    zp = z
    for j in range(terms):
        s += zp * Fraction(1, 2 * j + 1)
        zp *= z2
    tail = zp * Fraction(1, 2 * terms + 1) * recip(1 - z2)
    return 2 * s, 2 * (s + tail)


def word16(lo, hi, k):
    a = fpart(lo * pow(2, k))
    b = a + (hi - lo) * pow(2, k)
    wl, wh = floor(16 * a), floor(16 * b)
    require(wl == wh and wl < 16, "word not certified")
    return wl


def digits_at(lo, hi, shift_bits, count, base_pow=4):
    a = fpart(lo * pow(2, shift_bits))
    b = a + (hi - lo) * pow(2, shift_bits)
    s = pow(base_pow, count)
    wl, wh = floor(s * a), floor(s * b)
    require(wl == wh and wl < s, "digits not certified")
    out = []
    for _ in range(count):
        out.append(wl % base_pow)
        wl //= base_pow
    return out[::-1]


def digits_base(lo, hi, base, count):
    """First `count` base-`base` fractional digits of every real in [lo, hi] (certified)."""
    a, b = fpart(lo), fpart(lo) + (hi - lo)
    s = pow(base, count)
    wl, wh = floor(s * a), floor(s * b)
    require(wl == wh and wl < s, "base digits not certified")
    out = []
    for _ in range(count):
        out.append(wl % base)
        wl //= base
    return out[::-1]


# ---------------------------------------------------------------- heads (replayed from W1-Log)

def ell(n, z):
    total = Fraction(0)
    zp = Fraction(1)
    for j in range(1, n + 1):
        zp *= z
        total += zp * Fraction(1 if j % 2 else -1, j)
    return total


def three_node(q):
    return -ell(q, Fraction(-1, 9)) - 2 * ell(q, Fraction(-2, 27)) + 4 * ell(q, Fraction(1, 9))


def legendre(n):
    lc = 1
    for j in range(1, n + 1):
        lc = lc * j // gcd(lc, j)
    h = 0
    num = 0
    den = 0
    b = 1
    for k in range(n + 1):
        if k:
            h += lc // k if k % 2 else -(lc // k)
            b = b * (n - k + 1) * (n + k) // (k * k)
        num += b * h
        den += b
    return Fraction(num, lc * den)


def window(q, p):
    lo = max((q + 1) // 2, (p + 1) // 2)
    hi = min((3 * q - 5) // 2, p - 1)
    return lo, hi


# ---------------------------------------------------------------- section 1: carry automata

def automaton(b, mults, alphs):
    """Product carry automaton for (x, c_1 x, ..., c_r x) in radix b with digit alphabets alphs."""
    S, Ts = alphs[0], alphs[1:]
    states = list(product(*[range(c) for c in mults]))
    adj = {s: [] for s in states}
    for s in states:
        for d in S:
            for es in product(*Ts):
                t = tuple(b * h + e - c * d for h, e, c in zip(s, es, mults))
                if all(0 <= x < c for x, c in zip(t, mults)):
                    adj[s].append((t, (d,) + tuple(es)))
    reach = {}
    for s in states:
        seen = {s}
        stack = [s]
        while stack:
            u = stack.pop()
            for v, _ in adj[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        reach[s] = seen
    return adj, reach


def branching_vertex(adj, reach):
    for s in adj:
        internal = [(v, lab) for v, lab in adj[s] if s in reach[v]]
        if len(internal) >= 2:
            return s, internal[:2]
    return None


def structure(adj, reach):
    """Height (max cyclic components on a path), max cycle length, max inter-component edges."""
    comp = {s: frozenset(v for v in reach[s] if s in reach[v]) for s in adj}
    cyclic = set()
    for s in adj:
        if any(s in reach[v] for v, _ in adj[s]):
            cyclic.add(comp[s])
    memo_h = {}
    memo_t = {}

    def height(C):
        if C not in memo_h:
            best = 0
            for s in C:
                for v, _ in adj[s]:
                    if comp[v] != C:
                        best = max(best, height(comp[v]))
            memo_h[C] = best + (1 if C in cyclic else 0)
        return memo_h[C]

    def trans(C):
        if C not in memo_t:
            best = 0
            for s in C:
                for v, _ in adj[s]:
                    if comp[v] != C:
                        best = max(best, 1 + trans(comp[v]))
            memo_t[C] = best
        return memo_t[C]
    h = max(height(comp[s]) for s in adj)
    cyc = max((len(C) for C in cyclic), default=0)
    t = max(trans(comp[s]) for s in adj)
    return h, cyc, t


def forced(b, mults, k):
    """True iff for every irrational x one of x, c_i x has >= k recurrent radix-b digits."""
    A = list(combinations(range(b), k - 1))
    for alphs in product(A, repeat=len(mults) + 1):
        adj, reach = automaton(b, mults, alphs)
        w = branching_vertex(adj, reach)
        if w is not None:
            return False, (alphs, w)
    return True, None


def digitset(n, b):
    s = {0}
    while n:
        s.add(n % b)
        n //= b
    return s


def sparse_block(b, mults, k, limit):
    """Least m with digits(m), digits(c m) (with padding zero) each of size <= k-1."""
    for m in range(1, limit):
        if len(digitset(m, b)) <= k - 1 and all(len(digitset(c * m, b)) <= k - 1 for c in mults):
            return m
    return None


def section_automata():
    # (a) base 4, three digits, pair (x, cx): replay of W1-Pi and structure constants
    for c in range(1, 9):
        ok, wit = forced(4, (c,), 3)
        require(not ok, "smaller multiplier branches")
    ok, _ = forced(4, (9,), 3)
    require(ok, "c = 9 forces a third quaternary digit")
    A = list(combinations(range(4), 2))
    hs = []
    cyc = 0
    tr = 0
    for alphs in product(A, repeat=2):
        h, cy, t = structure(*automaton(4, (9,), alphs))
        hs.append(h)
        cyc, tr = max(cyc, cy), max(tr, t)
    hist = {v: hs.count(v) for v in sorted(set(hs))}
    blocks = [(c, sparse_block(4, (c,), 3, 50)) for c in range(1, 9)]
    require(all(m is not None for _, m in blocks), "factorial witnesses c<9")
    emit("[1] base 4, k=3, pair (x,cx): least forcing multiplier 9 (c=1..8 branch); for c=9 over 36 alphabet pairs:"
         " height histogram %s, max cycle length %d, max inter-component edges %d; sparse-block witnesses (c,m): %s"
         % (hist, cyc, tr, blocks))
    STRUCT["4,9"] = (max(hs), cyc, tr)
    # (b) all four quaternary digits, and all three ternary digits, by a single multiplier
    no4 = [c for c in range(1, 201) if forced(4, (c,), 4)[0]]
    no3 = [c for c in range(1, 301) if forced(3, (c,), 3)[0]]
    require(no4 == [] and no3 == [], "no single multiplier forces all digits in the tested range")
    sb4 = [c for c in range(1, 201) if sparse_block(4, (c,), 4, 4096) is None]
    sb3 = [c for c in range(1, 301) if sparse_block(3, (c,), 3, 20000) is None]
    emit("[1] all four base-4 digits by a pair (x,cx): every c<=200 has a branching recurrent component (no forcing);"
         " sparse-block witnesses m<4096 exist for all c<=200 except %s" % sb4)
    emit("[1] all three base-3 digits by a pair (x,cx): every c<=300 branches (no forcing); sparse-block witnesses"
         " m<20000 missing for c in %s (branching alone certifies these)" % sb3)
    # (c) base-3 triples (x, c1 x, c2 x)
    work = []
    for c2 in range(2, 13):
        for c1 in range(1, c2):
            if forced(3, (c1, c2), 3)[0]:
                work.append((c1, c2))
    require(work[0] == (4, 7), "least base-3 triple")
    smaller = [(c1, c2) for c2 in range(2, 8) for c1 in range(1, c2) if c2 < 7 or c1 < 4]
    wit = [(pr, sparse_block(3, pr, 3, 2000)) for pr in smaller]
    require(all(m is not None for _, m in wit), "sparse witnesses for smaller triples")
    hs = []
    cyc = 0
    tr = 0
    A3 = list(combinations(range(3), 2))
    for alphs in product(A3, repeat=3):
        h, cy, t = structure(*automaton(3, (4, 7), alphs))
        hs.append(h)
        cyc, tr = max(cyc, cy), max(tr, t)
    STRUCT["3,4,7"] = (max(hs), cyc, tr)
    emit("[1] base 3, k=3, triple (x,c1 x,c2 x), c1<c2<=12: forcing pairs %s; least by (c2,c1) is (4,7);"
         " every smaller (c1,c2) has an explicit sparse-block witness (m): %s" %
         (work, " ".join("%d,%d:%d" % (pr[0], pr[1], m) for pr, m in wit)))
    emit("[1] (4,7) over 27 alphabet triples: height histogram %s, max cycle length %d, max inter-component edges %d"
         % ({v: hs.count(v) for v in sorted(set(hs))}, cyc, tr))
    # (d) base 4, all four digits by a triple: test small pairs
    t4 = [(c1, c2) for c2 in range(2, 13) for c1 in range(1, c2) if forced(4, (c1, c2), 4)[0]]
    emit("[1] base 4, k=4, triples with c1<c2<=12 forcing all four digits: %s" % t4)
    require(t4 == [], "no small base-4 triple forces four digits")


STRUCT = {}


# ---------------------------------------------------------------- section 2: quantitative constants

def recip(v):
    return Fraction(v.denominator, v.numerator)


def section_quantitative():
    eta_l = Fraction(358, 100)
    eta_p = Fraction(711, 100)
    require(Fraction(357455391, 100000000) < eta_l, "Marcovecchio bound below eta")
    lnl, lnp, ln2 = log_bounds(eta_l), log_bounds(eta_p), log_bounds(Fraction(2))
    rows = []
    for name, (lo, hi) in (("ln2 eta=358/100", lnl), ("pi eta=711/100", lnp), ("quadratic eta=2", ln2)):
        c_lo, c_hi = Fraction(1, 4) * recip(hi), Fraction(1, 4) * recip(lo)
        require(c_lo <= c_hi and c_hi - c_lo < Fraction(1, pow(10, 12)), "log enclosure")
        rows.append("%s: sum coeff 1/(4 ln eta) in [%d, %d]e-9, max coeff 1/(8 ln eta) >= %de-9"
                    % (name, floor(c_lo * pow(10, 9)), ceil(c_hi * pow(10, 9)), floor(c_lo * pow(10, 9) * Fraction(1, 2))))
    rat_lo, rat_hi = lnp[0] * recip(lnl[1]), lnp[1] * recip(lnl[0])
    require(Fraction(153, 100) < rat_lo and rat_hi < Fraction(154, 100), "ratio of coefficients")
    for r in rows:
        emit("[2] base 4 (x,9x): H3(N;x)+H3(N;9x) >= (1/(4 ln eta)) log N - O(1); " + r)
    emit("[2] coefficient ratio ln(711/100)/ln(358/100) lies in (153/100, 154/100)")
    tri = Fraction(1, 2) * recip(lnl[1])
    emit("[2] base 3 (x,4x,7x), eta=358/100: Hmin(N;x)+Hmin(N;4x)+Hmin(N;7x) >= (1/(2 ln eta)) log N - O(1),"
         " coefficient >= %de-9; max >= %de-9" % (floor(tri * pow(10, 9)), floor(tri * pow(10, 9) * Fraction(1, 3))))
    h4, c4, t4 = STRUCT["4,9"]
    h3, c3, t3 = STRUCT["3,4,7"]
    require(h4 == 2 and h3 == 2 and c4 <= 9 and c3 <= 28, "heights used in the growth argument")
    emit("[2] growth constants: (x,9x) height %d, period <= %d, transient edges <= %d; (x,4x,7x) height %d,"
         " period <= %d, transient edges <= %d" % (h4, c4, t4, h3, c3, t3))


# ---------------------------------------------------------------- section 3: finite digit measurements

def section_measure():
    N = 760
    # base 4 digits of ln 2 and 9 ln 2: base-4 digits are pairs of bits
    dx = digits_at(XLO, XHI, 0, N)
    d9 = digits_at(9 * XLO, 9 * XHI, 0, N)
    cx = [dx.count(i) for i in range(4)]
    c9 = [d9.count(i) for i in range(4)]
    h3x = sorted(cx)[1]
    h39 = sorted(c9)[1]
    emit("[3] finite measurement N=%d base-4 digits: counts ln2 %s, 9ln2 %s; third-largest counts %d, %d"
         % (N, cx, c9, h3x, h39))
    M = 900
    t0 = digits_base(XLO, XHI, 3, M)
    t4 = digits_base(4 * XLO, 4 * XHI, 3, M)
    t7 = digits_base(7 * XLO, 7 * XHI, 3, M)
    emit("[3] finite measurement M=%d base-3 digits: counts ln2 %s, 4ln2 %s, 7ln2 %s"
         % (M, [t0.count(i) for i in range(3)], [t4.count(i) for i in range(3)], [t7.count(i) for i in range(3)]))


# ---------------------------------------------------------------- section 4: joint window words

def joint_words(D, S, T):
    """Number of base-4 words of length D readable on a window of y while 9y's window lies in T."""
    start = frozenset(range(9))
    layer = {start: 1}
    for _ in range(D):
        nxt = {}
        for sub, cnt in layer.items():
            for d in S:
                tgt = set()
                for h in sub:
                    for e in T:
                        h2 = 4 * h + e - 9 * d
                        if 0 <= h2 < 9:
                            tgt.add(h2)
                if tgt:
                    key = frozenset(tgt)
                    nxt[key] = nxt.get(key, 0) + cnt
        layer = nxt
    return sum(layer.values())


def section_joint_words():
    A = list(combinations(range(4), 2))
    rows = []
    for D in (15, 42, 126):
        tot = 0
        mx = 0
        for S in A:
            for T in A:
                w = joint_words(D, S, T)
                tot += w
                mx = max(mx, w)
        single = 6 * pow(2, D)
        rows.append("D=%d: sum over 36 pairs %d (max %d) vs single-alphabet words %d" % (D, tot, mx, single))
        JW[D] = tot
    emit("[4] words of y on a D-digit window with y in S and 9y in T on the same places: " + "; ".join(rows))


JW = {}


# ---------------------------------------------------------------- section 5: controls

def avoider_digits(kind, start, count):
    out = []
    for i in range(start, start + count):
        if kind == "2/5":
            out.append(1 if i % 2 else 2)
        else:
            t = (i + 1) // 2
            sq = isqrt(t) * isqrt(t) == t
            if i % 2:
                out.append(2 if sq else 1)
            else:
                out.append(1 if sq else 2)
    return out


def section_controls():
    y = Fraction(2, 5)
    dy = digits_base(y, y, 4, 60)
    d9 = digits_base(9 * y, 9 * y, 4, 60)
    require(set(dy) == {1, 2} and set(d9) == {1, 2}, "2/5 and 18/5 both in {1,2}")
    # BA-243 irrational avoider truncated after 400 digits: y in [lo, lo + 4^-400]
    dg = avoider_digits("irr", 1, 400)
    num = 0
    for t in dg:
        num = 4 * num + t
    lo = Fraction(num, pow(4, 400))
    hi = lo + Fraction(1, pow(4, 400))
    e = digits_base(9 * lo, 9 * hi, 4, 390)
    first_out = [i + 1 for i, v in enumerate(e) if v not in (1, 2)][:6]
    emit("[5] controls: 2/5=0.(12)_4 and 9*2/5 -> 3/5=0.(21)_4 both in {1,2} (rational: allowed by the carry theorem);"
         " BA-243 avoider y in {1,2}: 9y digit set on places 1..390 = %s, first places outside {1,2}: %s"
         % (sorted(set(e)), first_out))
    require(len(set(e)) >= 3, "9 * avoider escapes")


# ---------------------------------------------------------------- section 6: two clocks for x and 9x

RLO, RHI = XLO - SHI, XHI - SLO


def core_words(q, p, mult):
    n0, n1 = window(q, p)
    return [word16(mult * SLO, mult * SHI, 2 * n) for n in range(n0, n1 + 1)]


def protected_list(q, p, mult):
    n0, n1 = window(q, p)
    out = []
    for n in range(n0, n1 + 1):
        k = 2 * n
        u = word16(mult * SLO, mult * SHI, k)
        v = word16(mult * RLO, mult * RHI, k)
        w = word16(mult * XLO, mult * XHI, k)
        require(w in ((u + v) % 16, (u + v + 1) % 16), "two-clock carry identity")
        if (u + v) % 16 <= 3:
            dg = digits_at(mult * XLO, mult * XHI, k, 2)
            require(0 in dg, "protected shift gives a zero")
            out.append(n)
    return out


def bad_count_x(us):
    """Strings r_1..r_D (D = len(us)+1) with (u_i + 4 r_i + r_(i+1)) mod 16 >= 4 for all i."""
    layer = {r: 1 for r in range(4)}
    for u in us:
        nxt = {r: 0 for r in range(4)}
        for r, c in layer.items():
            for r2 in range(4):
                if (u + 4 * r + r2) % 16 >= 4:
                    nxt[r2] += c
        layer = nxt
    return sum(layer.values())


def bad_cells_joint(us, us9, use9=True, witness=False):
    """Count t in [0, 9*4^D) whose cell keeps both clocks unprotected (low-to-high carry DP)."""
    D = len(us) + 1
    # state after processing position j: (carry, a_j, e_j) -> count ; positions from D down to 1
    layer = {}
    back = []
    for r in range(9):
        for a in range(4):
            s = 9 * a + r
            key = (s // 4, a, s % 4)
            layer[key] = layer.get(key, 0) + 1
            if witness:
                layer.setdefault(("w",) + key, (r, a))
    if witness:
        back.append({k: v for k, v in layer.items() if k[0] == "w"})
        layer = {k: v for k, v in layer.items() if k[0] != "w"}
    for j in range(D - 1, 0, -1):
        u, u9 = us[j - 1], us9[j - 1]
        nxt = {}
        bk = {}
        for (carry, a1, e1), cnt in layer.items():
            for a in range(4):
                s = 9 * a + carry
                e = s % 4
                if (u + 4 * a + a1) % 16 <= 3:
                    continue
                if use9 and (u9 + 4 * e + e1) % 16 <= 3:
                    continue
                key = (s // 4, a, e)
                nxt[key] = nxt.get(key, 0) + cnt
                if witness and key not in bk:
                    bk[key] = ((carry, a1, e1), a)
        layer = nxt
        if witness:
            back.append(bk)
    total = sum(layer.values())
    if not witness:
        return total
    if not layer:
        return total, None
    key = sorted(layer)[0]
    digits = []
    for bk in back[:0:-1]:
        prev, a = bk[key]
        digits.append(a)
        key = prev
    r, a = back[0][("w",) + key]
    digits.append(a)
    aval = 0
    for dgt in digits:
        aval = 4 * aval + dgt
    return total, 9 * aval + r


def phase_ints(base_lo, base_hi, k, W):
    a = fpart(base_lo * pow(2, k))
    b = a + (base_hi - base_lo) * pow(2, k)
    pl = floor(a * pow(2, W))
    ph = ceil(b * pow(2, W))
    require(ph - pl <= 2, "phase enclosure")
    return pl, ph


def crange(G, A, d, W, pl, ph):
    R = 1 << W
    step = R >> (2 * d)
    lo_num = A * step - ph
    hi_num = (A + 1) * step - pl
    out = []
    for j in (0, 1):
        cl = -((-(G * (lo_num + j * R))) >> W)
        cu = -((-(G * (hi_num + j * R))) >> W) - 1
        cl, cu = max(cl, 0), min(cu, G - 1)
        if cl <= cu:
            out.append((cl, cu))
    return out


def two_clock_search(G, k, us, us9, W, joint, admissible):
    """Phase indices cp in [0,G) with rho + cp/G keeping x's clock (and 9's clock if joint) unprotected.

    rho = {2^k R}, R = ln 2 - alpha; returns (count, ambiguous, nodes, list of c)."""
    D = len(us) + 1
    pl, ph = phase_ints(RLO, RHI, k, W)
    inv = pow(pow(2, k, G), -1, G) if G > 1 else 0
    stack = [(0, 0)]
    found = []
    amb = 0
    nodes = 0
    while stack:
        d, A = stack.pop()
        nodes += 1
        rng = crange(G, A, d, W, pl, ph)
        if not rng:
            continue
        if d >= 2:
            i = d - 1
            if (us[i - 1] + 4 * ((A >> 2) & 3) + (A & 3)) % 16 <= 3:
                continue
        if joint and d >= 2:
            lo9, hi9 = 9 * A, 9 * A + 8
            prune = False
            for i in range(1, d):
                sh = 2 * (d - i - 1)
                wl, wh = (lo9 >> sh) & 15, (hi9 >> sh) & 15
                if (lo9 >> sh) != (hi9 >> sh):
                    break
                if (us9[i - 1] + wl) % 16 <= 3:
                    prune = True
                    break
            if prune:
                continue
        if d == D:
            for cl, cu in rng:
                for cp in range(cl, cu + 1):
                    zl = (pl * G + cp * (1 << W))
                    zh = (ph * G + cp * (1 << W))
                    den = G << W
                    al, ah = ((zl << (2 * D)) // den) % pow(4, D), ((zh << (2 * D)) // den) % pow(4, D)
                    if al != A and ah != A:
                        continue
                    if al != A or ah != A:
                        amb += 1
                        continue
                    if joint:
                        el = ((9 * zl << (2 * D)) // den) % pow(4, D)
                        eh = ((9 * zh << (2 * D)) // den) % pow(4, D)
                        if el != eh:
                            amb += 1
                            continue
                        ok = True
                        for i in range(1, D):
                            wv = (el >> (2 * (D - i - 1))) & 15
                            if (us9[i - 1] + wv) % 16 <= 3:
                                ok = False
                                break
                        if not ok:
                            continue
                    c = cp * inv % G
                    if c == 0 or admissible(c):
                        found.append(c)
            continue
        for digit in (3, 2, 1, 0):
            stack.append((d + 1, 4 * A + digit))
    return found, amb, nodes


def proxy_unprotected(delta, q, p, joint):
    n0, n1 = window(q, p)
    for n in range(n0, n1 + 1):
        k = 2 * n
        u = word16(SLO, SHI, k)
        v = word16(RLO + delta, RHI + delta, k)
        if (u + v) % 16 <= 3:
            return False
        if joint:
            u9 = word16(9 * SLO, 9 * SHI, k)
            v9 = word16(9 * (RLO + delta), 9 * (RHI + delta), k)
            if (u9 + v9) % 16 <= 3:
                return False
    return True


def band_modulus(heads, lo, hi):
    M = 1
    for p in PRIMES:
        if lo <= p <= hi and all(R.denominator % p == 0 for R in heads):
            M *= p
    return M


def keeps(heads, G):
    def ok(c):
        dl = Fraction(c, G)
        return all((R + dl).denominator == R.denominator for R in heads)
    return ok


def free_part(G, thr):
    free = 1
    for p in PRIMES:
        if p == 2:
            continue
        if (p == 3 or p * p <= thr) and G % p == 0:
            free *= pow(p, val(G, p))
    return free


HEADS = {}


def section_two_clocks():
    rows = []
    for q, p in ((9, 11), (27, 29), (81, 83), (243, 251)):
        n0, n1 = window(q, p)
        px = protected_list(q, p, 1)
        p9 = protected_list(q, p, 9)
        both = sorted(set(px) | set(p9))
        rows.append("q=%d n=%d..%d: ln2 %s; 9ln2 %s; shifts with a protected zero of ln2 or 9ln2: %d of %d"
                    % (q, n0, n1, px if len(px) < 15 else "%d shifts" % len(px),
                       p9 if len(p9) < 15 else "%d shifts" % len(p9), len(both), n1 - n0 + 1))
        if q in (9, 27, 81):
            require(len(px) == {9: 2, 27: 2, 81: 12}[q], "Phase 53 protected counts with full-alpha core words")
    for r in rows:
        emit("[6] protected zero shifts (finite measurement) " + r)
    # exact bad-set measures
    for q, p in ((27, 29), (81, 83), (243, 251)):
        us = core_words(q, p, 1)
        us9 = core_words(q, p, 9)
        D = len(us) + 1
        n1c = bad_count_x(us)
        tx = bad_cells_joint(us, us9, use9=False)
        require(tx == 9 * n1c, "t-grid DP agrees with the single-clock DP")
        n2c = bad_cells_joint(us, us9)
        BAD[q] = (n1c, n2c, D)
        emit("[6] q=%d window D=%d digits: unprotected strings for ln2's clock N1=%d of 4^D (mu1 ~ 2^-%d);"
             " cells unprotected for both clocks N2=%d of 9*4^D (mu2 ~ 2^-%d)"
             % (q, D, n1c, (pow(4, D) // n1c).bit_length() - 1, n2c, (9 * pow(4, D) // n2c).bit_length() - 1))
    # proxy families
    L27, L81, L243 = three_node(27), three_node(81), three_node(243)
    HEADS.update({27: L27, 81: L81, 243: L243})
    fam = []
    for label, q, p, heads, kind in (
            ("(L27,S26) anchored", 27, 29, [L27, legendre(26)], "anch"),
            ("(L27,S27) anchored", 27, 29, [L27, legendre(27)], "anch"),
            ("(L81,S80) anchored", 81, 83, [L81, legendre(80)], "anch"),
            ("(L27,S26) unanchored band M", 27, 29, [L27, legendre(26)], "band"),
            ("(L243,S242) anchored", 243, 251, [L243, legendre(242)], "anch")):
        n0, n1 = window(q, p)
        us, us9 = core_words(q, p, 1), core_words(q, p, 9)
        D = len(us) + 1
        k = 2 * n0
        W = 2 * D + 340
        Gfull = odd(gcd(heads[0].denominator, heads[1].denominator))
        if kind == "anch":
            G = free_part(Gfull, q)
        else:
            G = band_modulus(heads, 5, q)
        adm = keeps(heads, G)
        res = []
        for joint in ((False, True) if q < 243 else (True,)):
            found, amb, nodes = two_clock_search(G, k, us, us9, W, joint, adm)
            require(amb == 0, "ambiguous two-clock leaf")
            nz = [c for c in found if c != 0]
            for c in nz[:40]:
                require(proxy_unprotected(Fraction(c, G), q, p, joint), "independent proxy check")
            res.append((joint, len(nz), 0 in found, nodes))
        fam.append((label, G, res))
        txt = "; ".join("%s: %d admissible nonzero (true point unprotected: %s; DFS nodes %d)"
                        % ("ln2 and 9ln2 clocks" if j else "ln2 clock", n, z, nd) for j, n, z, nd in res)
        emit("[6] proxy family %s, grid %d: unprotected %s" % (label, G, txt))
        FAM[label] = res


BAD = {}
FAM = {}


# ---------------------------------------------------------------- section 7: unanchored q = 243 joint barrier

def esym(vals, k):
    e = [Fraction(0)] * (k + 1)
    e[0] = Fraction(1)
    for v in vals:
        for j in range(k, 0, -1):
            e[j] += e[j - 1] * v
    return e


def bonferroni(heads, G, length_inv):
    """Lower bound for admissible phase indices in every interval of G/length_inv indices (fifth order)."""
    H = G // length_inv
    rs = []
    for p in PRIMES:
        if G % p:
            continue
        e = val(G, p)
        gp = G // pow(p, e)
        cls = set()
        for R in heads:
            if val(R.denominator, p) == e:
                y = R * pow(p, e)
                a = y.numerator * pow(y.denominator, -1, p) % p
                cls.add((-a * gp) % p)
        rs.append((p, len(cls)))
    require(G == prod_pp(G, [p for p, _ in rs]), "all prime factors listed")
    ef = esym([Fraction(r, p) for p, r in rs], 5)
    ei = esym([Fraction(r) for _, r in rs], 5)
    dens = Fraction(0)
    for j in range(6):
        dens += ef[j] if j % 2 == 0 else -ef[j]
    main = floor(H * dens)
    err = sum(ei[1:6])
    return H, main, err, rs


def prod_pp(G, ps):
    t = 1
    for p in ps:
        t *= pow(p, val(G, p))
    return t


def section_barrier():
    q, p = 243, 251
    n0, n1 = window(q, p)
    L, S = HEADS[243], legendre(242)
    G = odd(gcd(L.denominator, S.denominator))
    us, us9 = core_words(q, p, 1), core_words(q, p, 9)
    D = len(us) + 1
    k = 2 * n0
    total, t = bad_cells_joint(us, us9, witness=True)
    require(total == BAD[243][1] and t is not None, "joint-bad cell witness")
    cells = 9 * pow(4, D)
    H, main, err, rs = bonferroni([L, S], G, cells)
    require(main - err > 1, "Bonferroni certificate on cells of length 1/(9*4^D)")
    H252, main252, err252, _ = bonferroni([L, S], G, pow(2, 2 * D))
    require(H252 == 3431667939656944756121798 and main252 == 181051928194749238899299 and err252 == 64705475,
            "R1-Log-Astra 252-bit Bonferroni certificate")
    # steer into the witness cell: rho + cp/G in [t, t+1)/cells
    target = Fraction(2 * t + 1, 2 * cells)
    rho_lo = fpart(RLO * pow(2, k))
    h = floor(G * (target - rho_lo)) % G
    inv = pow(pow(2, k, G), -1, G)
    adm = keeps([L, S], G)
    chosen = None
    for j in range(0, 200):
        c = (h + j) * inv % G
        if c and adm(c):
            dl = Fraction(c, G)
            if proxy_unprotected(dl, q, p, True):
                chosen = (j, c)
                break
    require(chosen is not None, "explicit unanchored joint-unprotected proxy")
    j, c = chosen
    dl = Fraction(c, G)
    dig = digits_at(XLO + dl, XHI + dl, k, D)
    dig9 = digits_at(9 * (XLO + dl), 9 * (XHI + dl), k, D)
    emit("[7] q=243 unanchored (L243,S242): G odd %d bits, %d primes (r=1 at %s); intervals of 1/(9*4^%d):"
         " H=%d, fifth-order Bonferroni floor %d, CRT error %d -> >=2 admissible indices in every cell"
         % (G.bit_length(), len(rs), [pp for pp, r in rs if r == 1], D, H, main, err))
    emit("[7] 252-bit cylinders: H=%d, Bonferroni floor %d, error %d (R1-Log-Astra certificate reproduced)"
         % (H252, main252, err252))
    emit("[7] joint-unprotected cell t (lexicographically least DP state) realised by Delta=c/G with c bits %d"
         " (offset index j=%d): both denominators kept; ln2+Delta and 9(ln2+Delta) have no protected shift on"
         " n=%d..%d; zeros of y on the window %d, of 9y %d" % (c.bit_length(), j, n0, n1, dig.count(0), dig9.count(0)))


# ---------------------------------------------------------------- main

def section_audit():
    source = Path(__file__).read_text(encoding="utf-8")
    audit(source)
    rejected = audit_selftest()
    require(Fraction(6931, 10000) < XLO < XHI < Fraction(6932, 10000), "ln 2 bracket")
    require(XHI - XLO < Fraction(1, pow(2, PREC - 12)), "ln 2 width")
    emit("[0] audit: source passes; %d invalid snippets rejected; ln2 and alpha_{2,3} enclosed to 2^-%d"
         % (rejected, PREC - 12))


def main():
    section_audit()
    section_automata()
    section_quantitative()
    section_measure()
    section_joint_words()
    section_controls()
    section_two_clocks()
    section_barrier()
    emit("[end] all checks passed")
    sys.stdout.buffer.write(("\n".join(OUT) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
