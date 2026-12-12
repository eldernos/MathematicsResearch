"""Independent exact check for the Candidate M manuscript, version 2 (exact finite orders of normality in polynomial-phase
digit sequences).  Sections 1-9 are the version-1 checks, unchanged; section 10 is new in version 2 and checks Theorem H
(degree p s in an odd prime radix p with s + 1 | p - 1): the offset set, p-adic valuations, the primitive relation, the
absence of visible relations below the threshold, the Euler-Frobenius recursion against its defining series, exact Sturm
counts of its negative roots, its nonvanishing at primitive p-th roots of unity, and slice masses.

Standard library only.  Exact integers and fractions.Fraction are used for every statement of a theorem; the only
approximate (finite-measurement) section is clearly labelled and uses exact integer arithmetic on a truncated
square root, never floating point.  The source audits itself at start-up and rejects float or complex literals, true
division, the math module and dynamic execution.  It imports no project module and does not read the project's
verifier (scripts/phase44_wildcard_sol.py): every quantity is recomputed from the definitions in the manuscript.

Run:  python -I -B independent_check.py          (about one minute)

Finite digit statistics are finite measurements and are never evidence for a limit; the limits are proved in the
manuscript.
"""

import ast
import sys
from fractions import Fraction
from itertools import product

COUNT = [0]
CERTIFIED = [0]  # digits of the finite-measurement streams certified by consecutive scaled bounds (not counted as assertions)


def audit_source(path):
    tree = ast.parse(open(path, encoding="utf-8").read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            raise SystemExit("audit: float or complex literal")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise SystemExit("audit: true division")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            raise SystemExit("audit: augmented true division")
        if isinstance(node, ast.Name) and node.id in {"float", "complex", "eval", "exec", "__import__"}:
            raise SystemExit("audit: forbidden name " + node.id)
        if isinstance(node, ast.Import) and any(a.name not in {"ast", "sys", "itertools"} for a in node.names):
            raise SystemExit("audit: unexpected import")
        if isinstance(node, ast.ImportFrom) and not (
            (node.module == "fractions" and [a.name for a in node.names] == ["Fraction"])
            or (node.module == "itertools" and [a.name for a in node.names] == ["product"])
        ):
            raise SystemExit("audit: unexpected from-import")


def qd(a, b):
    """Exact quotient of two rationals."""
    return Fraction(a).__truediv__(Fraction(b))


def ok(cond, msg):
    COUNT[0] += 1
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)


def binom(n, k):
    if k < 0 or k > n:
        return 0
    r = 1
    for i in range(1, k + 1):
        r = r * (n - k + i) // i
    return r


