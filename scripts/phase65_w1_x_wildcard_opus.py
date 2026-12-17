#!/usr/bin/env python3
"""Phase 65 Team X (protected independent wildcard, Opus): exact verifier.

Subject: the exact second-order discrepancy profile of the Champernowne
constant C_b = 0.(1)(2)(3)... written in base b.

Every quantity is a Python int or a fractions.Fraction.  An embedded AST
self-check rejects float and complex literals, every reference to the float
and complex constructors, true division (ast.Div) and assert statements.
The output is deterministic and identical under `python -I -B` and
`python -I -B -O`.  Finite checks below are finite measurements and exact
certificates only; the asymptotic statements are proved in the companion note
notes/phase65/w1-x-wildcard-opus.md.
"""

import ast
import heapq
import sys
from fractions import Fraction as Q

RESULTS = []


def emit(line):
    # Binary LF output: identical bytes on every platform (no newline translation).
    sys.stdout.flush()
    sys.stdout.buffer.write((line + "\n").encode("ascii"))
    sys.stdout.buffer.flush()


def check(label, ok, detail):
    RESULTS.append((label, bool(ok)))
    emit(("PASS " if ok else "FAIL ") + label + " :: " + detail)


# --------------------------------------------------------------- self check
def self_check():
    with open(__file__, "r", encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source)
    bad_literal = 0
    bad_name = 0
    bad_div = 0
    bad_assert = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                bad_literal += 1
        if isinstance(node, ast.Name) and node.id in ("float", "complex"):
            bad_name += 1
        if isinstance(node, ast.Attribute) and node.attr in ("float", "complex"):
            bad_name += 1
        if isinstance(node, ast.Div):
            bad_div += 1
        if isinstance(node, ast.Assert):
            bad_assert += 1
    ok = bad_literal == 0 and bad_name == 0 and bad_div == 0 and bad_assert == 0
    check("S0 AST self-check", ok,
          "float/complex literals=%d, float/complex names=%d, true divisions=%d, asserts=%d"
          % (bad_literal, bad_name, bad_div, bad_assert))
    return ok


# ------------------------------------------------------------ exact helpers
def inv(x):
    x = Q(x)
    return Q(x.denominator, x.numerator)


def floor_q(x):
    x = Q(x)
    return x.numerator // x.denominator


def frac_part(x):
    x = Q(x)
    return x - floor_q(x)


