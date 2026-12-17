#!/usr/bin/env python3
"""Phase 65 Schanuel addendum: finite certificate for joint digits and cancellation.

Companion to notes/phase65/w1-add-schanuel-joint-opus.md (Team Add-Schanuel).

Exact integer and Fraction arithmetic only.  An embedded AST self-check rejects
float and complex literals, the names float/complex/pow/round/eval/exec and
__debug__, true division (ast.Div), negative literal exponents and assert
statements.  Checks use an explicit `need` function, so `python -O` changes
nothing.  Run as

    python -I -B scripts/phase65_w1_add_schanuel_joint_opus.py
    python -I -B -O scripts/phase65_w1_add_schanuel_joint_opus.py

Both runs must exit 0 with empty stderr and byte-identical stdout.  Stdout is
written as LF-terminated ASCII bytes on every platform.

Evidence label: Finite certificate.  Every digit statistic printed here is a
finite measurement on a certified prefix.  Nothing printed here establishes a
limit, a recurrence, a density or any benchmark status.

Sections
  A. Addendum section 2: simultaneous digit columns (greedy and signed), fixed
     offsets, necessity examples, the exact series bookkeeping, the sparse
     sharpness construction and its behaviour under offsets.
  B. Addendum section 3: the hyperplane estimate, finite hyperplane selection,
     subwindow and overlap arithmetic, and an explicit every-window and
     multiplicity counterexample for X = (x, sqrt 2).
  C. Addendum section 4: the integer-head difference stream of (e, e + pi log 2),
     the exact identity sup_x agree_n(x, y) = A_b(n; y), A2-style residuals, and
     a base-3 example separating the (b-1)-free condition from MuStarLE.
  D. Addendum section 5: leading-error identities, directional derivatives,
     enclosure checks and exact-cancellation counterexamples.
"""

import ast
import sys
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, isqrt

LINES = []
COUNT = [0]


def emit(text=""):
    LINES.append(text)


def need(cond, msg):
    """Abort with exit status 1 when cond is false.  Never uses assert."""
    if not cond:
        raise SystemExit("CHECK FAILED: " + msg)


def check(cond, msg):
    need(cond, msg)
    COUNT[0] += 1


def recip(q):
    q = Fraction(q)
    need(q != 0, "reciprocal of zero")
    return Fraction(q.denominator, q.numerator)


def fl(q):
    """Floor of a Fraction."""
    q = Fraction(q)
    return q.numerator // q.denominator