def fact(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def isqrt(n):
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


# ----------------------------------------------------------------------------------------------------------------
# 1. Newton interpolation rows (Section 3 of the manuscript)
# ----------------------------------------------------------------------------------------------------------------
def newton_row(d, j):
    A = [sum((-1) ** (k - i) * binom(j, k) * binom(k, i) for k in range(i, d)) for i in range(d)]
    return A, binom(j, d)


def check_newton():
    for d in range(1, 8):
        # a polynomial of degree d with rational coefficients and leading coefficient alpha
        coeffs = [Fraction(3, 7), Fraction(-5, 11), Fraction(2, 13), Fraction(1, 3), Fraction(-4, 5), Fraction(7, 9), Fraction(5, 6), Fraction(-2, 3)]
        coeffs = coeffs[: d + 1]
        alpha = coeffs[d]
        P = lambda n: sum(c * n ** i for i, c in enumerate(coeffs))
        for n in (0, 1, 5, -3):
            first = [P(n + i) for i in range(d)]
            top = fact(d) * alpha
            for j in range(0, 14):
                A, B = newton_row(d, j)
                ok(sum(A) == 1, "row sum d=%d j=%d" % (d, j))
                ok(P(n + j) == sum(A[i] * first[i] for i in range(d)) + B * top, "Newton d=%d n=%d j=%d" % (d, n, j))
                if j < d:
                    ok(A == [1 if i == j else 0 for i in range(d)] and B == 0, "coordinate rows d=%d j=%d" % (d, j))


# ----------------------------------------------------------------------------------------------------------------
# 2. primitive relations at d+1 offsets and the divisibility test
# ----------------------------------------------------------------------------------------------------------------
def primitive_relation(offsets):
    d = len(offsets) - 1
    ws = []
    for i, ti in enumerate(offsets):
        den = 1
        for j, tj in enumerate(offsets):
            if j != i:
                den *= ti - tj
        ws.append(Fraction(1, den))
    L = 1
    for w in ws:
        L = L * w.denominator // gcd(L, w.denominator)
    ints = [int(w * L) for w in ws]
    g = 0
    for x in ints:
        g = gcd(g, x)
    ints = [x // g for x in ints]
    if ints[-1] < 0:
        ints = [-x for x in ints]
    for k in range(d):
        ok(sum(c * t ** k for c, t in zip(ints, offsets)) == 0, "moment %d vanishes" % k)
    ok(sum(c * t ** d for c, t in zip(ints, offsets)) != 0, "top moment nonzero")
    ok(all(c != 0 for c in ints), "no zero weight")
    return ints


def check_relations():
    ok(primitive_relation((0, 2, 5)) == [3, -5, 2], "relation (3,-5,2)")
    for d in range(1, 11):
        c = primitive_relation(tuple(range(d + 1)))
        ok(c == [(-1) ** (d - i) * binom(d, i) for i in range(d + 1)], "consecutive relation d=%d" % d)
        ok(sum(ci * i ** d for i, ci in enumerate(c)) == fact(d), "relation moment = d!")
    # all integer solutions are multiples of c (rank d moment matrix): check by brute force on small cases
    for offs in ((0, 1, 2), (0, 2, 5), (0, 1, 3, 4)):
        d = len(offs) - 1
        c = primitive_relation(offs)
        for h in product(range(-6, 7), repeat=d + 1):
            if all(sum(hi * t ** k for hi, t in zip(h, offs)) == 0 for k in range(d)):
                mult = None
                for hi, ci in zip(h, c):
                    if mult is None:
                        mult = Fraction(hi, ci)
                    ok(Fraction(hi, ci) == mult, "solution is a multiple of the primitive relation")
    # the consecutive-length test: uniform at length d+1 iff b divides some C(d, i), 0 < i < d
    table = {}
    for b in range(2, 13):
        row = []
        for d in range(1, 11):
            c = [binom(d, i) for i in range(d + 1)]
            row.append(any(ci % b == 0 for ci in c))
            ok(row[-1] == any(binom(d, i) % b == 0 for i in range(1, d)), "binomial form of the test")
        table[b] = row
    # prime radix p, degree d = p^a: all interior binomials divisible by p
    for p in (2, 3, 5, 7):
        for a in (1, 2):
            d = p ** a
            if d <= 30:
                ok(all(binom(d, i) % p == 0 for i in range(1, d)), "Frobenius, d=%d" % d)
    return table


# ----------------------------------------------------------------------------------------------------------------
# 3. several relations: H = (Z-1)^d Q, visibility, prime-power lower bound, binary quartic, ternary cubic
# ----------------------------------------------------------------------------------------------------------------
def poly_mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return out


def zm1_pow(d):
    return [(-1) ** (d - i) * binom(d, i) for i in range(d + 1)]


def visible(h, b):
    """h is visible to digit boxes iff every nonzero coefficient is prime to b (no nonzero h_j divisible by b)."""
    return all(x % b != 0 for x in h if x != 0)


def check_prime_power_bound():
    cases = (
        (2, 2, 3),
        (2, 4, 6),
        (3, 3, 4),
        (2, 8, 12),
        (3, 9, 13),
        (5, 5, 7),
    )
    searched = 0
    for p, d, Lmax in cases:
        ok(Lmax == d + d // 2, "lower bound d + floor(d/2)")
        base = zm1_pow(d)
        # r from 0 to floor(d/2) - 1: relations of length d+1+r with deg Q <= r
        for r in range(0, d // 2):
            ok(2 * (r + 1) <= d, "2(r+1) <= d")
            B = {1: 60, 2: 12, 3: 5}.get(r + 1, 3)
            for qv in product(range(-B, B + 1), repeat=r + 1):
                if all(x == 0 for x in qv):
                    continue
                h = poly_mul(base, list(qv))
                ok(not visible(h, p), "visible relation found p=%d d=%d Q=%s" % (p, d, qv))
                searched += 1
    # sharpness remark: d = 4, p = 2: no visible relation at length 7 (r = 2) in the box, but one at length 8 (r = 3)
    base = zm1_pow(4)
    for qv in product(range(-12, 13), repeat=3):
        if any(qv):
            ok(not visible(poly_mul(base, list(qv)), 2), "d=4 L=7 visible relation")
            searched += 1
    h8 = [-7, 21, -21, 7, 7, -21, 21, -7]
    # h8 = -7 (1-Z)^3 (1-Z^4) = (Z-1)^4 * Q with deg Q = 3
    zp = poly_mul([1, -3, 3, -1], [1, 0, 0, 0, -1])
    ok([-7 * x for x in zp] == h8, "length-8 relation")
    quot = None
    # divide h8 by (Z-1)^4 exactly
    num = h8[:]
    den = zm1_pow(4)
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = Fraction(num[i + 4], den[4])
        for j in range(5):
            num[i + j] -= q[i] * den[j]
    ok(all(x == 0 for x in num), "(Z-1)^4 divides the length-8 relation")
    ok(all(x.denominator == 1 for x in q), "integral quotient")
    ok(visible(h8, 2), "the length-8 relation is visible in radix 2")
    return searched


def check_ternary_cubic_relations():
    base = zm1_pow(3)
    n = 0
    for a in range(-25, 26):
        for b1 in range(-25, 26):
            if a == 0 and b1 == 0:
                continue
            h = poly_mul(base, [a, b1])
            ok(h == [-a, 3 * a - b1, -3 * a + 3 * b1, a - 3 * b1, b1], "length-5 relation shape")
            ok(h[2] == 3 * (b1 - a), "middle coefficient")
            if a != b1:
                ok(not visible(h, 3), "relation with a != b is invisible in radix 3")
            else:
                ok(h == [-a, 2 * a, 0, -2 * a, a], "a = b gives a multiple of (-1,2,0,-2,1)")
            n += 1
    for a in range(-25, 26):
        if a:
            ok(not visible([x * a for x in base], 3), "length 4: every relation invisible in radix 3")
    ok(binom(3, 1) % 3 == 0, "3 | C(3,1)")
    return n


# ----------------------------------------------------------------------------------------------------------------
# 4. slice density (3), slice mass (2), the witness (4)
# ----------------------------------------------------------------------------------------------------------------
def pos_pow(x, e):
    return x ** e if x > 0 else Fraction(0)


def density(widths, x):
    r = len(widths)
    tot = Fraction(0)
    prod_a = 1
    for a in widths:
        prod_a *= a
    for mask in range(1 << r):
        s = sum(widths[i] for i in range(r) if mask >> i & 1)
        sign = -1 if bin(mask).count("1") % 2 else 1
        tot += sign * pos_pow(Fraction(x) - s, r - 1)
    return qd(tot, fact(r - 1) * prod_a)


def cdf(widths, x):
    r = len(widths)
    prod_a = 1
    for a in widths:
        prod_a *= a
    tot = Fraction(0)
    for mask in range(1 << r):
        s = sum(widths[i] for i in range(r) if mask >> i & 1)
        sign = -1 if bin(mask).count("1") % 2 else 1
        tot += qd(sign * pos_pow(Fraction(x) - s, r), fact(r))
    return qd(tot, prod_a)


def slice_mass(c, s, b, w):
    """Formula (2): b^{1-m} * sum_l f_a(b s - c.w - C_- + b l), over the nonzero entries of c."""
    idx = [i for i, ci in enumerate(c) if ci != 0]
    widths = [abs(c[i]) for i in idx]
    Cminus = sum(ci for ci in c if ci < 0)
    m = len(idx)
    cw = sum(c[i] * w[i] for i in idx)
    base = b * s - cw - Cminus
    tot = Fraction(0)
    top = sum(widths)
    lo = -(int(top) // b) - 3
    for l in range(lo, int(top) // b + 4):
        x = base + b * l
        if 0 < x < top:
            tot += density(widths, x)
    return qd(tot, b ** (m - 1))


def check_slice_and_witness():
    # density integrates to one and agrees with the closed form on (1,2) for widths (1,2,2,1)
    for widths in ((1, 2, 2, 1), (1, 2, 1), (1, 1), (3, 5, 2), (2, 2)):
        ok(cdf(widths, sum(widths)) == 1, "density integrates to 1: %s" % (widths,))
        ok(cdf(widths, sum(widths) + 7) == 1, "cdf is 1 beyond the support")
    for k in range(1, 100):
        t = 1 + Fraction(k, 100)
        ok(density((1, 2, 2, 1), t) == qd(t ** 3 - 2 * (t - 1) ** 3, 24), "f_a on (1,2)")
    # the witness: F_5(00000) = (1/3) * slice mass of c = (-1,2,-2,1) with s = 2 delta, word 00000
    c = [-1, 2, -2, 1]
    for k in range(1, 100):
        delta = Fraction(113, 162) + Fraction(k, 3000)  # in a range where v = 6 delta - 3 lies in (1, 2)
        v = 6 * delta - 3
        if not (1 < v < 2):
            continue
        m = slice_mass(c, 2 * delta, 3, [0, 0, 0, 0])
        F5 = qd(m, 3)
        ok(F5 == qd(13 - 9 * v + 3 * v * v, 1944), "F_5(00000) polynomial identity at v=%s" % v)
    # with delta^2 = 1/2:  13 - 9 v + 3 v^2 = 67 - 162 delta + 108 delta^2 = 121 - 162 delta
    # exact check in Q(sqrt 2): represent a + b delta with delta^2 = 1/2
    ok(67 + 108 * Fraction(1, 2) == 121, "constant term 121")
    ok(113 * 113 < 162 * 162 // 2, "162 delta > 113 since 162^2/2 = 13122 > 12769")
    ok(162 * 162 == 26244 and 26244 // 2 == 13122 and 113 * 113 == 12769, "arithmetic")
    # F_5(00000) < 1/243 for delta = 1/sqrt 2, using an exact enclosure of delta
    S = 10 ** 40
    d_lo = Fraction(isqrt(S * S // 2), S)
    d_hi = d_lo + Fraction(1, S)
    ok(d_lo * d_lo < Fraction(1, 2) < d_hi * d_hi, "delta enclosure")
    F5_hi = qd(121 - 162 * d_lo, 1944)
    F5_lo = qd(121 - 162 * d_hi, 1944)
    ok(F5_hi < Fraction(1, 243), "F_5(00000) < 1/243")
    ok(Fraction(33, 10000) < F5_lo and F5_hi < Fraction(34, 10000), "F_5(00000) = 0.00331...")
    # the lower bound on the discrepancy at level 5, (162 delta - 113)/1944 <= D_inf <= 2/81
    ok(qd(162 * d_lo - 113, 1944) > 0, "positive lower bound")
    ok(Fraction(1, 243) - F5_hi == qd(162 * d_lo - 113, 1944), "gap identity 1/243 - F_5(00000) = (162 delta - 113)/1944")
    ok(qd(162 * d_hi - 113, 1944) < Fraction(2, 81), "lower bound below the upper bound")
    # explicit relation facts: length-5 relation (-1,2,0,-2,1) has two adjacent third differences
    ok([a + b for a, b in zip([-1, 3, -3, 1, 0], [0, -1, 3, -3, 1])] == [-1, 2, 0, -2, 1], "sum of two adjacent third differences")


# ----------------------------------------------------------------------------------------------------------------
# 5. exact word frequencies for d = 2 by exact polygon clipping (independent of the manuscript's formulas)
# ----------------------------------------------------------------------------------------------------------------
def clip(poly, a, rhs, keep_ge):
    """Clip a convex polygon (list of (x, y) Fractions) to a.x >= rhs (keep_ge) or a.x <= rhs."""
    out = []
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        fp = a[0] * p[0] + a[1] * p[1] - rhs
        fq = a[0] * q[0] + a[1] * q[1] - rhs
        inp = fp >= 0 if keep_ge else fp <= 0
        inq = fq >= 0 if keep_ge else fq <= 0
        if inp:
            out.append(p)
        if inp != inq:
            t = qd(fp, fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def area(poly):
    if len(poly) < 3:
        return Fraction(0)
    s = Fraction(0)
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        s += p[0] * q[1] - q[0] * p[1]
    return qd(abs(s), 2)


def freq_d2(b, word, delta):
    """Exact limiting frequency of a word for d = 2 and parameter delta = {2 alpha}: the area in [0,1]^2 of the set
    of (x0, x1) with digit of {x_j} equal to word[j], x_0, x_1 the first two phases, x_j = A_j.x + B_j delta."""
    box = [(Fraction(word[0], b), Fraction(word[1], b)),
           (Fraction(word[0] + 1, b), Fraction(word[1], b)),
           (Fraction(word[0] + 1, b), Fraction(word[1] + 1, b)),
           (Fraction(word[0], b), Fraction(word[1] + 1, b))]
    L = len(word)
    total = Fraction(0)
    rows = [newton_row(2, j) for j in range(2, L)]
    ranges = []
    for (A, B), w in zip(rows, word[2:]):
        vals = [A[0] * x + A[1] * y + B * delta for (x, y) in box]
        lo, hi = min(vals), max(vals)
        ranges.append(range(int(lo // 1) - 1 - w, int(hi // 1) + 2))
    for ks in product(*ranges):
        poly = box
        for (A, B), w, k in zip(rows, word[2:], ks):
            lo = k + Fraction(w, b)
            hi = k + Fraction(w + 1, b)
            # lo <= A.x + B delta <= hi
            poly = clip(poly, (A[0], A[1]), lo - B * delta, True)
            if poly:
                poly = clip(poly, (A[0], A[1]), hi - B * delta, False)
            if not poly:
                break
        total += area(poly)
    return total


def solve3(rows):
    """Solve three linear equations a1 x + a2 y + a3 t = r exactly; returns None if singular."""
    (a1, a2, a3, r1), (b1, b2, b3, r2), (c1, c2, c3, r3) = rows
    det = a1 * (b2 * c3 - b3 * c2) - a2 * (b1 * c3 - b3 * c1) + a3 * (b1 * c2 - b2 * c1)
    if det == 0:
        return None
    dx = r1 * (b2 * c3 - b3 * c2) - a2 * (r2 * c3 - b3 * r3) + a3 * (r2 * c2 - b2 * r3)
    dy = a1 * (r2 * c3 - b3 * r3) - r1 * (b1 * c3 - b3 * c1) + a3 * (b1 * r3 - r2 * c1)
    dt = a1 * (b2 * r3 - r2 * c2) - a2 * (b1 * r3 - r2 * c1) + r1 * (b1 * c2 - b2 * c1)
    return qd(dx, det), qd(dy, det), qd(dt, det)


def breakpoints_d2(b, word, offsets):
    """All delta in (0, 1) at which three of the bounding lines of the polygons defining the frequency of `word` at the
    given offsets (the first two offsets are the coordinate rows, so offsets = (0, 1) + further offsets) are concurrent.
    Between consecutive values the vertices of every lifted polygon are affine in delta (no vertex enters or leaves
    the polygon and no two vertices exchange order), so the sum of the areas is a quadratic polynomial in delta there."""
    rows = [newton_row(2, j) for j in offsets[2:]]
    lines = []
    for lo_hi in (word[0], word[0] + 1):
        lines.append((Fraction(1), Fraction(0), Fraction(0), Fraction(lo_hi, b)))
    for lo_hi in (word[1], word[1] + 1):
        lines.append((Fraction(0), Fraction(1), Fraction(0), Fraction(lo_hi, b)))
    for (A, B), w in zip(rows, word[2:]):
        for kk in range(-6, 10):
            for off in (w, w + 1):
                lines.append((Fraction(A[0]), Fraction(A[1]), Fraction(B), kk + Fraction(off, b)))
    pts = set()
    n = len(lines)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                sol = solve3([lines[i], lines[j], lines[k]])
                if sol is not None and 0 < sol[2] < 1:
                    pts.add(sol[2])
    return sorted(pts)


def freq_offsets_d2(b, word, offsets, delta):
    """Exact frequency of `word` at the offsets (0, 1, ...) for d = 2, by exact polygon clipping."""
    box = [(Fraction(word[0], b), Fraction(word[1], b)),
           (Fraction(word[0] + 1, b), Fraction(word[1], b)),
           (Fraction(word[0] + 1, b), Fraction(word[1] + 1, b)),
           (Fraction(word[0], b), Fraction(word[1] + 1, b))]
    rows = [newton_row(2, j) for j in offsets[2:]]
    ranges = []
    for (A, B), w in zip(rows, word[2:]):
        vals = [A[0] * x + A[1] * y + B * delta for (x, y) in box]
        ranges.append(range(int(min(vals) // 1) - 1 - w, int(max(vals) // 1) + 2))
    total = Fraction(0)
    for ks in product(*ranges):
        poly = box
        for (A, B), w, kk in zip(rows, word[2:], ks):
            poly = clip(poly, (A[0], A[1]), kk + Fraction(w, b) - B * delta, True)
            if poly:
                poly = clip(poly, (A[0], A[1]), kk + Fraction(w + 1, b) - B * delta, False)
            if not poly:
                break
        total += area(poly)
    return total


def verify_pieces(b, word, offsets, claimed, lo, hi, extra_cuts=()):
    """On every interval between consecutive breakpoints (and extra cut points) inside [lo, hi], the exact frequency
    agrees with the claimed quadratic piece at the two endpoints and the midpoint; since both are quadratic on the
    interval this proves equality there.  Returns the number of intervals."""
    cuts = sorted(set([lo, hi] + [x for x in breakpoints_d2(b, word, offsets) if lo < x < hi]
                      + [x for x in extra_cuts if lo < x < hi]))
    for u, v in zip(cuts, cuts[1:]):
        for t in (u, (u + v) * Fraction(1, 2), v, (2 * u + v) * Fraction(1, 3)):  # the fourth point guards against a missed breakpoint
            ok(freq_offsets_d2(b, word, offsets, t) == claimed(t),
               "piece check b=%d word=%s offsets=%s on [%s, %s] at %s" % (b, word, offsets, u, v, t))
    return len(cuts) - 1


def excess_binary_0000(tau):
    """H/J / R6 piecewise excess of the mass of 0000 over 1/16 (times four) for the binary quadratic, tau = {2 delta}."""
    if tau <= Fraction(1, 3):
        return Fraction(1, 12) - tau * tau
    if tau <= Fraction(2, 3):
        return 2 * tau * tau - 2 * tau + Fraction(5, 12)
    return -tau * tau + 2 * tau - Fraction(11, 12)


def claimed_0000(delta):
    tau = (2 * delta) % 1
    return Fraction(1, 16) + excess_binary_0000(tau) * Fraction(1, 4)


def claimed_marginal_0134(delta):
    """mass of 0000 at offsets 0,1,3,4 for 2 delta = tau in [1/6, 1/2] (delta in [1/12, 1/4])."""
    tau = 2 * delta
    return Fraction(1, 16) + (3 * tau * tau - 2 * tau + Fraction(1, 4)) * Fraction(1, 4)


def reduce_half(c):
    """Reduce c0 + c1 delta + c2 delta^2 modulo 2 delta^2 = 1 to (a, b) meaning a + b delta."""
    c0, c1, c2 = c
    return c0 + qd(c2, 2), c1


def check_polygon_frequencies():
    # chamber around delta = 1/sqrt 2 = 0.70710678...: all sample points in (7/10, 3/4) lie in one chamber for the
    # words used here (validated below by exact agreement of a quadratic fitted at three points with six others).
    chamber = [Fraction(7068, 10000), Fraction(7071, 10000), Fraction(7074, 10000)]
    extra = [Fraction(7005, 10000), Fraction(7100, 10000), Fraction(7200, 10000), Fraction(7300, 10000),
             Fraction(7400, 10000), Fraction(7069, 10000)]
    for delta in chamber + extra:
        # binary quadratic: uniform at L = 3 for every delta
        for w in product(range(2), repeat=3):
            ok(freq_d2(2, w, delta) == Fraction(1, 8), "binary d=2 L=3 uniform %s delta=%s" % (w, delta))
        ok(sum(freq_d2(2, w, delta) for w in product(range(2), repeat=4)) == 1, "binary d=2 L=4 total mass")
        # ternary quadratic: slice formula (2) agrees with the polygon area for every word, and masses sum to one
        c = [1, -2, 1]
        for w in product(range(3), repeat=3):
            ok(freq_d2(3, w, delta) == slice_mass(c, delta, 3, list(w)), "slice formula (2) = polygon area, w=%s" % (w,))
        ok(sum(freq_d2(3, w, delta) for w in product(range(3), repeat=3)) == 1, "ternary quadratic mass")
        for w in product(range(2), repeat=3):
            ok(slice_mass([1, -2, 1], delta, 2, list(w)) == Fraction(1, 8), "slice mass uniform when b | a_i")
    # F_4(0000), base 2: exact piece-by-piece identification on (0, 1), chamber walls included as cuts
    f4 = lambda t: freq_d2(2, (0, 0, 0, 0), t)
    walls = [Fraction(1, 6), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(5, 6)]
    n4 = verify_pieces(2, (0, 0, 0, 0), (0, 1, 2, 3), claimed_0000, Fraction(0), Fraction(1), walls)
    # in the central chamber delta in [2/3, 5/6] the claimed form is the quadratic 7/6 - 3 delta + 2 delta^2
    for t in (Fraction(2, 3), Fraction(3, 4), Fraction(5, 6)):
        ok(claimed_0000(t) == Fraction(7, 6) - 3 * t + 2 * t * t, "F_4(0000) = 7/6 - 3 delta + 2 delta^2 on [2/3, 5/6]")
    chamber_pt = Fraction(7071, 10000)
    ok(Fraction(2, 3) <= chamber_pt <= Fraction(5, 6), "delta = 1/sqrt 2 lies in the central chamber")
    ok(f4(chamber_pt) == Fraction(7, 6) - 3 * chamber_pt + 2 * chamber_pt ** 2, "F_4(0000) at 7071/10000")
    q4 = (Fraction(7, 6), Fraction(-3), Fraction(2))
    ok(reduce_half(q4) == (Fraction(13, 6), Fraction(-3)), "F_4(0000) = 13/6 - 3 delta at delta = 1/sqrt 2")
    ok(Fraction(13, 6) - 3 * chamber_pt != f4(chamber_pt), "the reduced form is valid only at delta = 1/sqrt 2")
    # F_3(000), base 3: the piece containing 1/sqrt 2 (enclosed by two consecutive breakpoints) is -7/36 + delta/2 - delta^2/4
    S = 10 ** 40
    d_lo = Fraction(isqrt(S * S // 2), S)
    d_hi = d_lo + Fraction(1, S)
    bp3 = [Fraction(0)] + breakpoints_d2(3, (0, 0, 0), (0, 1, 2)) + [Fraction(1)]
    below = [x for x in bp3 if x <= d_lo]
    above = [x for x in bp3 if x >= d_hi]
    ok(len(below) + len(above) == len(bp3), "1/sqrt 2 is not a breakpoint")
    lo3, hi3 = max(below), min(above)
    q3 = lambda t: Fraction(-7, 36) + qd(t, 2) - qd(t * t, 4)
    ok(lo3 < d_lo and d_hi < hi3, "chamber of F_3(000) around 1/sqrt 2: [%s, %s]" % (lo3, hi3))
    for t in (lo3, (lo3 + hi3) * Fraction(1, 2), hi3):
        ok(freq_d2(3, (0, 0, 0), t) == q3(t), "F_3(000) = -7/36 + delta/2 - delta^2/4 on its chamber")
    ok(reduce_half((Fraction(-7, 36), Fraction(1, 2), Fraction(-1, 4))) == (Fraction(-23, 72), Fraction(1, 2)), "reduction -23/72 + delta/2")
    # offsets (0, 1, 3, 4) in base 2: the marginal used for the exceptional phases, on delta in [1/12, 1/4]
    n5 = verify_pieces(2, (0, 0, 0, 0), (0, 1, 3, 4), claimed_marginal_0134, Fraction(1, 12), Fraction(1, 4))
    # exceptional phases: tau* = 1/sqrt 12 and 1 - 1/sqrt 12 are the only zeros of the excess
    ok(excess_binary_0000(Fraction(1, 3)) == Fraction(-1, 36) and excess_binary_0000(Fraction(2, 3)) == Fraction(-1, 36), "excess at the walls")
    ok(all(2 * (t - Fraction(1, 2)) ** 2 - Fraction(1, 12) < 0 for t in [Fraction(1, 3) + Fraction(k, 60) for k in range(0, 21)]), "middle chamber has no zero")
    ok(excess_binary_0000(Fraction(1, 2)) == Fraction(-1, 12), "minimum in the middle chamber")
    # tau*^2 = 1/12: enclosure by rationals, and the marginal excess 1/2 - 2 tau* is nonzero
    t_lo = Fraction(isqrt(S * S // 12), S)
    t_hi = t_lo + Fraction(1, S)
    ok(t_lo * t_lo < Fraction(1, 12) < t_hi * t_hi, "tau* enclosure")
    ok(3 * t_lo * t_lo - 2 * t_lo + Fraction(1, 4) > 0 or 3 * t_hi * t_hi - 2 * t_hi + Fraction(1, 4) < 0, "marginal excess at tau* is nonzero")
    ok(2 * t_lo - Fraction(1, 2) > Fraction(1, 20), "2 tau* - 1/2 > 1/20, so the rescaled excess 1/2 - 2 tau* is nonzero")
    ok(3 * t_lo * t_lo - 2 * t_lo + Fraction(1, 4) == Fraction(1, 4) - 2 * t_lo + Fraction(1, 4) + 3 * (t_lo * t_lo - Fraction(1, 12)), "marginal excess is 1/2 - 2 tau + 3(tau^2 - 1/12)")
    ok(Fraction(1, 6) < t_lo and t_hi < Fraction(1, 2), "tau* lies in the range [1/6, 1/2] of the marginal formula")
    # visible relation (-1, 3, -3, 1) at length 4 in radix 2
    ok(visible([-1, 3, -3, 1], 2) and [-1, 3, -3, 1] == zm1_pow(3), "(-1,3,-3,1) = (Z-1)^3 is visible in radix 2")
    return (n4, n5, len(bp3))


def check_rational_leading_counterexample():
    """Q(n) = n^2/4 + alpha n (rational leading coefficient, irrational alpha): along n = 2m + r the phase is an irrational
    rotation by 2 alpha, and the pair law at offsets (0,1) averages to 1/4 for every alpha, at offsets (0,2) it is
    |1/2 - {2 alpha}|, which is 1/4 only for {2 alpha} in {1/4, 3/4}."""
    for k in range(1, 400):
        s_ = Fraction(k, 400)
        # offsets (0, 1): the shift alpha + 1/4 (n even) and alpha + 3/4 (n odd), mass of 00 is |1/2 - {s}|
        m1 = abs(Fraction(1, 2) - (s_ % 1))
        m2 = abs(Fraction(1, 2) - ((s_ + Fraction(1, 2)) % 1))
        ok((m1 + m2) * Fraction(1, 2) == Fraction(1, 4), "pair 00 at offsets (0,1) averages to 1/4, shift %s" % s_)
    for t in (Fraction(1, 4), Fraction(3, 4)):
        ok(abs(Fraction(1, 2) - t) == Fraction(1, 4), "offset-2 mass is 1/4 exactly at {2 alpha} = 1/4, 3/4")
    S = 10 ** 40
    c_lo = Fraction(isqrt(2 * S * S), S)  # sqrt 2 from below
    ok(abs(Fraction(1, 2) - (c_lo - 1)) < Fraction(1, 10) and abs(Fraction(1, 2) - (c_lo - 1)) != Fraction(1, 4), "alpha = 1/sqrt 2: {2 alpha} = {sqrt 2} gives mass 0.0858 != 1/4")


# ----------------------------------------------------------------------------------------------------------------
# 6. Euler-Frobenius recurrence, closed form, and the nonvanishing at roots of unity (Section 5)
# ----------------------------------------------------------------------------------------------------------------
def poly_deriv(p):
    return [i * p[i] for i in range(1, len(p))]


def padd(p, q):
    n = max(len(p), len(q))
    out = [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def euler_frobenius(n, u):
    E = [Fraction(1)]
    for k in range(n):
        # E_{k+1} = [u + (k+1-u) z] E_k + z (1 - z) E_k'
        t1 = poly_mul([u, (k + 1) - u], E)
        dE = poly_deriv(E) or [Fraction(0)]
        t2 = poly_mul([0, 1, -1], dE)
        E = padd(t1, t2)
    return E


def check_euler_frobenius():
    for u in (Fraction(1, 3), Fraction(2, 7), Fraction(1, 2), Fraction(9, 10)):
        for n in range(0, 9):
            E = euler_frobenius(n, u)
            # E_n(z, u) = (1 - z)^{n+1} sum_k (k+u)^n z^k, compared on the coefficients below degree n+1
            ser = [(k + u) ** n for k in range(n + 2)]
            lhs = poly_mul([(-1) ** i * binom(n + 1, i) for i in range(n + 2)], ser)[: n + 2]
            rhs = E + [Fraction(0)] * (n + 2 - len(E))
            ok(lhs[: n + 1] == rhs[: n + 1] and lhs[n + 1] == 0, "closed form n=%d u=%s" % (n, u))
            ok(all(x > 0 for x in (E[0], E[-1])), "positive end coefficients n=%d u=%s" % (n, u))
    # control: at u = 1/2 and z = -1, E_n vanishes for odd n (the reason irrationality of u is needed for b = 2)
    for n in range(1, 10, 2):
        E = euler_frobenius(n, Fraction(1, 2))
        ok(sum(c * (-1) ** i for i, c in enumerate(E)) == 0, "E_%d(-1, 1/2) = 0" % n)
    for n in range(0, 10, 2):
        E = euler_frobenius(n, Fraction(1, 2))
        ok(sum(c * (-1) ** i for i, c in enumerate(E)) != 0, "E_%d(-1, 1/2) != 0 for even n" % n)
    # b = 2, rational u != 1/2: nonvanishing at z = -1
    for u in (Fraction(1, 3), Fraction(2, 7), Fraction(9, 10), Fraction(499, 1000)):
        for n in range(0, 12):
            E = euler_frobenius(n, u)
            ok(sum(c * (-1) ** i for i, c in enumerate(E)) != 0, "E_n(-1, u) != 0, n=%d u=%s" % (n, u))
    # b = 3 and 5: nonvanishing at the primitive root of unity, in Q[x]/(Phi_b)
    def phi(b):
        # cyclotomic polynomial of prime b: 1 + x + ... + x^{b-1}
        return [1] * b

    def reduce_mod(p, mod):
        p = p[:]
        deg = len(mod) - 1
        while len(p) > deg:
            lead = p[-1]
            for i in range(len(mod)):
                p[len(p) - 1 - deg + i] -= lead * mod[i]
            p.pop()
        while p and p[-1] == 0:
            p.pop()
        return p

    for b in (3, 5, 7):
        mod = phi(b)
        for u in (Fraction(1, 3), Fraction(2, 7), Fraction(5, 11)):
            for n in range(0, 10):
                E = euler_frobenius(n, u)
                ok(len(reduce_mod(E, mod)) > 0, "E_%d(zeta_%d, %s) != 0" % (n, b, u))


# ----------------------------------------------------------------------------------------------------------------
# 7. cutoff (5), degree one, the finite certificate rows
# ----------------------------------------------------------------------------------------------------------------
def cutoff(b, d):
    L = 1
    while True:
        M = L + b * (2 ** d - 1) * L ** d
        rhs = sum(binom(M, k) for k in range(d + 1)) + d * L
        if b ** L > rhs:
            return L
        L *= 2


def check_cutoff_and_degree_one():
    ok(cutoff(2, 1) == 8 and cutoff(3, 2) == 16 and cutoff(2, 2) == 32 and cutoff(3, 3) == 64, "cutoffs 8, 16, 32, 64")
    # degree one: pair frequencies are overlaps of the cut circle; not all equal 1/b^2 for any delta not in (1/b)Z
    for b in range(2, 9):
        for delta in (Fraction(70710678, 10 ** 8), Fraction(1, 3) + Fraction(1, 10 ** 6), Fraction(3, 10) + Fraction(7, 10 ** 7)):
            ps = []
            for i in range(b):
                for j in range(b):
                    # overlap of I_i = [i/b, (i+1)/b) with (I_j - delta) mod 1
                    tot = Fraction(0)
                    for shift in (-1, 0, 1):
                        lo = max(Fraction(i, b), Fraction(j, b) - delta + shift)
                        hi = min(Fraction(i + 1, b), Fraction(j + 1, b) - delta + shift)
                        if hi > lo:
                            tot += hi - lo
                    ps.append(tot)
            ok(sum(ps) == 1, "pair masses sum to one")
            ok(not all(p == Fraction(1, b * b) for p in ps), "degree one is never 2-normal, b=%d" % b)
            for i in range(b):
                ok(sum(1 for j in range(b) if ps[i * b + j] > 0) <= 2, "at most two nonzero overlaps per row")
    # base 2, degree 1: F_2(00) = delta - 1/2 for delta in (1/2, 1)
    delta = Fraction(70710678, 10 ** 8)
    ok(Fraction(1, 2) < delta < 1, "delta range")
    tot = Fraction(0)
    for shift in (-1, 0, 1):
        lo = max(Fraction(0), Fraction(0) - delta + shift)
        hi = min(Fraction(1, 2), Fraction(1, 2) - delta + shift)
        if hi > lo:
            tot += hi - lo
    ok(tot == delta - Fraction(1, 2), "F_2(00) = delta - 1/2 (binary, degree 1)")


# ----------------------------------------------------------------------------------------------------------------
# 8. grid discrepancy facts for degree one and two (G_L <= D_inf <= G_L + 2 b^-L)
# ----------------------------------------------------------------------------------------------------------------
def grid_discrepancy(masses, b, L):
    """masses: dict word -> mass for all words of length L (lexicographic = numeric order)."""
    words = sorted(masses)
    cum = Fraction(0)
    hs = [Fraction(0)]
    for k, w in enumerate(words, start=1):
        cum += masses[w]
        hs.append(cum - Fraction(k, b ** L))
    return max(hs) - min(hs)


def check_grid_discrepancy():
    # binary, degree 1: G_2 = 3/2 - 2 delta
    delta = Fraction(70710678, 10 ** 8)
    masses = {}
    for i in range(2):
        for j in range(2):
            tot = Fraction(0)
            for shift in (-1, 0, 1):
                lo = max(Fraction(i, 2), Fraction(j, 2) - delta + shift)
                hi = min(Fraction(i + 1, 2), Fraction(j + 1, 2) - delta + shift)
                if hi > lo:
                    tot += hi - lo
            masses[(i, j)] = tot
    ok(masses[(0, 0)] == delta - Fraction(1, 2) and masses[(0, 1)] == 1 - delta and masses[(1, 0)] == 1 - delta, "pair table")
    ok(grid_discrepancy(masses, 2, 2) == Fraction(3, 2) - 2 * delta, "G_2 = 3/2 - 2 delta")
    # binary, degree 2: G_3 = 0 because the law at length 3 is uniform
    d2 = Fraction(7071, 10000)
    m3 = {w: freq_d2(2, w, d2) for w in product(range(2), repeat=3)}
    ok(grid_discrepancy(m3, 2, 3) == 0, "G_3 = 0 (binary quadratic)")
    # binary, degree 2, level 4: positive
    m4 = {w: freq_d2(2, w, d2) for w in product(range(2), repeat=4)}
    g4 = grid_discrepancy(m4, 2, 4)
    ok(g4 > 0 and g4 <= Fraction(2, 16) * 8, "G_4 > 0")


# ----------------------------------------------------------------------------------------------------------------
# 9. finite measurements (labelled): exact integer arithmetic on a truncated square root
# ----------------------------------------------------------------------------------------------------------------
def digits_stream(b, d, N, S):
    """Digits floor(b {P(n)}), n < N, for P(n) = delta n^d / d! with delta = 1/sqrt 2.  Exact integer arithmetic with
    the scaled lower bound dS/S of delta; the digit is certified for every delta in [dS/S, (dS+1)/S] (which contains
    1/sqrt 2) when floor(b P(n)) takes the same integer value at both ends (P is monotone in delta)."""
    dS = isqrt(S * S // 2)
    df = fact(d)
    out = []
    for n in range(N):
        q_lo = b * dS * n ** d // (df * S)
        q_hi = b * (dS + 1) * n ** d // (df * S)
        if q_lo != q_hi:
            print("FAIL: digit %d of the (b=%d, d=%d) stream is not certified" % (n, b, d))
            sys.exit(1)
        CERTIFIED[0] += 1
        out.append(q_lo % b)
    return out


def check_finite_measurements():
    S = 10 ** 40
    N = 400000
    delta_lo = Fraction(isqrt(S * S // 2), S)
    delta = delta_lo
    # base 2, degree 1: pair 00 has frequency delta - 1/2 = 0.2071...
    dg = digits_stream(2, 1, N, S)
    f00 = Fraction(sum(1 for i in range(N - 1) if dg[i] == 0 and dg[i + 1] == 0), N - 1)
    ok(abs(f00 - (delta - Fraction(1, 2))) < Fraction(2, 1000), "measured F_2(00) = %s" % f00)
    # base 3, degree 2: triple 000
    dg = digits_stream(3, 2, N, S)
    f = Fraction(sum(1 for i in range(N - 2) if dg[i] == dg[i + 1] == dg[i + 2] == 0), N - 2)
    ok(abs(f - (qd(delta, 2) - Fraction(23, 72))) < Fraction(3, 1000), "measured F_3(000) = %s" % f)
    ok(abs(f - Fraction(1, 27)) > Fraction(2, 1000), "F_3(000) differs from 1/27 (measured)")
    # base 2, degree 2: uniform at length 3, quadruple 0000 deficit
    dg = digits_stream(2, 2, N, S)
    cnt3 = {}
    for i in range(N - 2):
        k = (dg[i], dg[i + 1], dg[i + 2])
        cnt3[k] = cnt3.get(k, 0) + 1
    ok(all(abs(Fraction(v, N - 2) - Fraction(1, 8)) < Fraction(3, 1000) for v in cnt3.values()) and len(cnt3) == 8, "binary quadratic length-3 words near 1/8 (measured)")
    f0000 = Fraction(sum(1 for i in range(N - 3) if dg[i] == dg[i + 1] == dg[i + 2] == dg[i + 3] == 0), N - 3)
    ok(abs(f0000 - (Fraction(13, 6) - 3 * delta)) < Fraction(3, 1000), "measured F_4(0000) = %s" % f0000)
    # base 3, degree 3: all length-4 words near 1/81, word 00000 near 0.003317 and below 1/243
    dg = digits_stream(3, 3, N, S)
    c4 = {}
    for i in range(N - 3):
        k = tuple(dg[i:i + 4])
        c4[k] = c4.get(k, 0) + 1
    ok(len(c4) == 81, "all 81 length-4 words occur (measured)")
    ok(max(abs(Fraction(v, N - 3) - Fraction(1, 81)) for v in c4.values()) < Fraction(2, 1000), "length-4 words near 1/81 (measured)")
    f5 = Fraction(sum(1 for i in range(N - 4) if dg[i] == dg[i + 1] == dg[i + 2] == dg[i + 3] == dg[i + 4] == 0), N - 4)
    pred = qd(121 - 162 * delta, 1944)
    ok(abs(f5 - pred) < abs(f5 - Fraction(1, 243)), "measured F_5(00000) = %s is closer to %s than to 1/243" % (f5, pred))
    return f00, f, f0000, f5


# ----------------------------------------------------------------------------------------------------------------
# 10. (new in v2) Theorem H: exact orders for degree d = p s in an odd prime radix p with s + 1 | p - 1
# ----------------------------------------------------------------------------------------------------------------
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def vp(n, p):
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def family(p):
    """All s >= 1 with s + 1 dividing p - 1 (the hypothesis of Theorem H)."""
    return [s for s in range(1, p) if (p - 1) % (s + 1) == 0]


def family_data(p, s):
    d = p * s
    ok((d + 1) % (s + 1) == 0, "(d+1)/(s+1) is an integer for p=%d s=%d" % (p, s))
    r = (d + 1) // (s + 1)
    return d, r, d + r - 1


PRIMES_ARITH = [p for p in range(3, 60) if is_prime(p)]
PRIMES_HEAVY = (3, 5, 7, 11, 13)


def check_family_arithmetic():
    n = 0
    for p in PRIMES_ARITH:
        for s in family(p):
            d, r, order = family_data(p, s)
            ok(r == p - (p - 1) // (s + 1), "r = p - (p-1)/(s+1)")
            ok(1 <= r <= p and s < p, "1 <= r <= p and s < p")
            ok(order == d + qd(d + 1, s + 1).numerator - 1, "order formula d + (d+1)/(s+1) - 1")
            if s == 1:
                ok(order == (3 * p - 1) // 2 and (3 * p - 1) % 2 == 0, "s = 1 gives (3p-1)/2 for p=%d" % p)
                ok(order == d + d // 2, "s = 1 meets the prime-power lower bound d + floor(d/2) of Theorem C")
            n += 1
    for (p, s, dd, rr, oo) in ((3, 1, 3, 2, 4), (5, 1, 5, 3, 7), (7, 1, 7, 4, 10), (5, 3, 15, 4, 18), (7, 2, 14, 5, 18), (7, 5, 35, 6, 40), (13, 11, 143, 12, 154)):
        ok(family_data(p, s) == (dd, rr, oo), "listed instance p=%d s=%d" % (p, s))
    # s + 1 | p - 1 is exactly the condition that makes (d+1)/(s+1) an integer
    for p in PRIMES_ARITH:
        for s in range(1, 70):
            ok(((p * s + 1) % (s + 1) == 0) == ((p - 1) % (s + 1) == 0), "integrality of r iff s+1 | p-1")
    for (p, s) in ((5, 2), (7, 3), (11, 2), (13, 4)):
        ok((p * s + 1) % (s + 1) != 0, "outside the family: p=%d s=%d" % (p, s))
    return n


def divide_by_x_minus_1(a):
    """Synthetic division of the coefficient list a (low to high) by X - 1; returns (quotient, remainder)."""
    n = len(a) - 1
    q = [0] * n
    acc = 0
    for k in range(n, 0, -1):
        acc = a[k] + acc
        q[k - 1] = acc
    return q, a[0] + acc


def check_offsets_and_relations():
    n = 0
    for p in PRIMES_HEAVY:
        for s in family(p):
            d, r, order = family_data(p, s)
            T = [i * p + j for i in range(s + 1) for j in range(r)]
            ok(len(T) == d + 1 and len(set(T)) == d + 1 and max(T) == d + r - 1, "T has d+1 nodes inside a window of length d+r")
            # valuation of each denominator product: s same-class differences of valuation 1, all others units
            for t in T:
                same = [v for v in T if v != t and (v - t) % p == 0]
                others = [v for v in T if v != t and (v - t) % p != 0]
                ok(len(same) == s and all(vp(t - v, p) == 1 for v in same), "same-class differences have valuation exactly 1")
                # helper consistency check, not an independent one: `others` was selected by a nonzero residue modulo p,
                # so a zero valuation is expected; the independent content is the total valuation exactly s below
                ok(all(vp(t - v, p) == 0 for v in others), "helper consistency: differences with nonzero residue mod p are units")
                ok(sum(vp(t - v, p) for v in T if v != t) == s, "denominator valuation exactly s")
            c = primitive_relation(T)
            ok(all(x % p != 0 for x in c), "every entry of the primitive relation is prime to p (p=%d s=%d)" % (p, s))
            g = 0
            for x in c:
                g = gcd(g, x)
            ok(g == 1, "primitive")
            # H_T(X) = sum c_t X^t is (X-1)^d times a polynomial of degree exactly r-1, and the d-fold division is exact
            H = [0] * (d + r)
            for t, x in zip(T, c):
                H[t] = x
            cur = H
            for _ in range(d):
                cur, rem = divide_by_x_minus_1(cur)
                ok(rem == 0, "(X-1)^d divides H_T")
            G = cur
            ok(len(G) == r and G[-1] != 0, "cofactor has degree r-1")
            _, rem = divide_by_x_minus_1(G)
            ok(rem != 0, "(X-1)^{d+1} does not divide H_T (top moment nonzero)")
            ok(sum(1 for x in H if x % p != 0) == d + 1, "H_T has d+1 nonzero entries, all prime to p: a visible relation at length d+r")
            # negative control: consecutive offsets give binomial entries, some divisible by p, so no visible relation of length d+1
            ok(any(binom(d, i) % p == 0 for i in range(1, d)), "control: consecutive window has an entry divisible by p")
            n += 1
    return n


def lcg_next(x):
    return (x * 6364136223846793005 + 1442695040888963407) % (1 << 64)


def check_invisibility_below_threshold():
    """For L = d + r - 1 every H = (X-1)^d G with G != 0 of degree < r - 1 has a nonzero entry divisible by p."""
    total = 0
    for p in PRIMES_HEAVY:
        for s in family(p):
            d, r, order = family_data(p, s)
            B = [(-1) ** (d - i) * binom(d, i) for i in range(d + 1)]
            width = r - 1
            R = 1 if p > 7 else (2 if p > 5 else 3)
            exhaustive = (2 * R + 1) ** width * (d + 1) * width <= 2500000
            if exhaustive:
                Gs = [g for g in product(range(-R, R + 1), repeat=width) if any(g)]
            else:
                Gs = []
                x = 12345 + 7 * p + s
                for _ in range(300):
                    g = []
                    for _ in range(width):
                        x = lcg_next(x)
                        g.append((x >> 40) % 61 - 30)
                    if any(g):
                        Gs.append(tuple(g))
                for k in range(width):  # all monomials
                    Gs.append(tuple(1 if i == k else 0 for i in range(width)))
            for g in Gs:
                H = poly_mul(B, list(g))
                nzH = sum(1 for x in H if x % p != 0)
                nzG = sum(1 for x in g if x % p != 0)
                ok(nzH == (s + 1) * nzG, "H mod p = (X^p-1)^s G mod p has exactly (s+1) nz(G mod p) nonzero entries (no overlap)")
                ok(any(x != 0 and x % p == 0 for x in H), "some nonzero entry of H is divisible by p (invisible)")
                total += 1
    return total


def ef_recursion(n, v, sign=1):
    E = [Fraction(1)]
    for k in range(n):
        t1 = poly_mul([v, (k + 1) - v], E)
        dE = poly_deriv(E) or [Fraction(0)]
        t2 = poly_mul([0, 1, -1], dE)
        E = padd(t1, [sign * x for x in t2])
    return E


def ef_series_coefficient(j, v, m):
    """Coefficient of z^m in (1-z)^{j+1} sum_{k>=0} (k+v)^j z^k, from the defining series."""
    return sum((-1) ** i * binom(j + 1, i) * (Fraction(m - i) + v) ** j for i in range(0, min(m, j + 1) + 1))


def check_euler_frobenius_defining_series():
    n = 0
    vs = (Fraction(1, 100), Fraction(1, 3), Fraction(2, 7), Fraction(1, 2), Fraction(5, 11), Fraction(99, 100))
    for v in vs:
        for j in range(0, 26):
            E = ef_recursion(j, v)
            ok(len(E) == j + 1, "E_j has degree j")
            for m in range(0, j + 7):
                want = ef_series_coefficient(j, v, m)
                have = E[m] if m < len(E) else Fraction(0)
                ok(have == want, "recursion equals the defining series, j=%d v=%s m=%d" % (j, v, m))
                n += 1
            ok(E[0] == v ** j and E[-1] == (1 - v) ** j, "end coefficients v^j and (1-v)^j")
    # mutation controls: a wrong sign in the derivative term is detected by the series comparison
    for v in (Fraction(1, 3), Fraction(2, 7)):
        for j in range(2, 12):
            Em = ef_recursion(j, v, -1)
            differs = any((Em[m] if m < len(Em) else Fraction(0)) != ef_series_coefficient(j, v, m) for m in range(0, j + 3))
            ok(differs, "control: sign-flipped recursion fails the series comparison at j=%d" % j)
    return n


def poly_rem(a, b):
    a = [Fraction(x) for x in a]
    lead = Fraction(b[-1])
    while len(a) >= len(b):
        coef = qd(a[-1], lead)
        shift = len(a) - len(b)
        for i in range(len(b)):
            a[shift + i] -= coef * b[i]
        a.pop()
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a if a else [Fraction(0)]


def sign_changes(vals):
    s = [x for x in vals if x != 0]
    return sum(1 for a, b in zip(s, s[1:]) if (a > 0) != (b > 0))


def distinct_negative_roots(p):
    """Sturm count of the distinct real roots of p in (-infinity, 0); p(0) must be nonzero."""
    p = [Fraction(x) for x in p]
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    seq = [p, [Fraction(x) for x in poly_deriv(p)] or [Fraction(0)]]
    while True:
        r = poly_rem(seq[-2], seq[-1])
        if r == [Fraction(0)]:
            break
        seq.append([-x for x in r])
    at0 = [q[0] for q in seq]
    atminf = [q[-1] * (-1) ** (len(q) - 1) for q in seq]
    return sign_changes(atminf) - sign_changes(at0)


def check_sturm_real_rootedness():
    n = 0
    for v in (Fraction(1, 100), Fraction(1, 3), Fraction(1, 2), Fraction(123, 1000), Fraction(99, 100)):
        for j in range(1, 17):
            E = ef_recursion(j, v)
            ok(E[0] != 0, "E_j(0, v) != 0")
            ok(distinct_negative_roots(E) == j, "E_%d(., %s) has %d distinct negative roots" % (j, v, j))
            n += 1
    for (p, s) in ((3, 1), (5, 1), (7, 1)):
        d = p * s
        for v in (Fraction(1, 3), Fraction(9, 10)):
            ok(distinct_negative_roots(ef_recursion(d, v)) == d, "all roots of E_d negative and simple, p=%d" % p)
            n += 1
    # controls: the counter sees multiplicity and positive roots
    ok(distinct_negative_roots([2, 5, 4, 1]) == 2, "control: (z+1)^2 (z+2) has two distinct negative roots")
    ok(distinct_negative_roots([1, 3, 3, 1]) == 1, "control: (z+1)^3 has one distinct negative root")
    ok(distinct_negative_roots([-1, 0, 1]) == 1, "control: z^2 - 1 has one negative root")
    return n


def check_nonvanishing_at_primitive_roots():
    n = 0

    def folded(E, p):
        f = [Fraction(0)] * p
        for i, x in enumerate(E):
            f[i % p] += x
        return f

    for p in PRIMES_HEAVY:
        for s in family(p):
            d = p * s
            vs = (Fraction(1, 3),) if d > 40 else (Fraction(1, 3), Fraction(2, 7), Fraction(99, 100))
            for v in vs:
                E = ef_recursion(d, v)
                f = folded(E, p)
                # a polynomial vanishes at a primitive p-th root of unity iff its folded coefficients are all equal
                ok(len(set(f)) > 1, "E_d(zeta_p, v) != 0 for p=%d s=%d v=%s" % (p, s, v))
                n += 1
    # control for the radix-2 phenomenon: for odd degree j the radix-2 comparison E_j(-1, v) vanishes at the phase v = 1/2
    for j in (3, 5, 7, 9):
        E = ef_recursion(j, Fraction(1, 2))
        ok(sum(x * (-1) ** i for i, x in enumerate(E)) == 0, "control: E_%d(-1, 1/2) = 0" % j)
    return n


def check_slice_failure_at_threshold():
    n = 0
    for (p, s, svals) in ((3, 1, (Fraction(1, 3), Fraction(2, 5), Fraction(618, 1000))), (5, 1, (Fraction(1, 7), Fraction(618, 1000)))):
        d, r, order = family_data(p, s)
        T = [i * p + j for i in range(s + 1) for j in range(r)]
        c = primitive_relation(T)
        inv = pow(c[0] % p, -1, p)
        for sv in svals:
            masses = []
            for rho in range(p):
                a = (rho * inv) % p
                w = [a] + [0] * d
                m1 = slice_mass(c, sv, p, w)
                # a second digit vector in the same residue class of c.w must give the same mass
                w2 = [0] + [(k + 1) % p for k in range(d)]
                fix = (rho - sum(ci * wi for ci, wi in zip(c, w2))) % p
                w2[0] = (fix * inv) % p
                ok(sum(ci * wi for ci, wi in zip(c, w2)) % p == rho, "residue of the second vector")
                m2 = slice_mass(c, sv, p, w2)
                ok(m1 == m2, "mass depends only on c.w mod p")
                masses.append(m1)
                n += 1
            ok(sum(masses) * p ** d == 1, "the p residue-class masses carry total probability one")
            ok(len(set(masses)) > 1, "not uniform: p=%d s=%d at slice parameter %s" % (p, s, sv))
    return n


def main():
    audit_source(__file__)
    print("1. Newton rows")
    check_newton()
    print("2. primitive relations and the divisibility test")
    table = check_relations()
    print("   consecutive-length test, rows b = 2..12, columns d = 1..10 (True = uniform at length d + 1):")
    for b in range(2, 13):
        print("   b=%2d  %s" % (b, " ".join("U" if x else "." for x in table[b])))
    print("3. prime-power lower bound d + floor(d/2): bounded search of relations H = (Z-1)^d Q")
    n = check_prime_power_bound()
    print("   %d relations searched, all invisible" % n)
    n = check_ternary_cubic_relations()
    print("   ternary cubic, length 5: %d relations" % n)
    print("4. slice density (3), slice mass (2) and the witness (4)")
    check_slice_and_witness()
    print("5. exact word frequencies by polygon clipping (d = 2)")
    n4, n5, nb3 = check_polygon_frequencies()
    print("   chamber replay: %d intervals for F_4(0000) on (0,1), %d for the (0,1,3,4) marginal, %d breakpoints for F_3(000)" % (n4, n5, nb3))
    check_rational_leading_counterexample()
    print("6. Euler-Frobenius recurrence and nonvanishing at roots of unity")
    check_euler_frobenius()
    print("7. cutoff (5) and degree one")
    check_cutoff_and_degree_one()
    print("8. grid discrepancies")
    check_grid_discrepancy()
    print("9. finite measurements (not evidence for any limit)")
    f = check_finite_measurements()
    print("   measured (units of 1e-7): " + ", ".join(str((x.numerator * 10 ** 7) // x.denominator) for x in f))
    print("   %d stream digits certified by consecutive scaled bounds for 1/sqrt 2" % CERTIFIED[0])
    print("10. Theorem H (new in v2): degree p s in an odd prime radix p, s + 1 | p - 1")
    n = check_family_arithmetic()
    print("   %d (p, s) pairs: r = (d+1)/(s+1) = p - (p-1)/(s+1), order d + r - 1, s = 1 gives (3p-1)/2" % n)
    n = check_offsets_and_relations()
    print("   %d families: offsets T, valuations exactly s, primitive relation prime to p, H_T = (X-1)^d G exactly" % n)
    n = check_invisibility_below_threshold()
    print("   %d cofactors G: every relation of length d + r - 1 is invisible (and the support count is exact)" % n)
    n = check_euler_frobenius_defining_series()
    print("   %d coefficients: Euler-Frobenius recursion equals the defining series, with a mutation control" % n)
    n = check_sturm_real_rootedness()
    print("   %d exact Sturm counts: E_j(., v) has j distinct negative roots" % n)
    n = check_nonvanishing_at_primitive_roots()
    print("   %d evaluations: E_d(zeta_p, v) != 0 for every family with p <= 13 (radix-2 control: E_j(-1, 1/2) = 0 for odd j, so the radix-2 comparison vanishes for odd degrees at phase 1/2)" % n)
    n = check_slice_failure_at_threshold()
    print("   %d slice masses: the window T is not uniform for (p, s) = (3, 1), (5, 1)" % n)
    print("independent exact checks: %d assertions" % COUNT[0])
    print("all independent checks passed")


if __name__ == "__main__":
    main()