def dec(x, nd, up=False):
    """Decimal string of x with nd digits, rounded down (or up when up=True)."""
    x = Q(x)
    scale = 10 ** nd
    if up:
        v = -((-x.numerator * scale) // x.denominator)
    else:
        v = (x.numerator * scale) // x.denominator
    sign = "-" if v < 0 else ""
    v = abs(v)
    return sign + str(v // scale) + "." + str(v % scale).zfill(nd)


def qstr(x):
    x = Q(x)
    if x.denominator == 1:
        return str(x.numerator)
    return "%d/%d" % (x.numerator, x.denominator)


# ------------------------------------------------------- Champernowne word
def base_digits(n, b):
    out = []
    while n:
        out.append(n % b)
        n //= b
    out.reverse()
    return out


def ell(n, b):
    k = 0
    while n:
        n //= b
        k += 1
    return k


def s_count(m, b):
    """Number of base-b digits written for the integers 1, ..., m-1."""
    k = ell(m, b)
    return k * m - (b ** k - 1) // (b - 1)


def champ_digits(b, count):
    out = []
    m = 1
    while len(out) < count:
        out.extend(base_digits(m, b))
        m += 1
    return out[:count]


# --------------------------------------------------------- profile functions
def g0(b, x):
    """Distribution function of Unif[1/b,1) minus the identity."""
    if b * x > 1:
        return (b * x - 1) * Q(1, b - 1) - x
    return -x


def h_prof(b, y, x):
    """h_y(x) = R_y(x) - y x, R_y = mantissa measure of the integers below y b^(k-1)."""
    c = b * x - 1
    if c < 0:
        c = Q(0)
    if c > y - 1:
        c = y - 1
    return g0(b, x) + c - (y - 1) * x


def psi(f, t):
    return (t if t < f else f) - f * t


def orbit(b, t):
    seen = {}
    pts = []
    x = Q(t)
    while x not in seen:
        seen[x] = len(pts)
        pts.append(x)
        x = frac_part(b * x)
    s = seen[x]
    return pts[:s], pts[s:]


def orbit_series(b, orb, fun):
    """sum_{d>=0} b^-d fun(T^d t) for an eventually periodic orbit (exact)."""
    pre, per = orb
    total = Q(0)
    scale = Q(1)
    for x in pre:
        total += scale * fun(x)
        scale = scale * Q(1, b)
    ptot = Q(0)
    s2 = Q(1)
    for x in per:
        ptot += s2 * fun(x)
        s2 = s2 * Q(1, b)
    return total + scale * ptot * inv(1 - Q(1, b ** len(per)))


def psi_weights(b, y):
    """Distinct values f = {y b^j} (j >= 0) with weights sum b^-j, for rational y."""
    seen = {}
    fs = []
    x = frac_part(y)
    while x not in seen:
        seen[x] = len(fs)
        fs.append(x)
        x = frac_part(b * x)
    pre = seen[x]
    per = len(fs) - pre
    weights = {}
    for i, f in enumerate(fs):
        w = Q(1, b ** i)
        if i >= pre:
            w = w * inv(1 - Q(1, b ** per))
        if f != 0:
            weights[f] = weights.get(f, Q(0)) + w
    return sorted(weights.items())


def psi_total(pw, t):
    total = Q(0)
    for f, w in pw:
        total += w * psi(f, t)
    return total


def phi_val(b, y, t):
    y = Q(y)
    return orbit_series(b, orbit(b, t), lambda x: h_prof(b, y, x)) + psi_total(psi_weights(b, y), t)


def gamma_val(b, t):
    return orbit_series(b, orbit(b, t), lambda x: g0(b, x))


# ------------------------------------------- branch and bound for Phi_{b,y}
def profile_extreme(b, y, mode, tol, max_nodes=300000, with_psi=True):
    """Rigorous enclosure (lo, hi, witness) of min or max of Phi_{b,y} over [0,1)."""
    y = Q(y)
    pw = psi_weights(b, y) if with_psi else []
    hy = (y - 1) * Q(b, b - 1) - y * y * Q(1, b)
    h_low = -y * Q(1, b - 1)
    h_high = Q(b, b - 1) * (hy if hy > 0 else Q(0))
    kinks = (Q(1, b), y * Q(1, b))

    def partial(x0, digs):
        x = x0
        total = Q(0)
        scale = Q(1)
        for dg in digs:
            total += scale * h_prof(b, y, x)
            x = x * b - dg
            scale = scale * Q(1, b)
        return total + psi_total(pw, x0)

    def node(digs):
        depth = len(digs)
        p = 0
        for dg in digs:
            p = p * b + dg
        left = Q(p, b ** depth)
        right = Q(p + 1, b ** depth)
        pts = {left, right}
        pre = 0
        for i in range(depth):
            for kk in kinks:
                c = (pre + kk) * Q(1, b ** i)
                if left < c < right:
                    pts.add(c)
            pre = pre * b + digs[i]
        for f, _w in pw:
            if left < f < right:
                pts.add(f)
        vals = [partial(q, digs) for q in sorted(pts)]
        tail = Q(1, b ** depth)
        if mode == "min":
            bound = min(vals) + tail * h_low
        else:
            bound = max(vals) + tail * h_high
        return bound, partial(left, digs), left

    def better(a, c):
        return a < c if mode == "min" else a > c

    heap = []
    counter = 0
    best = None
    for c in range(b):
        bound, ex, q = node((c,))
        heapq.heappush(heap, (bound if mode == "min" else -bound, counter, (c,)))
        counter += 1
        if best is None or better(ex, best[0]):
            best = (ex, q)
    nodes = 0
    while heap and nodes < max_nodes:
        key, _cnt, digs = heapq.heappop(heap)
        nodes += 1
        bound = key if mode == "min" else -key
        gap = best[0] - bound if mode == "min" else bound - best[0]
        if gap <= tol:
            if mode == "min":
                return bound, best[0], best[1], nodes
            return best[0], bound, best[1], nodes
        for c in range(b):
            nd = digs + (c,)
            bd, ex, q = node(nd)
            if better(ex, best[0]):
                best = (ex, q)
            heapq.heappush(heap, (bd if mode == "min" else -bd, counter, nd))
            counter += 1
    return None


def osc_enclosure(b, y, tol, with_psi=True):
    mx = profile_extreme(b, y, "max", tol, with_psi=with_psi)
    mn = profile_extreme(b, y, "min", tol, with_psi=with_psi)
    return mx[0] - mn[1], mx[1] - mn[0], mx, mn


# ------------------------------------------- exact block minimum (Theorem C)
def block_minimum(b):
    """Exact minimum of B_b(x) = sum_{i<b} b^-i g0(T^i x) over [0,1)."""
    rest = []
    for depth in range(b + 1):
        total = Q(0)
        for i in range(depth, b):
            total += Q(-1, b) * Q(1, b ** i)
        rest.append(total)

    def node(digs):
        depth = len(digs)
        p = 0
        for dg in digs:
            p = p * b + dg
        left = Q(p, b ** depth)
        right = Q(p + 1, b ** depth)
        pts = {left, right}
        pre = 0
        for i in range(depth):
            c = (pre + Q(1, b)) * Q(1, b ** i)
            if left < c < right:
                pts.add(c)
            pre = pre * b + digs[i]
        best = None
        for q in sorted(pts):
            x = q
            total = Q(0)
            scale = Q(1)
            for dg in digs:
                total += scale * g0(b, x)
                x = x * b - dg
                scale = scale * Q(1, b)
            if best is None or total < best[0]:
                best = (total, q)
        return best

    heap = []
    counter = 0
    for c in range(b):
        v, q = node((c,))
        heapq.heappush(heap, (v + rest[1], counter, (c,), v, q))
        counter += 1
    inc = None
    pops = 0
    while heap:
        lb, _cnt, digs, v, q = heapq.heappop(heap)
        pops += 1
        if inc is not None and lb >= inc[0]:
            break
        if len(digs) == b:
            if inc is None or v < inc[0]:
                inc = (v, q, digs)
            continue
        for c in range(b):
            nd = digs + (c,)
            v2, q2 = node(nd)
            lb2 = v2 + rest[len(nd)]
            if inc is None or lb2 < inc[0]:
                heapq.heappush(heap, (lb2, counter, nd, v2, q2))
                counter += 1
    return inc, pops


def periodic_point(b, block):
    p = 0
    for dg in block:
        p = p * b + dg
    return Q(p, b ** len(block) - 1)


def beta_formula(b):
    return Q(b * (b - 2), (b - 1) ** 3) + Q(b, (b - 1) ** 2 * (b ** b - 1))


# ------------------------------------------- S1: bookkeeping identities
def section_bookkeeping():
    ok = True
    for b in (2, 3, 10):
        digits = champ_digits(b, 3000)
        pos = 0
        for m in range(1, 400):
            if s_count(m, b) != pos:
                ok = False
            pos += ell(m, b)
        k = 4
        for m in (b ** (k - 1), b ** (k - 1) + 7, b ** k - 1):
            y = Q(m, b ** (k - 1))
            lhs = Q(s_count(m, b))
            rhs = b ** (k - 1) * (k * y - Q(b, b - 1)) + Q(1, b - 1)
            if lhs != rhs:
                ok = False
        if len(digits) != 3000:
            ok = False
    check("S1 digit bookkeeping", ok,
          "S(M) = kM - (b^k-1)/(b-1) = b^(k-1)(k y - b/(b-1)) + 1/(b-1) for b in {2,3,10}")


# ------------------------------------------- S2: pointwise Lemma 1 check
def scaled_model(b, k, m, p_digits, t_num):
    """Z = (b-1) b^P * b^(k-1) Phi_y(T/b^P) as an exact integer, y = m / b^(k-1)."""
    bp = b ** p_digits
    bk1 = b ** (k - 1)
    z = 0
    for d in range(p_digits):
        mod = b ** (p_digits - d)
        xd = t_num % mod
        if b * xd > mod:
            z += bk1 * (xd - mod)
        else:
            z -= (b - 1) * bk1 * xd
        up = b * xd - mod
        if up < 0:
            up = 0
        z += (b - 1) * min(bk1 * up, mod * (m - bk1))
        z -= (b - 1) * (m - bk1) * xd
    for j in range(k - 1):
        modj = b ** (k - 1 - j)
        rj = m % modj
        z += (b - 1) * (min(t_num * modj, rj * bp) - rj * t_num)
    return z


def section_lemma(b, kmax, p_digits, t_nums):
    nmax = s_count(b ** kmax, b)
    digits = champ_digits(b, nmax + p_digits + 2)
    bp = b ** p_digits
    wins = [0] * nmax
    v = 0
    for i in range(p_digits):
        v = v * b + digits[i]
    wins[0] = v
    for n in range(1, nmax):
        v = (v * b + digits[n + p_digits - 1]) % bp
        wins[n] = v
    counts = [0] * len(t_nums)
    m = 1
    k = 1
    sm = 0
    model = None
    worst = {}
    ok = True
    checks = 0
    cross_ok = True
    cross_n = 0
    for big_n in range(1, nmax):
        w = wins[big_n - 1]
        for j, tn in enumerate(t_nums):
            if w < tn:
                counts[j] += 1
        while big_n >= sm + k:
            sm += k
            m += 1
            k = ell(m, b)
            model = None
        if model is None:
            model = [scaled_model(b, k, m, p_digits, tn) for tn in t_nums]
            if m % 97 == 0 and cross_n < 40:
                cross_n += 1
                y = Q(m, b ** (k - 1))
                for j, tn in enumerate(t_nums[:3]):
                    exact = (b - 1) * bp * b ** (k - 1) * phi_val(b, y, Q(tn, bp))
                    if exact != model[j]:
                        cross_ok = False
        bound = k * k + 3 * k
        scale = (b - 1) * bp
        for j, tn in enumerate(t_nums):
            e = (b - 1) * (counts[j] * bp - big_n * tn) - model[j]
            checks += 1
            if abs(e) >= bound * scale:
                ok = False
            cur = worst.get(k, 0)
            if abs(e) > cur:
                worst[k] = abs(e)
    parts = []
    for kk in sorted(worst):
        parts.append("k=%d max|E|=%s (bound %d)" % (kk, dec(Q(worst[kk], (b - 1) * bp), 3, up=True),
                                                    kk * kk + 3 * kk))
    check("S2 Lemma 1 pointwise, base %d, all N < %d, %d test points" % (b, nmax, len(t_nums)),
          ok and cross_ok,
          "%d exact checks of |Delta_N(t) - b^(k-1) Phi_y(t)| < k^2+3k; Fraction cross-check %s; %s"
          % (checks, "ok" if cross_ok else "MISMATCH", "; ".join(parts)))


# ------------------------------------------- S3: exact D_N enclosures
def dn_enclosure(b, big_n, width):
    """Exact enclosure (lo, hi) of N*D_N for the first N points {b^n C_b}."""
    while True:
        digits = champ_digits(b, big_n + width + 2)
        mod = b ** width
        v = 0
        for i in range(width):
            v = v * b + digits[i]
        wins = [v]
        for n in range(1, big_n):
            v = (v * b + digits[n + width - 1]) % mod
            wins.append(v)
        wins.sort()
        distinct = True
        for i in range(big_n - 1):
            if wins[i] == wins[i + 1]:
                distinct = False
                break
        if distinct:
            break
        width += 4
    max_a = None
    min_b = None
    for i in range(1, big_n + 1):
        a = i * mod - big_n * wins[i - 1]
        c = (i - 1) * mod - big_n * wins[i - 1]
        if max_a is None or a > max_a:
            max_a = a
        if min_b is None or c < min_b:
            min_b = c
    lo = Q(max_a - min_b - big_n, mod)
    hi = Q(max_a - min_b + big_n, mod)
    return lo, hi, width


def section_block_ends(betas):
    for b, kmax in ((2, 14), (3, 8), (10, 4)):
        beta = betas[b]
        ok = True
        rows = []
        for k in range(2, kmax + 1):
            big_n = s_count(b ** k, b)
            lo, hi, width = dn_enclosure(b, big_n, 3 * k + 12)
            model = b ** k * beta
            kp = k + 1
            bound = 2 * (kp * kp + 3 * kp)
            if not (model - bound <= lo and hi <= model + bound):
                ok = False
            factor = (k - Q(1, b - 1)) * inv(big_n)
            rows.append("k=%d:%s..%s" % (k, dec(lo * factor, 6), dec(hi * factor, 6, up=True)))
        check("S3 block ends base %d (N = S_k, k <= %d)" % (b, kmax), ok,
              "|N D_N - b^k beta_b| <= 2(k+1)^2 + 6(k+1); (k - 1/(b-1)) D_N in " + ", ".join(rows[-4:])
              + "; beta_%d = %s" % (b, dec(beta, 9)))


def section_mid_block():
    b = 10
    for m in (10350, 33333):
        k = ell(m, b)
        y = Q(m, b ** (k - 1))
        big_n = s_count(m, b)
        lo, hi, width = dn_enclosure(b, big_n, 3 * k + 12)
        olo, ohi, _mx, _mn = osc_enclosure(b, y, Q(1, 10 ** 9))
        bound = 2 * (k * k + 3 * k)
        mlo = b ** (k - 1) * olo - bound
        mhi = b ** (k - 1) * ohi + bound
        ok = mlo <= lo and hi <= mhi
        check("S3 mid-block base 10, M = %d (y = %s, N = %d)" % (m, qstr(y), big_n), ok,
              "N D_N in [%s, %s]; b^(k-1) osc Phi_y in [%s, %s]; allowed error %d"
              % (dec(lo, 3), dec(hi, 3, up=True), dec(b ** (k - 1) * olo, 3),
                 dec(b ** (k - 1) * ohi, 3, up=True), bound))
        hlo, hhi, _hx, _hn = osc_enclosure(b, y, Q(1, 10 ** 9), with_psi=False)
        gap = lo - b ** (k - 1) * hhi if lo > b ** (k - 1) * hhi else b ** (k - 1) * hlo - hi
        check("S3 ablation M = %d: partial-sweep term Psi is necessary" % m, gap > bound,
              "dropping Psi gives b^(k-1) osc H_y in [%s, %s], off from N D_N by more than %s > %d"
              % (dec(b ** (k - 1) * hlo, 3), dec(b ** (k - 1) * hhi, 3, up=True), dec(gap, 3), bound))


# ------------------------------------------- S4: block-end constants (Theorem C)
def section_block_constants(bmax):
    betas = {}
    ok = True
    rows = []
    for b in range(2, bmax + 1):
        inc, pops = block_minimum(b)
        if b == 2:
            block = (0, 1)
        else:
            block = tuple([1] * (b - 2) + [0, 1])
        tstar = periodic_point(b, block)
        orb = orbit(b, tstar)
        bstar = Q(0)
        scale = Q(1)
        x = tstar
        for i in range(b):
            bstar += scale * g0(b, x)
            x = frac_part(b * x)
            scale = scale * Q(1, b)
        gstar = gamma_val(b, tstar)
        per_ok = len(orb[0]) == 0 and len(orb[1]) == b
        same = inc[0] == bstar
        closed = gstar == bstar * inv(1 - Q(1, b ** b))
        formula = -gstar == beta_formula(b)
        if not (per_ok and same and closed and formula):
            ok = False
        betas[b] = -gstar
        if b <= 12 or b == bmax:
            rows.append("b=%d beta=%s" % (b, qstr(-gstar)))
    check("S4 block minimum = periodic orbit, bases 2..%d" % bmax, ok,
          "exact B&B: min B_b = B_b(0.(1^(b-2) 0 1)) and beta_b = b(b-2)/(b-1)^3 + b/((b-1)^2 (b^b-1)); "
          + "; ".join(rows))
    return betas


def section_naive_refuted():
    b = 10
    naive = Q(-80, 729)
    t9 = Q(111111111, 10 ** 9)
    g9 = gamma_val(b, t9)
    exact9 = naive - Q(1, 729 * 10 ** 9)
    fixed = gamma_val(b, Q(1, 9))
    tstar = periodic_point(b, (1, 1, 1, 1, 1, 1, 1, 1, 0, 1))
    gstar = gamma_val(b, tstar)
    ok = (fixed == naive and g9 == exact9 and g9 < naive and gstar < g9
          and -gstar == Q(1097393690, 9999999999)
          and -gstar - Q(80, 729) == Q(10, 81 * 9999999999))
    check("S4 naive constant 80/729 refuted", ok,
          "Gamma_10(1/9) = -80/729 but Gamma_10(0.111111111) = -80/729 - 1/(729*10^9); "
          "min Gamma_10 = Gamma_10(0.(1111111101)) = -1097393690/9999999999 = -80/729 - 10/(81*(10^10-1))")


def section_takagi():
    ok = True
    for x in (Q(0), Q(1, 4), Q(1, 2), Q(3, 4), Q(1)):
        phi1 = -g0(2, frac_part(x)) if x < 1 else Q(0)
        phi2 = -g0(2, frac_part(2 * x))
        if phi1 + phi2 * Q(1, 2) > Q(1, 2):
            ok = False
    for x in (Q(1, 3), Q(1, 5), Q(2, 7), Q(5, 11)):
        dist = min(frac_part(x), 1 - frac_part(x))
        if g0(2, x) != -dist:
            ok = False
    ok = ok and gamma_val(2, Q(1, 3)) == Q(-2, 3)
    check("S4 base 2 Takagi identity", ok,
          "g0 = -dist(.,Z) for b=2, phi(x)+phi(2x)/2 <= 1/2 at all breakpoints, Gamma_2(1/3) = -2/3")


# ------------------------------------------- S5: base-10 limit constants
def section_limits():
    b = 10
    olo, ohi, mx, mn = osc_enclosure(b, Q(10, 3), Q(1, 10 ** 12))
    y = Q(10, 3)
    flo = olo * inv(y)
    fhi = ohi * inv(y)
    p13 = phi_val(b, y, Q(1, 3))
    tmin = Q(1, 10) + Q(1, 9999)
    pmin = phi_val(b, y, tmin)
    explicit = (p13 - pmin) * inv(y)
    ok = (p13 == Q(460, 243) and mx[1] == Q(460, 243)
          and mn[1] <= pmin and explicit >= Q(645723467, 10 ** 9)
          and flo >= Q(645723467, 10 ** 9) and fhi <= Q(645723468, 10 ** 9)
          and flo >= explicit)
    check("S5 F(10/3) enclosure", ok,
          "max Phi_{10/3} = Phi(1/3) = 460/243; Phi(1/10+1/9999) = %s gives F(10/3) >= %s; "
          "min Phi in [%s, %s] (witness t = %s); F(10/3) in [%s, %s]"
          % (dec(pmin, 12), dec(explicit, 9), dec(mn[0], 12), dec(mn[1], 12, up=True), qstr(mn[2]),
             dec(flo, 9), dec(fhi, 9, up=True)))
    ys = Q(1035217, 1000000)
    olo2, ohi2, mx2, mn2 = osc_enclosure(b, ys, Q(1, 10 ** 11))
    fup = ohi2 * inv(ys)
    ok2 = (mx2[0] == 0 and mx2[1] == 0 and fup <= Q(62579054, 10 ** 9))
    check("S5 F(1.035217) upper enclosure", ok2,
          "max Phi in [%s, %s], min Phi in [%s, %s]; F(1.035217) <= %s"
          % (dec(mx2[0], 12), dec(mx2[1], 12, up=True), dec(mn2[0], 12), dec(mn2[1], 12, up=True),
             dec(fup, 9, up=True)))
    y3 = Q(207, 200)
    olo3, ohi3, mx3, mn3 = osc_enclosure(b, y3, Q(1, 10 ** 11))
    check("S5 F(207/200) enclosure", mx3[1] == 0 and mx3[0] == 0,
          "max Phi_{207/200} = 0 exactly, min in [%s, %s], F(207/200) in [%s, %s]"
          % (dec(mn3[0], 13), dec(mn3[1], 13, up=True), dec(olo3 * inv(y3), 9), dec(ohi3 * inv(y3), 9, up=True)))
    return flo


CAND = (Q(1, 10), Q(1, 10) + Q(1, 9999), Q(1, 9), Q(1, 3), Q(6, 10), Q(2, 3), Q(1, 100), Q(11, 100),
        Q(1, 90), Q(5, 10), Q(4, 10), Q(3, 10), Q(2, 10), Q(7, 10), Q(8, 10), Q(9, 10))


def section_uniform_lower(target, mmax):
    b = 10
    orbs = [orbit(b, t) for t in CAND]

    def hmax_i(y0, y1, x):
        v = max(h_prof(b, y0, x), h_prof(b, y1, x))
        if y0 < b * x < y1:
            v = max(v, h_prof(b, b * x, x))
        return v

    def hmin_i(y0, y1, x):
        return min(h_prof(b, y0, x), h_prof(b, y1, x))

    def psi_bounds(y0, y1, m, t):
        lo = Q(0)
        hi = Q(0)
        for j in range(m):
            a = frac_part(y0 * b ** j)
            c = a + (y1 - y0) * b ** j
            va = psi(a, t)
            vc = psi(c, t)
            mxv = max(va, vc)
            mnv = min(va, vc)
            if a < t < c:
                mxv = max(mxv, psi(t, t))
            lo += Q(1, b ** j) * mnv
            hi += Q(1, b ** j) * mxv
        hi += t * (1 - t) * Q(1, b ** m) * Q(b, b - 1)
        return lo, hi

    def certify(y0, y1, m):
        lows = []
        highs = []
        for t, ob in zip(CAND, orbs):
            plo, phi_hi = psi_bounds(y0, y1, m, t)
            highs.append(orbit_series(b, ob, lambda x: hmax_i(y0, y1, x)) + phi_hi)
            lows.append(orbit_series(b, ob, lambda x: hmin_i(y0, y1, x)) + plo)
        best = max(max(lows), Q(0)) - min(min(highs), Q(0))
        return best * inv(y1)

    stack = [(1 + Q(i, 10), 1 + Q(i + 1, 10), 1) for i in range(90)]
    count = 0
    accepted = 0
    worst = None
    ok = True
    while stack:
        y0, y1, m = stack.pop()
        count += 1
        val = certify(y0, y1, m)
        if val >= target:
            accepted += 1
            if worst is None or val < worst[0]:
                worst = (val, y0, y1)
            continue
        if m >= mmax:
            ok = False
            worst = (val, y0, y1)
            break
        step = Q(1, 10 ** (m + 1))
        for i in range(10):
            stack.append((y0 + i * step, y0 + (i + 1) * step, m + 1))
    ok = ok and worst is not None and worst[0] >= Q(625711, 10 ** 7)
    check("S5 uniform lower bound F >= %s on [1,10]" % dec(target, 5), ok,
          "%d intervals tested (%d accepted leaves); weakest certified value %s on [%s, %s]"
          % (count, accepted, dec(worst[0], 7), dec(worst[1], 7), dec(worst[2], 7)))


def section_uniform_upper():
    s = Q(2934, 10000)
    ok = s * s <= Q(31, 360)
    case_b = Q(10, 9) * (Q(109, 90) - 2 * s)
    case_a = Q(10, 9) * Q(7, 20)
    ok = ok and case_b <= Q(6937, 10000) and case_a <= Q(6937, 10000)
    for y in (Q(1), Q(2), Q(2934, 1000), Q(10, 3), Q(5), Q(10)):
        hy = Q(10, 9) * (y - 1) - y * y * Q(1, 10)
        g = Q(10, 9) * ((hy if hy > 0 else Q(0)) + y * Q(1, 10) + Q(1, 4)) * inv(y)
        if g > Q(6937, 10000):
            ok = False
    check("S5 uniform upper bound F <= 0.6937 on [1,10]", ok,
          "osc Phi_y <= (10/9)(max h_y - min h_y + 1/4); AM-GM with sqrt(31/360) >= 0.2934 gives %s"
          % dec(case_b, 6, up=True))


def section_continuity():
    ok = True
    for t in (Q(1, 3), Q(1, 7), Q(2, 9), Q(1, 10) + Q(1, 9999), Q(5, 13)):
        if phi_val(10, Q(10), t) != 10 * phi_val(10, Q(1), t):
            ok = False
        if phi_val(2, Q(2), t) != 2 * phi_val(2, Q(1), t):
            ok = False
    for y in (Q(1), Q(207, 200), Q(10, 3), Q(9)):
        if phi_val(10, y, Q(0)) != 0:
            ok = False
    small = Q(1, 100)
    for y in (Q(1), Q(11, 10), Q(5), Q(999, 100)):
        val = phi_val(10, y, small)
        if not val <= -small * (2 * y - Q(10, 9)):
            ok = False
    check("S6 boundary identities", ok,
          "Phi_b = b Phi_1 (F(b) = F(1)), Phi_y(0) = 0, Phi_y(1/100) <= -(2y - 10/9)/100 < 0")


def main():
    emit("Phase 65 Team X wildcard verifier: exact discrepancy profile of Champernowne's constant")
    emit("All arithmetic exact (int/Fraction). Finite checks are finite measurements only.")
    if not self_check():
        emit("ABORT: self-check failed")
        return 1
    section_bookkeeping()
    betas = section_block_constants(16)
    section_naive_refuted()
    section_takagi()
    section_continuity()
    section_lemma(10, 4, 5, (10000, 10010, 9999, 11111, 33333, 50000, 60000, 5000, 20000, 90000, 1000, 1,
                             12345, 66667, 99999))
    section_lemma(2, 12, 8, (128, 85, 171, 64, 192, 32, 224, 1, 255, 100, 150, 43))
    section_lemma(3, 7, 6, (243, 244, 242, 364, 486, 81, 100, 600, 1, 728, 405))
    section_block_ends(betas)
    section_mid_block()
    section_limits()
    section_uniform_lower(Q(6255, 100000), 9)
    section_uniform_upper()
    fails = [lab for lab, ok in RESULTS if not ok]
    emit("SUMMARY: %d checks, %d failed" % (len(RESULTS), len(fails)))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