def ceil_q(q):
    q = Fraction(q)
    return -((-q.numerator) // q.denominator)


def dec(q, places):
    """Truncated decimal string of a nonnegative Fraction, built from integers only."""
    q = Fraction(q)
    need(q >= 0, "dec of a negative number")
    whole, part = divmod(fl(q * 10 ** places), 10 ** places)
    return "%d.%s" % (whole, str(part).zfill(places))


# --------------------------------------------------------------- AST self-check

BANNED_NAMES = {"float", "complex", "pow", "round", "eval", "exec", "__debug__"}
ALLOWED_MATH = {"comb", "gcd", "isqrt"}
BANNED_MODULES = {"math", "cmath", "decimal", "random", "statistics", "numpy", "time", "os"}


def ast_self_check():
    with open(__file__, "rb") as handle:
        raw = handle.read()
    need(b"\r" not in raw, "source file contains a CR byte")
    tree = ast.parse(raw.decode("utf-8"))
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant):
            kind = type(node.value).__name__
            need(kind not in ("float", "complex"), "inexact literal at line %d" % node.lineno)
        if isinstance(node, (ast.BinOp, ast.AugAssign)):
            need(not isinstance(node.op, ast.Div), "true division at line %d" % node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            right = node.right
            neg = isinstance(right, ast.UnaryOp) and isinstance(right.op, ast.USub)
            if isinstance(right, ast.Constant) and type(right.value).__name__ == "int":
                neg = neg or right.value < 0
            need(not neg, "negative literal exponent at line %d" % node.lineno)
        need(not isinstance(node, ast.Assert), "assert statement present")
        if isinstance(node, ast.Name):
            need(node.id not in BANNED_NAMES, "banned name " + node.id)
        if isinstance(node, ast.Attribute):
            need(node.attr not in BANNED_NAMES, "banned attribute " + node.attr)
        if isinstance(node, ast.Import):
            for alias in node.names:
                need(alias.name.split(".")[0] not in BANNED_MODULES, "banned import")
        if isinstance(node, ast.ImportFrom):
            if node.module == "math":
                need(all(a.name in ALLOWED_MATH for a in node.names), "inexact math import")
            else:
                need(node.module not in BANNED_MODULES, "banned import")
    return nodes


# --------------------------------------------------------------- enclosures


class Encl:
    """Integers lo <= hi with lo * 2^-prec <= value <= hi * 2^-prec."""

    __slots__ = ("lo", "hi", "prec")

    def __init__(self, lo, hi, prec):
        need(lo <= hi, "inverted enclosure")
        self.lo = lo
        self.hi = hi
        self.prec = prec

    @staticmethod
    def exact(q, prec):
        q = Fraction(q)
        lo = (q.numerator << prec) // q.denominator
        hi = -((-q.numerator << prec) // q.denominator)
        return Encl(lo, hi, prec)

    def __add__(self, other):
        if not isinstance(other, Encl):
            other = Encl.exact(other, self.prec)
        need(other.prec == self.prec, "precision mismatch")
        return Encl(self.lo + other.lo, self.hi + other.hi, self.prec)

    def __neg__(self):
        return Encl(-self.hi, -self.lo, self.prec)

    def __sub__(self, other):
        if not isinstance(other, Encl):
            other = Encl.exact(other, self.prec)
        return self + (-other)

    def __mul__(self, other):
        if isinstance(other, int):
            if other >= 0:
                return Encl(self.lo * other, self.hi * other, self.prec)
            return Encl(self.hi * other, self.lo * other, self.prec)
        need(other.prec == self.prec, "precision mismatch")
        prods = (self.lo * other.lo, self.lo * other.hi, self.hi * other.lo, self.hi * other.hi)
        p = self.prec
        return Encl(min(prods) >> p, -((-max(prods)) >> p), p)

    def frac_lo(self):
        return Fraction(self.lo, 1 << self.prec)

    def frac_hi(self):
        return Fraction(self.hi, 1 << self.prec)


def euler_encl(prec):
    term = 1 << prec
    total = 0
    k = 0
    while term:
        total += term
        k += 1
        term //= k
    # With T_j = 2^prec/j! and t_j the computed terms, 0 <= T_j - t_j < 1 + (T_{j-1} - t_{j-1})/j,
    # so every error is < 2.  The loop stops at t_k = 0, hence T_k < 2 and the omitted tail
    # sum_{j >= k} T_j is < 4.  So 2^prec e lies in [total, total + 2k + 4).
    return Encl(total, total + 2 * k + 4, prec)


def ln2_encl(prec):
    total = 0
    for k in range(1, prec + 1):
        total += (1 << (prec - k)) // k
    # prec floor errors < 1 each; tail sum_{k > prec} 2^prec / (k 2^k) < 1
    return Encl(total, total + prec + 1, prec)


def arctan_inv(m, prec):
    u = (1 << prec) // m
    total = 0
    k = 0
    m2 = m * m
    while u:
        term = u // (2 * k + 1)
        total = total + term if k % 2 == 0 else total - term
        k += 1
        u //= m2
    # U_j = 2^prec/m^(2j+1) satisfies 0 <= U_j - u_j < m^2/(m^2-1) <= 25/24, so each term has
    # error in [0, 49/24) and the k summed terms contribute < 3k; the loop stops at u_k = 0, so
    # the omitted alternating tail is < U_k < 2.
    return total, 3 * k + 2


def pi_encl(prec):
    a5, e5 = arctan_inv(5, prec)
    a239, e239 = arctan_inv(239, prec)
    mid = 16 * a5 - 4 * a239
    err = 16 * e5 + 4 * e239
    return Encl(mid - err, mid + err, prec)


def sqrt_encl(k, prec):
    s = isqrt(k << (2 * prec))
    return Encl(s, s + 1, prec)


def liouville2_encl(prec):
    total = 0
    k = 1
    fact = 1
    while True:
        fact *= k
        if fact > prec:
            break
        total += 1 << (prec - fact)
        k += 1
    return Encl(total, total + 2, prec)


def floor_scaled(enc, b, n):
    big = b ** n
    f1 = (enc.lo * big) >> enc.prec
    f2 = (enc.hi * big) >> enc.prec
    need(f1 == f2, "floor of b^n x not certified; raise precision")
    return f1


def frac_digits(enc, b, n_digits):
    """Certified floor(b^N x) and the greedy fractional digits d_1..d_N (index 0 unused)."""
    top = floor_scaled(enc, b, n_digits)
    rem = top % (b ** n_digits)
    if b == 2:
        text = format(rem, "b").zfill(n_digits)
        digs = [0] + [ord(ch) - 48 for ch in text]
    elif b == 10:
        text = str(rem).zfill(n_digits)
        digs = [0] + [ord(ch) - 48 for ch in text]
    else:
        out = []
        for _ in range(n_digits):
            rem, r = divmod(rem, b)
            out.append(r)
        digs = [0] + out[::-1]
    need(len(digs) == n_digits + 1, "digit count")
    return top, digs


def prefix_floors(top, digs, b, n_digits):
    out = [top // (b ** n_digits)]
    for m in range(1, n_digits + 1):
        out.append(b * out[-1] + digs[m])
    need(out[-1] == top, "prefix reconstruction")
    return out


def dist_bounds(lo, hi, prec):
    """Exact (lower, upper) bounds on 2^prec * dist(x, Z) for x in [lo, hi] * 2^-prec.

    Sound on every interval lo <= hi, including intervals wider than 1/2 or enclosing integers.
    """
    need(prec >= 1 and lo <= hi, "invalid interval in dist_bounds")
    one = 1 << prec
    half = one >> 1
    k_ceil = -((-lo) // one)
    k_floor = hi // one
    if k_ceil <= k_floor:
        lower = 0
    else:
        lower = min(lo - k_floor * one, (k_floor + 1) * one - hi)
    h_ceil = -((-(lo - half)) // one)
    h_floor = (hi - half) // one
    if h_ceil <= h_floor:
        upper = half
    else:
        center = (h_floor + 1) * one
        upper = max(abs(lo - center), abs(hi - center))
    return lower, upper


# --------------------------------------------------------------- linear algebra


def rank_q(rows, dim):
    basis = []
    for row in rows:
        vec = [Fraction(x) for x in row]
        for piv, bvec in basis:
            f = vec[piv]
            if f:
                vec = [x - f * y for x, y in zip(vec, bvec)]
        piv = -1
        for i in range(dim):
            if vec[i]:
                piv = i
                break
        if piv < 0:
            continue
        inv = recip(vec[piv])
        vec = [x * inv for x in vec]
        basis.append((piv, vec))
        if len(basis) == dim:
            break
    return len(basis)


def affine_rank(points):
    pts = sorted(set(tuple(p) for p in points))
    if not pts:
        return -1
    base = pts[0]
    dim = len(base)
    rows = [tuple(p[j] - base[j] for j in range(dim)) for p in pts[1:]]
    return rank_q(rows, dim)


def det_int(mat):
    n = len(mat)
    if n == 0:
        return 1
    a = [list(row) for row in mat]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            swap = -1
            for i in range(k + 1, n):
                if a[i][k] != 0:
                    swap = i
                    break
            if swap < 0:
                return 0
            a[k], a[swap] = a[swap], a[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * a[k][k] - a[i][k] * a[k][j]) // prev
        prev = a[k][k]
    return sign * a[n - 1][n - 1]


def normal_of(points):
    """Primitive integer normal (a, c) of the affine hull of d points in Z^d, or None."""
    d = len(points[0])
    rows = [[points[i][j] - points[0][j] for j in range(d)] for i in range(1, d)]
    a = []
    for j in range(d):
        minor = [[row[t] for t in range(d) if t != j] for row in rows]
        a.append((-1) ** j * det_int(minor))
    if all(x == 0 for x in a):
        return None
    g = 0
    for x in a:
        g = gcd(g, abs(x))
    a = [x // g for x in a]
    first = next(x for x in a if x != 0)
    if first < 0:
        a = [-x for x in a]
    c = sum(a[j] * points[0][j] for j in range(d))
    return tuple(a), c


def dot(a, v):
    return sum(x * y for x, y in zip(a, v))


def hyperplane_family(b, d):
    pts = list(product(range(b), repeat=d))
    fam = set()
    for combo in combinations(pts, d):
        res = normal_of(combo)
        if res is not None:
            fam.add(res)
    return sorted(fam), pts


def lcg(seed):
    state = seed
    while True:
        state = (6364136223846793005 * state + 1442695040888963407) % (1 << 64)
        yield state >> 33


# ===================================================================== section A


def published_check(name, enc, int_part, digits):
    n = len(digits)
    val = floor_scaled(enc, 10, n)
    check(val == int(str(int_part) + digits), "published decimal digits of " + name)


def columns(digs, offsets, positions):
    return [tuple(digs[j][m + offsets[j]] for j in range(len(digs))) for m in positions]


def rational_digit_cycle(fracs, offsets, b):
    """Exact column sequence of ({b^s_j x_j}) for rationals: preperiod, cycle columns."""
    starts = []
    for x, s in zip(fracs, offsets):
        y = Fraction(x) * (b ** s)
        y = y - fl(y)
        starts.append(y)
    dens = [y.denominator for y in starts]
    state = tuple(y.numerator for y in starts)
    seen = {}
    cols = []
    m = 0
    while state not in seen:
        seen[state] = m
        new = []
        col = []
        for r, q in zip(state, dens):
            r = r * b
            col.append(r // q)
            new.append(r % q)
        cols.append(tuple(col))
        state = tuple(new)
        m += 1
    start = seen[state]
    return starts, cols, start


def section_a(e2, pi2, l22, n2, ext):
    emit("[A] Addendum section 2: simultaneous digit columns")
    names = ("e", "pi", "ln2")
    encs = (e2, pi2, l22)
    digs = []
    for enc in encs:
        _, d = frac_digits(enc, 2, n2 + ext)
        digs.append(d)
    late = range(n2 // 2 + 1, n2 + 1)

    # A1. (e, pi) base 2
    cols = columns(digs[:2], (0, 0), range(1, n2 + 1))
    counts = {p: cols.count(p) for p in product(range(2), repeat=2)}
    late_cols = columns(digs[:2], (0, 0), late)
    agree = sum(1 for c in cols if c[0] == c[1])
    rk = affine_rank(late_cols)
    check(rk == 2 and len(set(late_cols)) == 4, "A1 rank")
    emit("A1 (e,pi) base 2, positions 1..%d: 00:%d 01:%d 10:%d 11:%d; agreements %d, "
         "disagreements %d; late-half patterns %d/4, affine rank %d"
         % (n2, counts[(0, 0)], counts[(0, 1)], counts[(1, 0)], counts[(1, 1)],
            agree, n2 - agree, len(set(late_cols)), rk))

    # A2. (e, pi, ln2) base 2 with offsets
    offs_list = ((0, 0, 0), (1, 0, 0), (0, 3, 7), (5, 2, 0), (64, 0, 128), (1000, 0, 1))
    parts = []
    for offs in offs_list:
        lc = columns(digs, offs, late)
        rk = affine_rank(lc)
        check(rk == 3, "A2 rank for offsets %s" % (offs,))
        parts.append("s=%s:%d/8" % ("".join(str(o) + "," for o in offs)[:-1], len(set(lc))))
    emit("A2 (e,pi,ln2) base 2 late-half distinct columns, all affine rank 3: " + " ".join(parts))

    # A2b. decimal
    n10 = 1200
    prec10 = 4 * (n10 + 16) + 192
    enc10 = (euler_encl(prec10), pi_encl(prec10), ln2_encl(prec10))
    d10 = [frac_digits(enc, 10, n10 + 16)[1] for enc in enc10]
    late10 = range(n10 // 2 + 1, n10 + 1)
    parts = []
    for offs in ((0, 0, 0), (2, 0, 5), (0, 11, 3)):
        lc = columns(d10, offs, late10)
        rk = affine_rank(lc)
        check(rk == 3, "A2b decimal rank")
        parts.append("s=%s:%d/1000" % ("".join(str(o) + "," for o in offs)[:-1], len(set(lc))))
    emit("A2b (e,pi,ln2) base 10, positions %d..%d distinct columns, affine rank 3: %s"
         % (n10 // 2 + 1, n10, " ".join(parts)))

    # A3. monomials of degree <= k in (e, pi, ln2)
    for k in range(1, 7):
        cnt = sum(1 for ex in product(range(k + 1), repeat=3) if 1 <= sum(ex) <= k)
        check(cnt == comb(k + 3, 3) - 1, "monomial count")
    exps = sorted((ex for ex in product(range(4), repeat=3) if 1 <= sum(ex) <= 3),
                  key=lambda ex: (sum(ex), tuple(-x for x in ex)))
    mono_digs = {}
    for ex in exps:
        enc = Encl.exact(1, e2.prec)
        for base_enc, power in zip(encs, ex):
            for _ in range(power):
                enc = enc * base_enc
        mono_digs[ex] = frac_digits(enc, 2, n2)[1]
    parts = []
    for k in (1, 2, 3):
        chosen = [ex for ex in exps if sum(ex) <= k]
        dk = len(chosen)
        lc = [tuple(mono_digs[ex][m] for ex in chosen) for m in late]
        rk = affine_rank(lc)
        check(dk == comb(k + 3, 3) - 1 and rk == dk, "A3 monomial rank")
        parts.append("k=%d: d=%d, distinct %d, rank %d (needs %d = C(%d,3) columns)"
                     % (k, dk, len(set(lc)), rk, dk + 1, k + 3))
    emit("A3 monomials in (e,pi,ln2), base 2 late half: " + "; ".join(parts))

    # A4. signed (round-half-up) heads: digits in {-1, 0, 1}, no carry-free assumption
    ns = 2048
    prec = e2.prec
    sdig = []
    neg_total = 0
    for enc in encs:
        heads = []
        for n in range(ns + 1):
            f1 = ((enc.lo << (n + 1)) + (1 << prec)) >> (prec + 1)
            f2 = ((enc.hi << (n + 1)) + (1 << prec)) >> (prec + 1)
            need(f1 == f2, "signed head not certified")
            heads.append(f1)
            check(heads[-1] * (1 << prec) - (1 << (prec - 1)) <= enc.lo << n
                  and (enc.hi << n) <= heads[-1] * (1 << prec) + (1 << (prec - 1)),
                  "signed head error bound")
        dl = [0] + [heads[n] - 2 * heads[n - 1] for n in range(1, ns + 1)]
        check(all(-1 <= x <= 1 for x in dl[1:]), "signed digit range")
        recon = heads[0] << ns
        for n in range(1, ns + 1):
            recon += dl[n] << (ns - n)
        check(recon == heads[ns], "signed telescoping identity")
        neg_total += sum(1 for x in dl[1:] if x < 0)
        sdig.append(dl)
    slate = [tuple(sdig[j][m] for j in range(3)) for m in range(ns // 2 + 1, ns + 1)]
    srk = affine_rank(slate)
    check(srk == 3, "A4 signed rank")
    emit("A4 signed heads R_n=floor(2^n x+1/2), n<=%d: |2^n x-R_n|<=1/2 certified, digits in "
         "{-1,0,1}, %d negative digits, late signed columns distinct %d, affine rank %d"
         % (ns, neg_total, len(set(slate)), srk))

    # A5. necessity examples and exact series bookkeeping
    four_minus_pi = Encl.exact(4, prec) - pi2
    d4 = frac_digits(four_minus_pi, 2, n2)[1]
    check(all(d4[m] == 1 - digs[1][m] for m in range(1, n2 + 1)), "complement digits base 2")
    comp_cols = set((digs[1][m], d4[m]) for m in range(1, n2 + 1))
    check(comp_cols == {(0, 1), (1, 0)} and affine_rank(comp_cols) == 1, "pi,4-pi columns")
    four10 = Encl.exact(4, prec10) - enc10[1]
    d410 = frac_digits(four10, 10, n10)[1]
    check(all(d410[m] == 9 - d10[1][m] for m in range(1, n10 + 1)), "complement digits base 10")
    emit("A5 (pi,4-pi): base-2 columns exactly {01,10} on positions 1..%d (affine rank 1); "
         "base-10 digit pairs (d, 9-d) on 1..%d. Q-dependence is visible, as required."
         % (n2, n10))
    tests = (((Fraction(1, 3), Fraction(2, 3)), (0, 0)),
             ((Fraction(1, 3), Fraction(2, 3)), (1, 0)),
             ((Fraction(1, 6), Fraction(5, 6)), (0, 0)),
             ((Fraction(7, 12), Fraction(5, 12)), (0, 0)),
             ((Fraction(1, 7), Fraction(2, 7), Fraction(4, 7)), (0, 0, 0)),
             ((Fraction(1, 7), Fraction(2, 7), Fraction(4, 7)), (1, 0, 0)),
             ((Fraction(1, 3), Fraction(1, 5)), (0, 0)),
             ((Fraction(22, 7), Fraction(-3, 11), Fraction(1, 9)), (2, 0, 1)))
    rows = []
    for fr, offs in tests:
        starts, cols, start = rational_digit_cycle(fr, offs, 2)
        rec = set(cols[start:])
        d = len(fr)
        rk = affine_rank(rec)
        tag = "full"
        if rk < d:
            pts = sorted(rec)
            base = pts[0]
            # an integer normal of the deficient recurrent set
            cand = None
            for res in hyperplane_family(2, d)[0]:
                if all(dot(res[0], p) == res[1] for p in pts):
                    cand = res
                    break
            need(cand is not None, "hyperplane for deficient rational set")
            a, c = cand
            lhs = sum(a[j] * starts[j] for j in range(d))
            rhs = Fraction(0)
            for m in range(1, start + 1):
                rhs += Fraction(dot(a, cols[m - 1]), 2 ** m)
            rhs += Fraction(c, 2 ** start)  # c * sum_{m > start} 2^-m
            check(lhs == rhs, "exact series bookkeeping")
            tag = "hyperplane a=%s c=%d, identity exact" % ("".join(str(x) + "," for x in a)[:-1], c)
            need(base is not None, "base")
        rows.append("%s s=%s: %d recurrent, rank %d, %s"
                    % ("(" + ",".join(str(x) for x in fr) + ")",
                       "".join(str(o) + "," for o in offs)[:-1], len(rec), rk, tag))
    emit("A5 exact rational cycles (base 2):")
    for r in rows:
        emit("   " + r)
    emit("   (1/3,1/5) recurs in all 4 patterns although 1,1/3,1/5 are Q-dependent: the lemma "
         "has no converse.")

    # A6. sharpness construction and offsets
    def member(m, t):
        if m < 2 or m & (m - 1):
            return False
        k = m.bit_length() - 1
        return k >= 1 and k % 3 == t

    def v2(n):
        return (n & -n).bit_length() - 1

    def exact_double_ones(s):
        sols = set()
        for i in range(3):
            for j in range(i + 1, 3):
                dd = s[i] - s[j]
                if dd == 0:
                    continue
                big, small, dd = (i, j, dd) if dd > 0 else (j, i, -dd)
                c_exp = v2(dd)
                q = dd >> c_exp
                if (q + 1) & q:
                    continue
                a_exp = c_exp + (q + 1).bit_length() - 1
                if c_exp < 1 or a_exp % 3 != big or c_exp % 3 != small:
                    continue
                n = (1 << a_exp) - s[big]
                need(n == (1 << c_exp) - s[small], "double-one consistency")
                if n >= 1:
                    sols.add(n)
        return sols

    nmax = 4096
    streams = [[0] * (nmax + 200) for _ in range(3)]
    for t in range(3):
        for m in range(1, nmax + 200):
            streams[t][m] = 1 if member(m, t) else 0
    zero_cols = set(tuple(streams[t][m] for t in range(3)) for m in range(1, nmax + 1))
    check(zero_cols == {(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)}, "sharp zero-offset columns")
    ones = [sum(streams[t][1:nmax + 1]) for t in range(3)]
    xs = [sum(streams[t][m] << (nmax - m) for m in range(1, nmax + 1)) for t in range(3)]
    total = xs[0] + xs[1] + xs[2]
    check(total == (xs[0] | xs[1] | xs[2]), "no carries in the sum")
    check(bin(total).count("1") == sum(ones) == 12, "sum ones")
    off_rows = []
    nonempty = 0
    for s in ((0, 0, 0), (0, 1, 2), (1, 0, 3), (5, 3, 0), (0, 6, 30), (6, 0, 0), (0, 8, 0),
              (0, 0, 24), (6, 0, 16), (0, 8, 24)):
        brute = set(m for m in range(1, nmax + 1)
                    if sum(streams[t][m + s[t]] for t in range(3)) >= 2)
        exact = exact_double_ones(s)
        check(brute == exact, "double-one positions for offsets %s" % (s,))
        rec = set(tuple(streams[t][m + s[t]] for t in range(3))
                  for m in range(1, nmax + 1) if m not in exact)
        check(rec == zero_cols, "offset recurrent columns preserved")
        if exact:
            nonempty += 1
            desc = ", ".join("n=%d col %s" % (m, "".join(str(streams[t][m + s[t]])
                                                         for t in range(3)))
                            for m in sorted(exact))
        else:
            desc = "none"
        off_rows.append("s=(%s): %s" % ("".join(str(o) + "," for o in s)[:-1], desc))
    check(nonempty == 5, "five offset tuples with exceptional positions")
    emit("A6 sparse example (base 2, ones of coordinate t at 2^k, k=t mod 3): zero-offset "
         "columns {000,100,010,001}; ones per stream through %d: %s; sum has %d ones, no "
         "carries" % (nmax, ones, sum(ones)))
    emit("   positions with >= 2 ones under offsets s = complete solution sets of 2^a-2^c=s_i-s_j "
         "(at most one per pair), matched by brute force through %d:" % nmax)
    for r in off_rows:
        emit("      " + r)
    emit("   outside those finite sets the offset columns are again {000,100,010,001}")
    seen_vals = set()
    small_e = (2, 4, 8, 16, 32)
    for mask in range(32):
        val = sum(Fraction(1, 2 ** small_e[i]) for i in range(5) if mask >> i & 1)
        seen_vals.add(val)
        dd = frac_digits(Encl.exact(val, 64), 2, 40)[1]
        check(all(dd[m] == (1 if any(m == small_e[i] and mask >> i & 1 for i in range(5)) else 0)
                  for m in range(1, 41)), "greedy digits are the indicator")
    check(len(seen_vals) == 32, "injectivity on subsets")

    # A7. general vertex sets: offsets can change the recurrent set
    cstream = [(0, 0)] * (nmax + 2)
    for k in range(1, 13):
        cstream[1 << k] = (1, 1) if k % 2 == 1 else (0, 1)
    z0 = set(cstream[m] for m in range(1, nmax + 1))
    z1 = set((cstream[m][0], cstream[m + 1][1]) for m in range(1, nmax + 1))
    check(z0 == {(0, 0), (1, 1), (0, 1)} and z1 == {(0, 0), (1, 0), (0, 1)}, "A7 sets")
    check(affine_rank(z0) == 2 and affine_rank(z1) == 2, "A7 ranks")
    emit("A7 vertex set {00,11,01} at zero offsets becomes {00,10,01} at offsets (0,1): the "
         "recurrent set depends on offsets, the affine span does not drop")
    return digs


# ===================================================================== section B


def window_bound_case(b, a, c, n, length, tail, rng, extremal):
    d = len(a)
    on_h = [p for p in product(range(b), repeat=d) if dot(a, p) == c]
    need(len(on_h) > 0, "empty hyperplane")
    cols = []
    for _ in range(n):
        cols.append(tuple(next(rng) % b for _ in range(d)))
    for _ in range(length):
        cols.append(on_h[next(rng) % len(on_h)])
    for _ in range(tail):
        if extremal:
            cols.append(tuple((b - 1) if a[j] > 0 else 0 for j in range(d)))
        else:
            cols.append(tuple(next(rng) % b for _ in range(d)))
    tot = len(cols)
    nums = [sum(cols[m - 1][j] * b ** (tot - m) for m in range(1, tot + 1)) for j in range(d)]
    big = (b - 1) * sum(a[j] * nums[j] for j in range(d))
    den = b ** (tot - n)
    r = big % den
    dist_num = min(r, den - r)
    kconst = abs(c) + (b - 1) * sum(abs(x) for x in a)
    check(dist_num * b ** length <= kconst * den, "hyperplane window bound")
    # exact decomposition (b-1) b^n y = (b-1)(a.I) + c(1-b^-L) + (b-1) tail
    bny = Fraction(sum(a[j] * nums[j] for j in range(d)), den)
    ints = [nums[j] // den for j in range(d)]
    tail_val = Fraction(0)
    for k in range(length + 1, tot - n + 1):
        tail_val += Fraction(dot(a, cols[n + k - 1]), b ** k)
    rhs = (b - 1) * dot(a, ints) + c * (1 - Fraction(1, b ** length)) + (b - 1) * tail_val
    check((b - 1) * bny == rhs, "exact window decomposition")
    check(abs(tail_val) * b ** length <= sum(abs(x) for x in a), "tail bound")
    return Fraction(dist_num * b ** length, kconst * den)


def section_b():
    emit("[B] Addendum section 3: windows under MuStarLE, overlaps, obstruction")
    # B1. hyperplane estimate on exact rationals
    planes = ((2, (1, 1), 1), (2, (1, -1), 0), (2, (1, 1, 1), 1), (2, (1, 1, -1), 0),
              (3, (1, 2), 2), (3, (2, -1), 1), (10, (1, 1), 9), (10, (3, -2, 1), 5))
    rng = lcg(20261213)
    worst = Fraction(0)
    ncase = 0
    for b, a, c in planes:
        for n in (0, 3, 11):
            for length in (1, 4, 9):
                for tail in (0, 6, 25):
                    for extremal in (False, True):
                        ratio = window_bound_case(b, a, c, n, length, tail, rng, extremal)
                        worst = max(worst, ratio)
                        ncase += 1
    emit("B1 %d exact cases of ||(b-1)b^n a.Y|| <= (|c|+(b-1)||a||_1) b^-L and of the exact "
         "decomposition; worst ratio to the bound %s" % (ncase, worst))

    # B2. finite hyperplane selection
    rows = []
    fam23 = None
    pts23 = None
    for b, d in ((2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (10, 2)):
        fam, pts = hyperplane_family(b, d)
        kmax = max(abs(c) + (b - 1) * sum(abs(x) for x in a) for a, c in fam)
        mixed = sum(1 for a, _ in fam if a[0] != 0)
        covered = "n/a"
        if b ** d <= 9:
            ok_all = True
            ndef = 0
            for mask in range(1, 1 << len(pts)):
                sub = [pts[i] for i in range(len(pts)) if mask >> i & 1]
                if affine_rank(sub) < d:
                    ndef += 1
                    if not any(all(dot(a, p) == c for p in sub) for a, c in fam):
                        ok_all = False
            check(ok_all, "deficient subsets covered")
            covered = "all %d nonempty deficient column sets lie in a member" % ndef
        if (b, d) == (2, 3):
            fam23, pts23 = fam, pts
        rows.append("(b,d)=(%d,%d): |H|=%d, mixed normals (a_0!=0) %d, K_max=%d, %s"
                    % (b, d, len(fam), mixed, kmax, covered))
    emit("B2 finite families H(b,d) of hyperplanes spanned by digit columns:")
    for r in rows:
        emit("   " + r)
    for i in range(len(fam23)):
        for j in range(i + 1, len(fam23)):
            a1, c1 = fam23[i]
            a2, c2 = fam23[j]
            common = [p for p in pts23 if dot(a1, p) == c1 and dot(a2, p) == c2]
            check(len(common) == 0 or affine_rank(common) <= 1, "distinct planes share <= a line")
    mixed23 = ["%s=%d" % ("".join(str(x) + "," for x in a)[:-1], c) for a, c in fam23 if a[0] != 0]
    emit("   base 2, d=3: distinct planes of H(2,3) never share 3 affinely independent "
         "lattice points; mixed normals a.v=c: " + " ".join(mixed23))

    # B3. subwindow arithmetic for multiplicity
    nb3 = 0
    for lam in (Fraction(1, 10), Fraction(1, 2), Fraction(1), Fraction(2)):
        for b, d in ((2, 3), (10, 3)):
            for mult in (1, 2, 3):
                parts = (mult - 1) * b ** d + 1
                check((mult - 1) * (b ** d - 1) < parts, "counting contradiction")
                lam_sub = lam * recip(2 * parts * (1 + lam))
                n_start = ceil_q(2 * parts * recip(lam))
                for n in list(range(n_start, n_start + 2000)) + [10 ** 12 + 3, 10 ** 30 + 7]:
                    end = fl((1 + lam) * n)
                    length = end - n
                    q, r = divmod(length, parts)
                    check(q >= 1, "nonempty subwindows")
                    # shortest parts come last: the last part [end-q+1, end] starts at end-q
                    check(q * lam_sub.denominator >= lam_sub.numerator * (end - q), "ratio last")
                    if r:
                        m_long = n + r * (q + 1) - (q + 1)
                        check((q + 1) * lam_sub.denominator >= lam_sub.numerator * m_long,
                              "ratio long")
                    nb3 += 1
    emit("B3 multiplicity subwindows: Q=(M-1)b^d+1 parts, ratio lambda/(2Q(1+lambda)) holds "
         "for all n >= 2Q/lambda tested (%d windows, M<=3, b in {2,10}, d=3)" % nb3)

    # B4. overlap chains
    nb4 = 0
    for lam in (Fraction(1, 10), Fraction(1, 3), Fraction(1, 2), Fraction(1), Fraction(3)):
        lam_ov = lam * recip(2 * (2 + lam))
        n0_min = ceil_q(4 * recip(lam))
        for n0 in range(n0_min, n0_min + 400):
            nk = n0
            for _ in range(60):
                end = fl((1 + lam) * nk)
                nxt = fl((1 + lam * Fraction(1, 2)) * nk)
                ov = end - nxt
                check(nxt > nk and ov >= 1, "chain grows and overlaps")
                check(ov * lam_ov.denominator >= lam_ov.numerator * nxt, "overlap ratio")
                check(nxt + 1 <= end + 1, "contiguity")
                nk = nxt
                nb4 += 1
    emit("B4 overlap chains n_{k+1}=floor((1+lambda/2)n_k): overlap length >= "
         "lambda/(2(2+lambda)) * n_{k+1} for all n_k >= 4/lambda (%d steps checked)" % nb4)

    # B4b. threshold-adjusted overlap chains for Theorem 3.7
    nb4b = 0
    check(Fraction(1, 3) < Fraction(1, 2), "fixed step lambda/2 fails at lambda=1, lambda_Y=1/2")
    for lam_y, lam in ((Fraction(1, 2), Fraction(1)), (Fraction(1), Fraction(3, 2)),
                       (Fraction(2), Fraction(3)), (Fraction(5), Fraction(6))):
        theta_max = (lam - lam_y) * recip(1 + lam_y)
        theta = theta_max * Fraction(1, 2)
        lim_ov = (lam - theta) * recip(1 + theta)
        check(theta > 0 and theta < theta_max and lim_ov > lam_y, "admissible theta range")
        lam_ov = (lim_ov + lam_y) * Fraction(1, 2)
        gap = (lam - theta) - lam_ov * (1 + theta)
        n0_min = max(ceil_q(recip(theta)), ceil_q(recip(gap)))
        for n0 in range(n0_min, n0_min + 100):
            nk = n0
            for _ in range(40):
                end = fl((1 + lam) * nk)
                nxt = fl((1 + theta) * nk)
                ov = end - nxt
                check(nxt > nk and ov >= 1, "adjusted chain grows and overlaps")
                check(ov * lam_ov.denominator > lam_ov.numerator * nxt,
                      "adjusted overlap ratio exceeds lam_ov > lam_Y")
                nk = nxt
                nb4b += 1
    emit("B4b threshold chains n_{k+1}=floor((1+theta)n_k) with 0 < theta < (lambda-lambda_Y)/"
         "(1+lambda_Y): overlap ratio exceeds lam_ov > lambda_Y (%d steps checked)" % nb4b)

    # B5. explicit every-window and multiplicity counterexample X = (x, sqrt 2)
    nbits = 1 << 17
    s2 = isqrt(2 << (2 * nbits))
    text = format(s2, "b")
    check(len(text) == nbits + 1 and text[0] == "1", "sqrt2 bits")
    ybits = [0] + [ord(ch) - 48 for ch in text[1:]]
    flips = [2 ** (k * k) for k in range(1, 5)]
    xbits = list(ybits)
    for t in flips:
        xbits[t] = 1 - xbits[t]
    off = [m for m in range(1, nbits + 1) if xbits[m] != ybits[m]]
    check(off == flips, "off-line positions are exactly the flips")
    pref = [[0] * (nbits + 1) for _ in range(4)]
    for m in range(1, nbits + 1):
        typ = 2 * xbits[m] + ybits[m]
        for t in range(4):
            pref[t][m] = pref[t][m - 1] + (1 if t == typ else 0)
    line_types = {0, 3}
    rows = []
    for lam in (Fraction(1, 2), Fraction(1), Fraction(7), Fraction(100)):
        defi = 0
        span = 0
        nwin = 0
        ycon = 0
        n = 16
        while True:
            end = fl((1 + lam) * n)
            if end > nbits:
                break
            cnt = [pref[t][end] - pref[t][n] for t in range(4)]
            s1 = set(t for t in range(4) if cnt[t] >= 1)
            s2set = set(t for t in range(4) if cnt[t] >= 2)
            check(s2set <= line_types, "multiplicity-2 columns stay on the line")
            if cnt[0] + cnt[2] == 0 or cnt[1] + cnt[3] == 0:
                ycon += 1
            if s1 <= line_types:
                defi += 1
            else:
                check(s1 >= line_types, "spanning window has both line points")
                span += 1
            nwin += 1
            n += 1
        for k in (2, 3, 4):
            t = flips[k - 1]
            end = fl((1 + lam) * t)
            if end <= nbits and (k == 4 or end < flips[k]):
                cnt = [pref[q][end] - pref[q][t] for q in range(4)]
                check(set(q for q in range(4) if cnt[q]) <= line_types, "late deficient window")
        check(ycon == 0, "every sqrt2 window contains both digits")
        rows.append("lambda=%s: %d windows (n=16..%d), sqrt2-projection spans in all; "
                    "X-window deficient %d, spanning %d" % (lam, nwin, n - 1, defi, span))
    for k in range(1, 4):
        check(flips[k] >= 8 * flips[k - 1] or k == 1, "flip ratio")
    deps = []
    fam22, _ = hyperplane_family(2, 2)
    totals = [pref[t][nbits] for t in range(4)]
    for a, c in fam22:
        dep = sum(totals[t] for t in range(4) if dot(a, (t >> 1, t & 1)) != c)
        deps.append(dep)
    check(min(deps) == 4, "minimum departures")
    emit("B5 x = sqrt2 with bits flipped at 2^(k^2) (k=1..4), X=(x,sqrt2), base 2, %d bits:" % nbits)
    for r in rows:
        emit("   " + r)
    emit("   no tested fixed-lambda window has an off-line column of multiplicity >= 2; every tested "
         "in-prefix window [t_k+1,(1+lambda)t_k] ending before the next flip is deficient; min departures "
         "over H(2,2) through %d = %d (log2 N = 17)"
         % (nbits, min(deps)))


# ===================================================================== section C


def section_c(e2, pi2, l22, n2):
    emit("[C] Addendum section 4: aligned digits of x+y and x")
    # Self-check dist_bounds across wide, integer-crossing, negative and degenerate intervals
    for lo, hi, p, exp_lo, exp_hi in (
        (2, 9, 3, 0, 4),      # [1/4, 9/8]: encloses 1 and 1/2
        (6, 9, 3, 0, 2),      # [3/4, 9/8]: encloses 1 only
        (2, 6, 3, 2, 4),      # [1/4, 3/4]: encloses 1/2 only
        (1, 3, 3, 1, 3),      # [1/8, 3/8]: strictly inside (0, 1/2)
        (-10, -9, 3, 1, 2),   # [-5/4, -9/8]: negative interval
        (4, 4, 3, 4, 4),      # [1/2, 1/2]: half-integer point
        (8, 8, 3, 0, 0),      # [1, 1]: integer point
        (0, 16, 3, 0, 4),     # [0, 2]: multi-period interval
    ):
        got_lo, got_hi = dist_bounds(lo, hi, p)
        check(got_lo == exp_lo and got_hi == exp_hi, "dist_bounds universal interval check")
    rows = []
    for b, nn, prec in ((2, n2, e2.prec), (10, 1200, 4 * 1216 + 192)):
        if b == 2:
            ee, pp, ll = e2, pi2, l22
        else:
            ee, pp, ll = euler_encl(prec), pi_encl(prec), ln2_encl(prec)
        y = pp * ll
        z = ee + y
        topx, dx = frac_digits(ee, b, nn)
        topz, dz = frac_digits(z, b, nn)
        fx = prefix_floors(topx, dx, b, nn)
        fz = prefix_floors(topz, dz, b, nn)
        heads = [fz[n] - fx[n] for n in range(nn + 1)]
        one = 1 << prec
        for n in range(nn + 1):
            big = b ** n
            check((heads[n] - 1) * one < y.lo * big and y.hi * big < (heads[n] + 1) * one,
                  "|b^n y - R_n| < 1")
        delta = [0] + [heads[n] - b * heads[n - 1] for n in range(1, nn + 1)]
        for n in range(1, nn + 1):
            check(delta[n] == dz[n] - dx[n] and -(b - 1) <= delta[n] <= b - 1, "signed difference")
        alphabet = sorted(set(delta[1:]))
        agree = [False] + [dz[m] == dx[m] for m in range(1, nn + 1)]
        disagree = sum(1 for m in range(1, nn + 1) if not agree[m])
        run = [0] * (nn + 2)
        for m in range(nn, 0, -1):
            run[m] = run[m + 1] + 1 if agree[m] else 0
        longest = 0
        nblock = 0
        for n in range(0, nn):
            if run[n + 1] and (n == 0 or not agree[n]):
                length = run[n + 1]
                if n + length >= nn:
                    continue
                big = b ** n
                _, upper = dist_bounds(y.lo * big, y.hi * big, prec)
                check(upper * b ** length < one, "agreement block forces ||b^n y|| < b^-L")
                longest = max(longest, length)
                nblock += 1
        blocks = []
        for k in range(1, 11):
            words = set(tuple(delta[i + 1:i + k + 1]) for i in range(0, nn - k + 1))
            blocks.append(len(words))
        # A2 residual identity at first repeats J(k)
        jrow = []
        for k in range(1, nn):
            seen = {}
            jk = -1
            i = -1
            for j in range(0, nn - k + 1):
                w = tuple(delta[j + 1:j + k + 1])
                if w in seen:
                    jk = j
                    i = seen[w]
                    break
                seen[w] = j
            if jk < 0:
                break
            need(i >= 0 and jk > i, "repeat found")
            pdiff = heads[jk] - heads[i]
            coef = b ** jk - b ** i
            lo_v = y.lo * coef - pdiff * one
            hi_v = y.hi * coef - pdiff * one
            check(max(abs(lo_v), abs(hi_v)) * b ** k < 2 * one, "A2 residual |(b^j-b^i)y-P|<2b^-k")
            check(len(seen) == jk, "first J(k) words distinct")
            jrow.append(jk)
        need(len(jrow) >= 4, "enough repeat lengths")
        # MuStarLE-type finite measurement on ||(b-1) b^n y||
        worst_k = 0
        worst_ns = []
        for n in range(0, nn + 1):
            big = (b - 1) * b ** n
            lower, upper = dist_bounds(y.lo * big, y.hi * big, prec)
            need(lower > 0, "positive distance")
            kk = 0
            while lower * b ** kk < one:
                kk += 1
            need(kk >= 1, "exponent positive since distance <= 1/2")
            check(lower * b ** kk >= one, "C1 lower endpoint at claimed exponent")
            check(upper * b ** (kk - 1) < one, "C1 upper endpoint at preceding exponent")
            if kk > worst_k:
                worst_k, worst_ns = kk, [n]
            elif kk == worst_k:
                worst_ns.append(n)
        rows.append((b, nn, alphabet, disagree, longest, nblock, blocks, jrow, worst_k, worst_ns))
    for b, nn, alphabet, disagree, longest, nblock, blocks, jrow, wk, wns in rows:
        emit("C1 base %d, x=e, y=pi*ln2, positions 1..%d: |b^n y-R_n|<1 and R_{n+1}-bR_n = "
             "d(x+y)-d(x) certified; signed alphabet %s; disagreements %d; %d agreement blocks, "
             "longest %d, each certified ||b^n y||<b^-L" % (b, nn, alphabet, disagree, nblock,
                                                             longest))
        emit("   distinct signed-difference words k=1..10: %s" % blocks)
        emit("   first-repeat offsets J(k) for k=1..%d (no repeat of length %d inside the prefix); "
             "each repeat certifies |(b^j-b^i)y-(R_j-R_i)| < 2b^-k: %s"
             % (len(jrow), len(jrow) + 1, jrow))
        emit("   max over n<=%d of min{k: ||(b-1)b^n y|| >= b^-k} = %d at n=%s "
             "(both endpoints certified at every n; finite measurement)"
             % (nn, wk, ",".join(str(x) for x in wns)))

    # C2. uniform in x and the exact identity sup_x agree_n(x, y) = A_b(n; y)
    prec = e2.prec
    nn = 1024
    y = pi2 * l22
    one = 1 << prec
    xs = (("e", e2), ("sqrt2", sqrt_encl(2, prec)), ("pi", pi2), ("1/3", Encl.exact(Fraction(1, 3), prec)),
          ("0", Encl.exact(0, prec)), ("ln2", l22), ("L2", liouville2_encl(prec)), ("-e", -e2))
    a_up = []
    a_lo = []
    for n in range(nn + 1):
        lower, upper = dist_bounds(y.lo << n, y.hi << n, prec)
        need(lower > 0, "positive distance")
        a_up.append(prec - lower.bit_length())
        a_lo.append(prec - upper.bit_length())
    npairs = 0
    best = 0
    for _, xe in xs:
        dx = frac_digits(xe, 2, nn)[1]
        dz = frac_digits(xe + y, 2, nn)[1]
        run = [0] * (nn + 2)
        for m in range(nn, 0, -1):
            run[m] = run[m + 1] + 1 if dx[m] == dz[m] else 0
        for n in range(0, nn):
            length = run[n + 1]
            if n + length >= nn:
                continue
            check(length <= a_up[n], "agreement <= A_b(n;y)")
            best = max(best, length)
            npairs += 1
    # sharpness: an x attaining A_b(n; y) at the largest certified values
    order = sorted(range(1, 600), key=lambda n: (-a_lo[n], n))[:4]
    srows = []
    for n in order:
        target = a_lo[n]
        lo_s = y.lo << n
        hi_s = y.hi << n
        k = (2 * lo_s + one) >> (prec + 1)
        need(k == (2 * hi_s + one) >> (prec + 1), "nearest integer certified")
        if lo_s >= k * one:
            xstar = Fraction(0)
            sign = "+"
        else:
            need(hi_s <= k * one, "sign of delta certified")
            gap = Fraction(1, 2 ** target) - Fraction(k * one - lo_s, one)
            need(gap > 0, "gap positive")
            xstar = (1 - gap * Fraction(1, 2)) * Fraction(1, 2 ** n)
            sign = "-"
        xe = Encl.exact(xstar, prec)
        dx = frac_digits(xe, 2, n + target + 2)[1]
        dz = frac_digits(xe + y, 2, n + target + 2)[1]
        got = 0
        while n + got + 1 <= n + target + 2 and dx[n + got + 1] == dz[n + got + 1]:
            got += 1
        check(got >= target and target <= a_up[n], "sup_x agree_n attained")
        srows.append("n=%d: A in [%d,%d], delta %s, constructed x agrees for %d digits"
                     % (n, target, a_up[n], sign, got))
    emit("C2 uniform in x: %d pairs (x,n), n<1024, for 8 values of x (e, sqrt2, pi, 1/3, 0, ln2, "
         "sum 2^-k!, -e) all satisfy agree_n(x,y) <= A_2(n;y)=max{L: ||2^n y||<2^-L}; longest %d"
         % (npairs, best))
    for r in srows:
        emit("   " + r)

    # C3. the (b-1)-free condition is weaker than MuStarLE when b >= 3
    t3 = [2 ** (k * k) for k in range(1, 4)]
    y3 = Fraction(1, 2) + sum(Fraction(1, 3 ** t) for t in t3)
    worst = Fraction(1)
    for n in range(0, 601):
        v = y3 * 3 ** n
        fr = v - fl(v)
        worst = min(worst, min(fr, 1 - fr))
    check(worst >= Fraction(1, 7), "||3^n y|| bounded below")
    # the omitted tail sum_{k>=4} 3^-t_k < 2*3^-65536 moves 3^n y by < 2*3^(600-65536)
    check((worst - Fraction(1, 7)) * 3 ** (65536 - 600) > 2, "margin covers the omitted tail")
    small = []
    for k in range(2):
        v = 2 * y3 * 3 ** t3[k]
        fr = v - fl(v)
        dist = min(fr, 1 - fr)
        check(dist * 3 ** (t3[k + 1] - t3[k]) <= 3, "||2*3^t y|| tiny")
        small.append(t3[k + 1] - t3[k])
    emit("C3 base 3, y=1/2+sum_k 3^-(2^(k^2)): min_{n<=600} ||3^n y|| = %s... > 1/7 (tail beyond "
         "t=512 accounted for), so sup_x agree_n(x,y) <= 1, while ||2*3^t y|| <= 3*3^-(t'-t) "
         "for (t,t') = (2,16),(16,512): gaps %s. Consistent with the note's proof that the window "
         "statement holds while MuStarLE 3 y 1 fails" % (dec(worst, 12), small))


# ===================================================================== section D


def padd(p, q):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, Fraction(0)) + v
        if r[k] == 0:
            del r[k]
    return r


def pscale(p, s):
    return {k: v * s for k, v in p.items() if v * s != 0}


def pmul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            r[k] = r.get(k, Fraction(0)) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}


def pvar(i, n):
    return {tuple(1 if j == i else 0 for j in range(n)): Fraction(1)}


def pconst(c, n):
    return {(0,) * n: Fraction(c)} if c else {}


def pderiv(p, i):
    r = {}
    for k, v in p.items():
        if k[i]:
            kk = tuple(x - 1 if j == i else x for j, x in enumerate(k))
            r[kk] = r.get(kk, Fraction(0)) + v * k[i]
    return {k: v for k, v in r.items() if v != 0}


def pdir(p, vec):
    out = {}
    for i, c in enumerate(vec):
        if c:
            out = padd(out, pscale(pderiv(p, i), Fraction(c)))
    return out


def section_d(e2, pi2):
    emit("[D] Addendum section 5: leading errors and exact cancellation")
    nv = 5  # variables E, P, a, c, r
    E, P, A, C, R = (pvar(i, nv) for i in range(nv))
    lhs = padd(pmul(padd(E, pmul(A, R)), padd(P, pmul(C, R))), pscale(pmul(E, P), -1))
    rhs = padd(pmul(padd(pmul(A, P), pmul(C, E)), R), pmul(pmul(A, C), pmul(R, R)))
    check(padd(lhs, pscale(rhs, -1)) == {}, "product leading-term identity")
    tests = []
    x, yv, zv = (pvar(i, 3) for i in range(3))
    xy = pmul(x, yv)
    for vec in ((1, 0, 0), (0, 1, 0), (1, 1, 0), (2, -3, 0)):
        tests.append(("XY", vec, pdir(xy, vec)))
    tests.append(("X-Y", (1, 1, 0), pdir(padd(x, pscale(yv, -1)), (1, 1, 0))))
    sq = pmul(padd(x, pscale(yv, -1)), padd(x, pscale(yv, -1)))
    tests.append(("(X-Y)^2", (1, 1, 0), pdir(sq, (1, 1, 0))))
    tests.append(("(X-Y)^2", (1, 0, 0), pdir(sq, (1, 0, 0))))
    xyz = pmul(xy, zv)
    tests.append(("XYZ", (1, -1, 2), pdir(xyz, (1, -1, 2))))
    tests.append(("XY-Z", (1, 1, 0), pdir(padd(xy, pscale(zv, -1)), (1, 1, 0))))
    expect_zero = {("X-Y", (1, 1, 0)), ("(X-Y)^2", (1, 1, 0))}
    parts = []
    for name, vec, der in tests:
        check((der == {}) == ((name, vec) in expect_zero), "directional derivative " + name)
        parts.append("%s along %s: %s" % (name, vec, "ZERO (cancels)" if der == {} else "nonzero"))
    emit("D1 (e+ar)(pi+cr)-e*pi = (a*pi+c*e)r + ac r^2 exactly; directional derivatives: "
         + "; ".join(parts))

    # D2. enclosure check of the leading coefficient for e_n = sum 1/k!, pi_n = p + c r_n
    elo, ehi = e2.frac_lo(), e2.frac_hi()
    plo, phi = pi2.frac_lo(), pi2.frac_hi()
    rows = []
    for n in (10, 20, 40, 80):
        fact = 1
        en = Fraction(0)
        for k in range(n + 1):
            if k:
                fact *= k
            en += Fraction(1, fact)
        rinv = fact * (n + 1)
        check((elo - en) * rinv > 1 and (ehi - en) * rinv < 1 + Fraction(2, n + 2), "e_n error")
        check((phi - plo) * rinv * rinv < 1, "pi enclosure finer than r_n^2")
        for cc in (Fraction(1), Fraction(-2, 3)):
            pin = plo + cc * Fraction(1, rinv)
            q_lo = (en * pin - ehi * phi) * rinv
            q_hi = (en * pin - elo * plo) * rinv
            t_lo = -phi + cc * (elo if cc > 0 else ehi)
            t_hi = -plo + cc * (ehi if cc > 0 else elo)
            bound = Fraction(8, n + 2)
            check(q_hi - t_lo <= bound and t_hi - q_lo <= bound, "leading coefficient a*pi+c*e")
            check(t_hi < 0, "leading coefficient nonzero (negative)")
        rows.append(n)
    emit("D2 e_n=sum_{k<=n}1/k!, r_n=1/(n+1)!, pi_n=pi+c r_n+O(r_n^2), c in {1,-2/3}: "
         "(e_n pi_n - e pi)/r_n lies within 8/(n+2) of -pi+c*e for n in %s (enclosures)" % rows)

    # D3. exact cancellation with transcendental coefficients
    ok = 0
    for ev, pv in ((elo, plo), (Fraction(2718, 1000), Fraction(314159, 100000))):
        for n in (3, 7, 15):
            r = Fraction(1, n * n + 1)
            en = ev * (1 + r)
            pn = pv * recip(1 + r)
            check(en * pn - ev * pv == 0, "exact cancellation")
            a_coef, c_coef = ev, -pv
            check(a_coef * pv + c_coef * ev == 0, "leading coefficient vanishes")
            check((pn - pv) * recip(r) - c_coef == pv * r * recip(1 + r), "pi_n expansion")
            ok += 1
    emit("D3 e_n=e(1+r), pi_n=pi/(1+r): e_n pi_n = e pi exactly (%d exact instances); "
         "coefficients a=e, c=-pi are not algebraic and a*pi+c*e=0" % ok)

    # D4. varying coefficients: convergents of e/pi make a*pi+c*e small
    qlo = elo * recip(phi)
    qhi = ehi * recip(plo)
    def cf(q, nterms):
        out = []
        for _ in range(nterms):
            a = fl(q)
            out.append(a)
            q = q - a
            if q == 0:
                break
            q = recip(q)
        return out
    c1 = cf(qlo, 40)
    c2 = cf(qhi, 40)
    common = []
    for u, v in zip(c1, c2):
        if u != v:
            break
        common.append(u)
    common = common[:-1]
    need(len(common) >= 12, "enough certified partial quotients")
    h0, h1, k0, k1 = 0, 1, 1, 0
    drows = []
    for idx, a in enumerate(common):
        h0, h1 = h1, a * h1 + h0
        k0, k1 = k1, a * k1 + k0
        if idx in (4, 8, 12, 16) and idx < len(common):
            upper = max(abs(h1 * plo - k1 * ehi), abs(h1 * phi - k1 * elo))
            m = 0
            while upper * 10 ** (m + 1) <= 1:
                m += 1
            check(upper > 0 and upper * 10 ** m < 1, "convergent bound |h pi - k e| < 10^-m")
            drows.append("q=%d: |%d*pi-%d*e| < 10^-%d" % (k1, h1, k1, m))
    emit("D4 convergents p/q of e/pi (certified partial quotients %s...): %s"
         % (common[:8], "; ".join(drows)))


# ===================================================================== main


def main():
    nodes = ast_self_check()
    emit("Phase 65 Schanuel addendum: joint digits, MuStarLE windows, exact cancellation")
    emit("Evidence label: Finite certificate. Finite digit statistics are finite measurements.")
    n2 = 4096
    ext = 1024
    prec = n2 + ext + 192
    e2 = euler_encl(prec)
    pi2 = pi_encl(prec)
    l22 = ln2_encl(prec)
    published_check("e", e2, 2, "71828182845904523536028747135266249775724709369995")
    published_check("pi", pi2, 3, "14159265358979323846264338327950288419716939937510")
    published_check("ln2", l22, 0, "69314718055994530941723212145817656807550013436025")
    published_check("sqrt2", sqrt_encl(2, prec), 1,
                    "41421356237309504880168872420969807856967187537694")
    emit("Constants: e (factorial series), pi (Machin), ln2 (sum 1/(k 2^k)), sqrt2 (isqrt) "
         "enclosed at 2^-%d; first 50 decimals match published expansions" % prec)
    section_a(e2, pi2, l22, n2, ext)
    section_b()
    section_c(e2, pi2, l22, n2)
    section_d(e2, pi2)
    emit("AST self-check: %d nodes; no float/complex literal, true division, assert, "
         "negative literal exponent or banned name" % nodes)
    emit("TOTAL: %d exact checks passed" % COUNT[0])
    sys.stdout.buffer.write(("\n".join(LINES) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
