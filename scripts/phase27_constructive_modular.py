#!/usr/bin/env python3
"""Phase 27, Track F (F1-F4): exact certificates for
notes/phase27/constructive-modular-boundaries.md.

Standard library only.  Every assertion that proves a theorem is either
  [exact]  -- an identity or inequality checked in exact int / Fraction arithmetic, or
  [encl]   -- an inequality between outward-rounded fixed-point integer enclosures
              (directed rounding; the integers are exact bounds for real numbers).
Floating point is confined to functions whose names start with ``_float_``: they only
generate candidate data (Chebyshev eigenfunction coefficients, rounded to integers before
any check) or print isolated ``[finite]`` / ``[heuristic]`` measurements that prove nothing.
The self-check ``ast_zero_float_check`` parses this file and verifies that no code outside
the ``_float_`` functions contains a float or complex literal, a call to ``float`` or
``complex``, the ``math`` module (except ``math.gcd``), true division ``/`` (allowed only inside
the Fraction helper ``qdiv``), or a power ``**`` / ``pow`` with a negative or non-integer
literal exponent.

Revision (Track F repair, after notes/phase27/reviews/track-f-review.md):
  * degree one: bijection count p -> -1/p (mod q), rho = 0, no input; certificates C6
    (Sigma(4, 90, 39/50) > 1) and B6 (H^{3/4}(F_3) = 0) replace C4, C5 and B4;
  * F1.F: exact checks for rational functions (poles, cylinder localisation, transport);
  * F2.1 positivity hypothesis; F3 non-tautological exact checks; script guards.

Run:  python -B scripts/phase27_constructive_modular.py      (exit code 0 on success)
"""

import ast
import math
import random
import sys
import time
from fractions import Fraction as Fr

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

COUNTS = {}
T_START = time.time()


def EX(cond, sec, msg=""):
    """[exact] assertion."""
    if not cond:
        raise AssertionError("[exact] %s: %s" % (sec, msg))
    COUNTS.setdefault(sec, [0, 0])[0] += 1


def EN(cond, sec, msg=""):
    """[encl] assertion (outward-rounded integer enclosures)."""
    if not cond:
        raise AssertionError("[encl] %s: %s" % (sec, msg))
    COUNTS.setdefault(sec, [0, 0])[1] += 1


def qdiv(a, b):
    """Exact Fraction division (the only place where '/' is allowed outside _float_ code)."""
    return Fr(a) / Fr(b)


def cdiv(a, b):
    """Ceiling of a/b for integers, b > 0."""
    return -((-a) // b)


def dec(x, d=6):
    """Exact decimal rendering of a Fraction (truncated toward zero), no floats."""
    x = Fr(x)
    sgn = "-" if x < 0 else ""
    x = abs(x)
    ip = x.numerator // x.denominator
    fp = ((x - ip) * 10 ** d).numerator // ((x - ip) * 10 ** d).denominator
    return "%s%d.%0*d" % (sgn, ip, d, fp)


def iroot(n, k):
    """floor(n^(1/k)) for n >= 0 (exact integer Newton)."""
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + k - 1) // k)
    while True:
        y = ((k - 1) * x + n // x ** (k - 1)) // k
        if y >= x:
            break
        x = y
    while x ** k > n:
        x -= 1
    while (x + 1) ** k <= n:
        x += 1
    return x


def lcm(a, b):
    return a * b // math.gcd(a, b)


def tau(n):
    c = 0
    i = 1
    while i * i <= n:
        if n % i == 0:
            c += 1 if i * i == n else 2
        i += 1
    return c


def header(t):
    print("\n" + "=" * 78 + "\n" + t + "\n" + "=" * 78)


# =====================================================================================
# F1.A  Threshold algebra for the rectangle, linear and tangent-strip bookkeepings
# =====================================================================================

def s_rect(rho):
    return qdiv(5 - rho, 2 * (3 - rho))


def s_lin(rho):
    return qdiv(3 - rho, 2 * (2 - rho))


def s_tan(rho):
    return qdiv(4 - rho, 5 - 2 * rho)


def alpha_lo(kind, s, rho):
    if kind == "rect":
        return qdiv(2 * (1 - s), 1 - rho)
    if kind == "lin":
        return qdiv(1 - s, 1 - rho)
    return qdiv(3 * (1 - s), 2 * (1 - rho))


def margins(kind, s, rho, a, b, th, r):
    """Margins of the strict inequalities of the system (2.5)^kind; all must be > 0."""
    m = {}
    m["lin"] = 2 * a + 4 * b - 1
    m["A"] = s - 2 * a - 2 * b - Fr(3, 2) * th
    if kind == "rect":
        m["B"] = (1 - rho) * Fr(1, 2) * a - (1 - s) - th * Fr(1, 2)
    elif kind == "lin":
        m["B"] = (1 - rho) * a - (1 - s) - th
    else:
        m["B"] = Fr(2, 3) * (1 - rho) * a - (1 - s) - 2 * th
    m["g1"] = 1 - 2 * a - 2 * b - th
    m["g5"] = 1 - 2 * a - 2 * b
    if r >= 2:
        m["quad"] = 4 * a + 2 * b - 1
        m["crit"] = 2 * a - th
        m["theta"] = th
    m["alpha"] = a
    m["beta"] = b
    return m


def eta(kind, s, rho, a, b, th, r):
    m = margins(kind, s, rho, a, b, th, r)
    if r == 1:
        return min(m["lin"], m["A"] * Fr(1, 2), m["B"] * Fr(1, 4))
    return min(m["lin"], 2 * a * s, s * th * Fr(1, r - 1), m["A"] * Fr(1, 2), m["B"] * Fr(1, 4))


def f1a_thresholds():
    header("F1.A  Exact thresholds s*(rho): rectangle, linear, tangent-strip")
    sec = "F1.A"
    for k in range(0, 100):
        rho = Fr(k, 100)
        for kind, sfun in (("rect", s_rect), ("lin", s_lin), ("tan", s_tan)):
            sst = sfun(rho)
            # collapse exactly at the threshold
            EX(alpha_lo(kind, sst, rho) == sst - Fr(1, 2), sec, "collapse %s %s" % (kind, rho))
            # infeasible just below: alpha interval empty
            sb = sst - Fr(1, 10 ** 4)
            EX(alpha_lo(kind, sb, rho) > sb - Fr(1, 2), sec, "infeasible below")
            # feasible just above with explicit midpoint parameters
            sa = sst + Fr(1, 10 ** 4)
            lo, hi = alpha_lo(kind, sa, rho), sa - Fr(1, 2)
            EX(lo < hi, sec, "nonempty above")
            a = (lo + hi) * Fr(1, 2)
            blo = (1 - 2 * a) * Fr(1, 4)
            bhi = (sa - 2 * a) * Fr(1, 2)
            b = (blo + bhi) * Fr(1, 2)
            r = 1 if kind == "lin" else 2
            th = Fr(0) if r == 1 else min(bhi - b, margins(kind, sa, rho, a, b, Fr(0), 1)["B"]) * Fr(1, 10)
            m = margins(kind, sa, rho, a, b, th, r)
            EX(all(v > 0 for v in m.values()), sec, "strict system above %s %s" % (kind, rho))
        # ordering s_lin < s_tan < s_rect for rho < 1
        EX(s_lin(rho) < s_tan(rho) < s_rect(rho), sec, "ordering")
        if k > 0:
            rp = Fr(k - 1, 100)
            EX(s_rect(rp) < s_rect(rho) and s_lin(rp) < s_lin(rho) and s_tan(rp) < s_tan(rho), sec, "monotone")
    tab = [("elementary rho=3/4", Fr(3, 4)), ("Weil-Estermann rho=1/2", Fr(1, 2)), ("square-root rho=0", Fr(0))]
    for name, rho in tab:
        print("  %-24s rect %s   tangent %s   linear %s" % (name, s_rect(rho), s_tan(rho), s_lin(rho)))
    EX(s_rect(Fr(3, 4)) == Fr(17, 18) and s_rect(Fr(1, 2)) == Fr(9, 10) and s_rect(Fr(0)) == Fr(5, 6), sec)
    EX(s_tan(Fr(3, 4)) == Fr(13, 14) and s_tan(Fr(1, 2)) == Fr(7, 8) and s_tan(Fr(0)) == Fr(4, 5), sec)
    EX(s_lin(Fr(3, 4)) == Fr(9, 10) and s_lin(Fr(1, 2)) == Fr(5, 6) and s_lin(Fr(0)) == Fr(3, 4), sec)
    # exponent identities of the bookkeeping, at many random rationals
    rnd = random.Random(27)
    for _ in range(400):
        al = Fr(rnd.randint(1, 999), 1000)
        be = Fr(rnd.randint(1, 999), 1000)
        s = Fr(rnd.randint(500, 999), 1000)
        rho = Fr(rnd.randint(0, 999), 1000)
        Ts = (1 - 2 * al) * (1 - s)                     # exponent of T^{1-s}
        EX(al * Fr(3 + rho, 2) - 2 * al * s + Ts == 1 - s - Fr(1, 2) * (1 - rho) * al, sec, "rect B")
        EX(al * (1 + rho) - 2 * al * s + Ts == 1 - s - (1 - rho) * al, sec, "lin B")
        EX(al * qdiv(4 + 2 * rho, 3) - 2 * al * s + Ts == 1 - s - Fr(2, 3) * (1 - rho) * al, sec, "tan B")
        EX(4 * al - 2 * al * s + 2 * be - 1 + Ts == 2 * al + 2 * be - s, sec, "A term")
        # window-length optimisation L' = q^{(2+rho)/3}
        EX(qdiv(4 + 2 * rho, 3) - 1 == qdiv(1 + 2 * rho, 3), sec)
        EX(1 - qdiv(2 + rho, 3) + rho == qdiv(1 + 2 * rho, 3), sec)
        # rectangle tiling exponent (1+rho)/2 exceeds tangent exponent (1+2rho)/3 for rho<1
        if rho < 1:
            EX(qdiv(1 + 2 * rho, 3) < qdiv(1 + rho, 2), sec)
        # Hoelder 2m-moment / k-block invariance: the decay exponent e/(2m) has the sign of e
        e = Fr(rnd.randint(-999, 999), 1000)
        for mm in range(1, 6):
            EX((e * Fr(1, 2 * mm) < 0) == (e < 0), sec)
    # threshold tables for dimension comparison (exact rationals)
    print("  dimension thresholds: tangent elem 13/14 =", dec(Fr(13, 14), 6), " tangent Weil 7/8 =", dec(Fr(7, 8), 6),
          " linear elem 9/10, linear Weil 5/6 =", dec(Fr(5, 6), 6))


# =====================================================================================
# F1.B  Rigorous fixed-point ln / exp (directed rounding)
# =====================================================================================

PBITS = 112
ONE = 1 << PBITS


def atanh_inv(m):
    """Integer bounds (lo, hi) with lo <= atanh(1/m) * 2^P <= hi, for integer m >= 3."""
    lo = hi = 0
    k = 0
    while True:
        den = (2 * k + 1) * m ** (2 * k + 1)
        t_lo = ONE // den
        if t_lo == 0:
            # tail: sum_{j>=k} m^{-(2j+1)}/(2j+1) <= m^{-(2k+1)} / (1 - m^{-2}) <= 2 m^{-(2k+1)}
            hi += cdiv(2 * ONE, m ** (2 * k + 1)) + 1
            break
        lo += t_lo
        hi += cdiv(ONE, den)
        k += 1
    return lo, hi


_LN2 = []


def ln2_bounds():
    if not _LN2:
        lo, hi = atanh_inv(3)          # ln 2 = 2 atanh(1/3)
        _LN2.append((2 * lo, 2 * hi))
    return _LN2[0]


def exp_neg(t_lo, t_hi):
    """Integer bounds for exp(-t) * 2^P, t in [t_lo, t_hi] / 2^P, t >= 0."""
    l2lo, l2hi = ln2_bounds()
    # lower bound uses t_hi
    t = t_hi
    j = t // l2hi
    r = t - j * l2lo                    # r >= true reduced argument
    s = ONE
    term = ONE
    n = 1
    while True:
        term = cdiv(term * r, ONE * n)
        s += term
        n += 1
        if term < 4:
            # tail sum_{k>=n} r^k/k! <= term * sum_j (r/(n ONE))^j <= term needs 2 r <= n ONE;
            # guard it so that exp_neg is self-checking for arbitrary inputs
            if 2 * r > ONE * n:
                raise AssertionError("exp_neg: tail bound needs reduced argument <= n/2")
            s += 2 * term + 4
            break
    lo = (ONE * ONE // s) >> j
    # upper bound uses t_lo
    t = t_lo
    j = t // l2hi
    r = t - j * l2hi                    # r <= true reduced argument, r >= 0
    s = ONE
    term = ONE
    n = 1
    while True:
        term = (term * r) // (ONE * n)
        s += term
        n += 1
        if term == 0:
            break
    hi = cdiv(cdiv(ONE * ONE, s), 1 << j)
    return lo, hi


def f1b_primitives():
    header("F1.B  Directed-rounding ln/exp primitives (self-tests)")
    sec = "F1.B"
    l2lo, l2hi = ln2_bounds()
    EN(0 < l2hi - l2lo < 1 << 12, sec, "ln2 width")
    # 2^{-1} = exp(-ln 2) must lie in the enclosure of exp(-[l2lo,l2hi])
    lo, hi = exp_neg(l2lo, l2hi)
    EN(lo <= ONE // 2 <= hi, sec, "exp(-ln2) encloses 1/2")
    # exp(-k ln 2) encloses 2^{-k}
    for k in range(1, 12):
        lo, hi = exp_neg(k * l2lo, k * l2hi)
        EN(lo <= (ONE >> k) <= hi, sec, "2^-k")
    # ln((n+1)/n) increments telescope: sum of atanh enclosures for n..2n-1 must enclose ln 2
    for n0 in (5, 17, 64):
        slo = shi = 0
        for n in range(n0, 2 * n0):
            a, b = atanh_inv(2 * n + 1)
            slo += 2 * a
            shi += 2 * b
        EN(slo <= l2hi and shi >= l2lo, sec, "telescoping ln 2")
    # 6 ln 2 < 5 ln 3?  (3^5 = 243 > 2^6 = 64 trivially) -- consistency of atanh with integers:
    a3lo, a3hi = atanh_inv(5)       # ln(3/2) = 2 atanh(1/5)
    EN(2 * a3lo + l2lo <= 2 * a3hi + l2hi, sec)
    # e^{-1}: bracket by rationals 0.3678 < e^{-1} < 0.3679
    lo, hi = exp_neg(ONE, ONE)
    EN(3678 * ONE < 10000 * lo and 10000 * hi < 3679 * ONE, sec, "e^-1")
    print("  ln 2 enclosure width %d units of 2^-%d; exp/atanh self-tests passed" % (l2hi - l2lo, PBITS))


def powtable(K, M, twos):
    """w[n] in [w_lo, w_hi] / 2^P enclosing (n/K)^(-2s) for n = K..(M+1)K; twos = 2s (Fraction)."""
    pn, qd = twos.numerator, twos.denominator
    w_lo = {}
    w_hi = {}
    ell_lo = ell_hi = 0
    for n in range((K), (M + 1) * K + 1):
        if n > K:
            a, b = atanh_inv(2 * n - 1)      # ln(n/(n-1)) = 2 atanh(1/(2n-1))
            ell_lo += 2 * a
            ell_hi += 2 * b
        lo, hi = exp_neg((ell_lo * pn) // qd, cdiv(ell_hi * pn, qd))
        w_lo[n] = lo
        w_hi[n] = hi
    return w_lo, w_hi


# =====================================================================================
# F1.C  Transfer-operator eigenfunction certificates (second-order grid bound)
# =====================================================================================

def _float_cheb_eig(M, s_num, s_den, lower, N=26, iters=80, B=60, d=20):
    """Candidate generator (floats): Chebyshev collocation for L_s on F_M.
    Returns integer Chebyshev coefficients C_k (h = sum C_k/2^B T_k(2x-1)), a rational
    lam_cert = (num, den) and the float eigenvalue as a string.  Nothing here proves anything."""
    s = s_num / s_den
    nodes = [(1 + math.cos(math.pi * (j + 0.5) / N)) / 2 for j in range(N)]

    def coeffs(vals):
        out = []
        for k in range(N):
            acc = sum(vals[j] * math.cos(math.pi * k * (j + 0.5) / N) for j in range(N))
            out.append(acc * (1.0 if k == 0 else 2.0) / N)
        return out

    def ev(c, z):
        b1 = b2 = 0.0
        for ck in reversed(c[1:]):
            b1, b2 = 2 * z * b1 - b2 + ck, b1
        return z * b1 - b2 + c[0]

    vals = [1.0] * N
    lam = 1.0
    for _ in range(iters):
        c = coeffs(vals)
        new = [sum((a + x) ** (-2 * s) * ev(c, 2.0 / (a + x) - 1) for a in range(1, M + 1)) for x in nodes]
        lam = new[0] / vals[0]
        nrm = ev(coeffs(new), -1.0)
        vals = [v / nrm for v in new]
    c = coeffs(vals)
    Cs = [int(round(ci * 2 ** B)) for ci in c[: d + 1]]
    if lower:
        lam_cert = (10 ** 7 + int(round((lam - 1) / 2 * 10 ** 7)), 10 ** 7)
    else:
        lam_cert = (int(round((1 + lam) / 2 * 10 ** 6)), 10 ** 6)
    return Cs, lam_cert, "%.9f" % lam


def cheb_int(Cs, A, n):
    """sum_k C_k T_k(A/n) n^d  (exact integer), d = len(Cs) - 1."""
    d = len(Cs) - 1
    tau_prev, tau_cur = 1, A
    total = Cs[0] * n ** d
    if d >= 1:
        total += Cs[1] * tau_cur * n ** (d - 1)
    for k in range(2, d + 1):
        tau_prev, tau_cur = tau_cur, 2 * A * tau_cur - n * n * tau_prev
        total += Cs[k] * tau_cur * n ** (d - k)
    return total


def certify(sec, M, s, K, lam_cert, Cs, B, lower):
    """Exact check of L_s h >= lam h (lower) or L_s h <= lam h (upper) on [0,1], where
    L_s h(x) = sum_{a<=M} (a+x)^{-2s} h(1/(a+x)), via f(x_i) >= C2/(8K^2) on the grid i/K."""
    EX(Fr(1, 2) <= s < 1, sec, "Lemma F1.1 requires 1/2 <= s < 1")
    w_lo, w_hi = powtable(K, M, 2 * s)
    d = len(Cs) - 1
    H0 = sum(Fr(abs(c), 2 ** B) for c in Cs)
    H1 = 2 * sum(Fr(abs(c) * k * k, 2 ** B) for k, c in enumerate(Cs))
    H2 = 4 * sum(Fr(abs(c) * k * k * (k * k - 1), 3 * 2 ** B) for k, c in enumerate(Cs))
    z3 = sum(Fr(1, a ** 3) for a in range(1, M + 1))
    C2 = z3 * (6 * H0 + 6 * H1 + H2) + lam_cert * H2
    thr = C2 * Fr(1, 8 * K * K)
    thr_fp = cdiv(thr.numerator * ONE, thr.denominator)
    ln_, ld_ = lam_cert.numerator, lam_cert.denominator
    minf = None
    hgrid = []
    for i in range(K + 1):
        hx = cheb_int(Cs, 2 * i - K, K)
        hxd = K ** d * 2 ** B
        hgrid.append(Fr(hx, hxd))
        acc = 0
        for a in range(1, M + 1):
            n = a * K + i
            hy = cheb_int(Cs, 2 * K - n, n)
            EX(hy > 0, sec, "h positive at 1/(a+x)")
            hyd = n ** d * 2 ** B
            acc += (w_lo[n] * hy) // hyd if lower else cdiv(w_hi[n] * hy, hyd)
        if lower:
            f = acc - cdiv(ln_ * hx * ONE, ld_ * hxd)
        else:
            f = (ln_ * hx * ONE) // (ld_ * hxd) - acc
        minf = f if minf is None or f < minf else minf
        EN(f >= thr_fp, sec, "grid inequality i=%d" % i)
    hmax = max(hgrid) + H1 * Fr(1, 2 * K)
    hmin = min(hgrid) - H1 * Fr(1, 2 * K)
    EX(hmin > 0, sec, "h bounded below")
    return dict(minf=Fr(minf, ONE), thr=thr, C2=C2, h1=hgrid[-1], hmax=hmax, hmin=hmin)


CERTS = [
    # (label, M, s, K, lower, role)
    ("C1", 13, Fr(340009, 360000), 512, True, "rectangle, elementary (s > 17/18): closes M = 13"),
    ("C2", 11, Fr(93, 100), 256, True, "tangent strip, elementary (s > 13/14): polynomial cap 11"),
    ("C3", 7, Fr(22, 25), 256, True, "tangent strip, Weil-Estermann (s > 7/8): polynomial cap 7"),
    ("C6", 4, Fr(39, 50), 256, True, "degree one, horizontal strip by bijection (rho = 0, no input; "
                                     "s > 3/4): absolute-normality cap 4"),
    ("B1", 10, Fr(13, 14), 256, False, "barrier: tangent elementary, M <= 10 impossible"),
    ("B2", 6, Fr(7, 8), 256, False, "barrier: tangent Weil, M <= 6 impossible"),
    ("B3", 7, Fr(9, 10), 256, False, "barrier: rectangle Weil-Estermann (GF-54 regime), M <= 7 impossible"),
    ("B5", 12, Fr(17, 18), 256, False, "barrier: rectangle elementary, M <= 12 impossible"),
    ("B6", 3, Fr(3, 4), 256, False, "barrier: degree-one horizontal strip (rho = 0), M <= 3 impossible"),
]
# C4 (8, 451/500), C5 (5, 167/200) and B4 (4, 5/6) of the first version supported the withdrawn
# black-box degree-one route (Lemma F1.3(a)/(b) applied to a complete horizontal strip); removed.
CERT_RESULTS = {}


def _float_dimH(M, N=16, iters=40):
    """[finite] dim_H F_M by Chebyshev-Nystrom collocation and the secant method on
    log lambda(s) = 0 (floats; a measurement, not a certificate)."""
    th = [math.pi * (j + 0.5) / N for j in range(N)]
    nodes = [(1 + math.cos(t)) / 2 for t in th]
    bw = [(-1) ** j * math.sin(t) for j, t in enumerate(th)]

    def lam(s):
        A = [[0.0] * N for _ in range(N)]
        for i, x in enumerate(nodes):
            for a in range(1, M + 1):
                y = 1.0 / (a + x)
                wg = (a + x) ** (-2 * s)
                terms = [bw[j] / (y - nodes[j]) for j in range(N)]
                tot = sum(terms)
                for j in range(N):
                    A[i][j] += wg * terms[j] / tot
        v = [1.0] * N
        lv = 1.0
        for _ in range(iters):
            w = [sum(A[i][j] * v[j] for j in range(N)) for i in range(N)]
            lv = max(w) / max(v)
            v = [t / max(w) for t in w]
        return math.log(lv)
    s0, s1 = 0.6, 0.97
    f0, f1 = lam(s0), lam(s1)
    for _ in range(30):
        s2 = s1 - f1 * (s1 - s0) / (f1 - f0)
        s0, f0, s1 = s1, f1, s2
        f1 = lam(s1)
        if abs(s1 - s0) < 1e-11:
            break
    return s1


def f10_dimensions():
    header("F1.0  [finite] Hausdorff dimensions of F_M (float measurement, proves nothing)")
    out = []
    for M in (3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15):
        out.append("M=%d: %.6f" % (M, _float_dimH(M)))
    print("  " + "  ".join(out[:6]))
    print("  " + "  ".join(out[6:]))


def f1c_certificates():
    header("F1.C  Exact eigenfunction certificates for Sigma(M, L, s)")
    for lab, M, s, K, lower, role in CERTS:
        sec = "F1.C"
        t0 = time.time()
        Cs, (lnum, lden), lamf = _float_cheb_eig(M, s.numerator, s.denominator, lower)
        lam = Fr(lnum, lden)
        EX((lam > 1) if lower else (lam < 1), sec, "lambda side")
        res = certify(sec, M, s, K, lam, Cs, 60, lower)
        line = "  %s M=%-2d s=%-14s K=%d lambda_cert=%s  min f=%s >= C2/(8K^2)=%s" % (
            lab, M, s, K, lam, dec(res["minf"], 7), dec(res["thr"], 7))
        if lower:
            # smallest even L with lam^L * h(1) > hmax  (then Sigma(M, L, s) >= lam^L h(1)/hmax > 1)
            hm, h1 = res["hmax"], res["h1"]
            ln_, ld_ = lam.numerator, lam.denominator

            def good(LL):
                return ln_ ** LL * h1.numerator * hm.denominator > ld_ ** LL * hm.numerator * h1.denominator
            hiL = 2
            while not good(hiL):
                hiL *= 2
            loL = hiL // 2 if hiL > 2 else 0
            while hiL - loL > 2:
                mid = (loL + hiL) // 2
                mid -= mid % 2
                if mid <= loL:
                    break
                if good(mid):
                    hiL = mid
                else:
                    loL = mid
            L = hiL
            EX(good(L), sec, "Sigma > 1 at L")
            EX(L <= 2 or not good(L - 2), sec, "L minimal among even block lengths for this certificate")
            EX(L % 2 == 0, sec)
            res["L"] = L
            digits = len(str(M ** L))
            res["digits"] = digits
            line += "\n       => Sigma(%d, %d, %s) > 1  (alphabet M^L has %d decimal digits)" % (M, L, s, digits)
        else:
            line += "\n       => Sigma(%d, L, %s) <= lambda^L < 1 for every L; H^s(F_%d) = 0" % (M, s, M)
        line += "\n       [finite] float eigenvalue %s ; %s ; %.2fs" % (lamf, role, time.time() - t0)
        print(line)
        CERT_RESULTS[lab] = res


# =====================================================================================
# F1.D  Parameter certificates for the three systems
# =====================================================================================

PARAMS = [
    # (label, kind, s, rho, alpha, beta, theta for r>=2)
    ("C1-rect", "rect", Fr(340009, 360000), Fr(3, 4), Fr(4, 9), Fr(1, 36) + Fr(1, 160000), Fr(1, 400000)),
    ("C2-tan", "tan", Fr(93, 100), Fr(3, 4), Fr(17, 40), Fr(31, 800), Fr(1, 5000)),
    ("C3-tan", "tan", Fr(22, 25), Fr(1, 2), Fr(37, 100), Fr(27, 400), Fr(1, 1000)),
    # degree one, horizontal strip counted by the bijection p -> -1/p (mod q): rho = 0, no input
    ("C6-lin0", "lin", Fr(39, 50), Fr(0), Fr(13, 50), Fr(1, 8), Fr(0)),
]


def eta_lin0(s, a, b):
    """Decay exponent of the log-free degree-one bijection count: min(m_lin, m_A/2, m_B/2)."""
    m = margins("lin", s, Fr(0), a, b, Fr(0), 1)
    return min(m["lin"], m["A"] * Fr(1, 2), m["B"] * Fr(1, 2))


def f1d_parameters():
    header("F1.D  Strict parameter certificates (alpha, beta, theta) and decay exponents")
    sec = "F1.D"
    for lab, kind, s, rho, a, b, th in PARAMS:
        if kind == "lin":
            m = margins("lin", s, rho, a, b, Fr(0), 1)
            EX(all(v > 0 for v in m.values()), sec, "%s r=1 %s" % (lab, m))
            e1 = eta_lin0(s, a, b)
            EX(0 < e1 < 1, sec)
            print("  %-8s s=%-14s rho=%s alpha=%s beta=%s theta=0  margins lin=%s A=%s B=%s g1=g5=%s  eta(r=1)=%s"
                  % (lab, s, rho, a, b, m["lin"], m["A"], m["B"], m["g1"], e1))
            continue
        rs = (1, 2, 3, 7) if kind == "rect" else (2, 3, 7)
        for r in rs:
            tht = Fr(0) if r == 1 else th
            m = margins(kind, s, rho, a, b, tht, r)
            EX(all(v > 0 for v in m.values()), sec, "%s r=%d %s" % (lab, r, m))
            et = eta(kind, s, rho, a, b, tht, r)
            EX(0 < et < 1, sec)
        e2 = eta(kind, s, rho, a, b, th, 2)
        line = "  %-8s s=%-14s rho=%s alpha=%s beta=%s theta=%s  eta(r=2)=%s" % (lab, s, rho, a, b, th, e2)
        if kind == "rect":
            line += "  eta(r=1)=%s" % eta(kind, s, rho, a, b, Fr(0), 1)
        if kind == "tan":
            # degree-one test functions (and affine transported rational functions, F1.8) in the same
            # construction: the bijection system (rho = 0, theta = 0) holds with the same (alpha, beta)
            m1 = margins("lin", s, Fr(0), a, b, Fr(0), 1)
            EX(all(v > 0 for v in m1.values()), sec, "%s degree-one bijection system" % lab)
            line += "  eta(r=1, bijection)=%s" % eta_lin0(s, a, b)
        print(line)
    # C6: exact margins quoted in the note (review CRITICAL-2 parameters)
    m6 = margins("lin", Fr(39, 50), Fr(0), Fr(13, 50), Fr(1, 8), Fr(0), 1)
    EX(m6["lin"] == Fr(1, 50) and m6["A"] == Fr(1, 100) and m6["B"] == Fr(1, 25), sec, "C6 margins")
    EX(m6["g1"] == m6["g5"] == Fr(23, 100) and eta_lin0(Fr(39, 50), Fr(13, 50), Fr(1, 8)) == Fr(1, 200), sec)
    # thresholds strictly below the chosen s
    EX(Fr(340009, 360000) > s_rect(Fr(3, 4)), sec)
    EX(Fr(93, 100) > s_tan(Fr(3, 4)) and Fr(22, 25) > s_tan(Fr(1, 2)), sec)
    EX(Fr(39, 50) > s_lin(Fr(0)) == Fr(3, 4), sec, "degree-one bijection threshold 3/4")
    # the M = 4 measure supports no tangent-strip argument, even with a hypothetical rho = 0
    EX(Fr(39, 50) < s_tan(Fr(0)) == Fr(4, 5), sec)
    # barrier exponents are exactly the thresholds (B1, B2, B5, B3 = rectangle Weil, B6 = bijection)
    EX(s_tan(Fr(3, 4)) == Fr(13, 14) and s_tan(Fr(1, 2)) == Fr(7, 8), sec)
    EX(s_rect(Fr(3, 4)) == Fr(17, 18) and s_rect(Fr(1, 2)) == Fr(9, 10) and s_lin(Fr(0)) == Fr(3, 4), sec)


# =====================================================================================
# F1.E  Slanted-strip hyperbola lemma: exact regression counts
# =====================================================================================

def count_strip(q, p0, L, X, m, H):
    """#{(p,q') : p0<=p<p0+L, gcd(p,q)=1, X+mp <= q' <= X+mp+H, p q' = -1 mod q} (exact)."""
    c = 0
    for p in range(p0, p0 + L):
        if math.gcd(p, q) != 1:
            continue
        a = (-pow(p, -1, q)) % q
        lo = X + m * p
        hi = lo + H
        # number of integers t = a mod q in [lo, hi]
        kmin = cdiv((lo - a).numerator, (lo - a).denominator * q)
        kmax = ((hi - a).numerator) // ((hi - a).denominator * q)
        if kmax >= kmin:
            c += kmax - kmin + 1
    return c


def f1e_strips():
    header("F1.E  Slanted-strip lemma: exact counts versus the proved majorants")
    sec = "F1.E"
    rnd = random.Random(2711)
    PI2_LO = Fr(98696, 10000)           # pi^2 > 9.8696
    worst = Fr(0)
    n_inst = 0
    for q in (97, 101, 210, 211, 360, 499, 720, 1009, 1155, 2003):
        t = tau(q)
        q34 = iroot(q ** 3, 4)          # floor(q^{3/4})
        q12 = iroot(q, 2)
        for _ in range(24):
            L = rnd.randint(1, q - 1)
            p0 = rnd.randint(1, q - L)
            m = Fr(rnd.randint(-3000, 3000), rnd.randint(1, 997))
            H = Fr(rnd.randint(1, 4 * q), rnd.randint(1, 13))
            X = Fr(rnd.randint(-5 * q, 5 * q), rnd.randint(1, 31))
            c = count_strip(q, p0, L, X, m, H)
            main = PI2_LO * Fr(1, 4) * L * H * Fr(1, q)
            elem = main + PI2_LO * Fr(1, 2) * t * t * q34 * 3
            weil = main + PI2_LO * Fr(1, 4) * t * t * q12 * 3
            EX(c <= elem, sec, "elementary strip bound")
            EX(c <= weil, sec, "Weil strip bound")
            EX(c <= L * (H * Fr(1, q) + 1) + L, sec, "trivial bound sanity")
            if weil > 0:
                worst = max(worst, qdiv(c, weil))
            n_inst += 1
    print("  %d random slanted strips (10 moduli): all counts below both majorants; max count/Weil-majorant = %s"
          % (n_inst, dec(worst, 4)))
    # Lemma F1.3(c): horizontal strips (m = 0).  p -> -1/p (mod q) is a bijection of (Z/qZ)^*, so an
    # interval I of length L <= q holds at most one p for each q', and N <= floor(H) + 1 with no
    # exponential sum.  For I = [1, q-1] (a complete reduced system) N equals the number of
    # q' in [X, X+H] coprime to q, exactly.
    n_h = n_c = 0
    for q in (97, 101, 210, 211, 360, 499, 720, 1009, 1155, 2003):
        for _ in range(12):
            L = rnd.randint(1, q)
            p0 = rnd.randint(0, q - L + 1)
            H = Fr(rnd.randint(0, 6 * q), rnd.randint(1, 13))
            X = Fr(rnd.randint(-5 * q, 5 * q), rnd.randint(1, 31))
            c = count_strip(q, p0, L, X, Fr(0), H)
            EX(c <= H.numerator // H.denominator + 1, sec, "horizontal strip: bijection bound")
            n_h += 1
            c_full = count_strip(q, 1, q - 1, X, Fr(0), H)
            lo = cdiv(X.numerator, X.denominator)
            hi = (X + H).numerator // (X + H).denominator
            exact = sum(1 for t in range(lo, hi + 1) if math.gcd(t, q) == 1)
            EX(c_full == exact, sec, "complete horizontal strip: count = #coprime q'")
            n_c += 1
    print("  Lemma F1.3(c): %d random horizontal strips satisfy N <= floor(H)+1; %d complete strips "
          "I = [1, q-1] have N = #{q' in [X, X+H] : gcd(q', q) = 1} exactly" % (n_h, n_c))


# =====================================================================================
# F1.F  Rational functions R = P/Q: poles, cylinder localisation and transported constants
# =====================================================================================

def ptrim(a):
    a = [Fr(c) for c in a]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def padd(a, b):
    n = max(len(a), len(b))
    return ptrim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])


def pscale(a, c):
    return ptrim([c * x for x in a])


def pmul(a, b):
    out = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return ptrim(out)


def pder(a):
    return ptrim([i * a[i] for i in range(1, len(a))] or [0])


def pev(a, x):
    acc = Fr(0)
    for c in reversed(a):
        acc = acc * x + c
    return acc


def prem(a, b):
    """Remainder of a modulo b in Q[X] (b nonzero)."""
    a = ptrim(a)
    b = ptrim(b)
    while len(a) >= len(b) and any(a):
        c = qdiv(a[-1], b[-1])
        sh = len(a) - len(b)
        for i in range(len(b)):
            a[i + sh] -= c * b[i]
        a = ptrim(a)
    return a


def sturm_roots_open(f, lo, hi):
    """Number of distinct real roots of f in (lo, hi), for f(lo) f(hi) != 0 (Sturm's theorem)."""
    seq = [ptrim(f), pder(f)]
    while any(seq[-1]) and len(seq[-1]) > 1:
        r = pscale(prem(seq[-2], seq[-1]), -1)
        if not any(r):
            break
        seq.append(r)

    def V(x):
        sg = [v for v in (pev(g, x) for g in seq) if v != 0]
        return sum(1 for i in range(len(sg) - 1) if (sg[i] > 0) != (sg[i + 1] > 0))
    return V(lo) - V(hi)


def zero_free(f, lo, hi):
    """True iff the polynomial f has no zero on the closed rational interval [lo, hi]."""
    return pev(f, lo) != 0 and pev(f, hi) != 0 and sturm_roots_open(f, lo, hi) == 0


def cf_matrix(word):
    """(p_n, p_{n-1}, q_n, q_{n-1}) of [0; a_1, ..., a_n]; T_a(t) = (p_n + p_{n-1} t)/(q_n + q_{n-1} t)."""
    pm, p = 1, 0
    qm, q = 0, 1
    for a in word:
        pm, p = p, a * p + pm
        qm, q = q, a * q + qm
    return p, pm, q, qm


def transport(P, D, word):
    """(q_n + q_{n-1} t)^D P(T_a(t)) as a polynomial in t (exact), D >= deg P."""
    p, pm, q, qm = cf_matrix(word)
    num = [p, pm]
    den = [q, qm]
    out = [Fr(0)]
    for k, c in enumerate(P):
        term = [Fr(c)]
        for _ in range(k):
            term = pmul(term, num)
        for _ in range(D - k):
            term = pmul(term, den)
        out = padd(out, term)
    return out


def abs_lower_bound(f):
    """Rational c > 0 with |f| >= c on [0, 1], for f zero-free on [0, 1] (adaptive bisection with the
    Lipschitz bound sum |k c_k|); terminates because f has no zero on the compact interval."""
    lip = sum(abs(k * c) for k, c in enumerate(f))
    best = None
    stack = [(Fr(0), Fr(1))]
    while stack:
        lo, hi = stack.pop()
        mid = (lo + hi) * Fr(1, 2)
        lb = abs(pev(f, mid)) - lip * (hi - lo) * Fr(1, 2)
        if lb > 0:
            best = lb if best is None or lb < best else best
        else:
            stack.append((lo, mid))
            stack.append((mid, hi))
    return best


def rational_constants(P, Q):
    """For R = P/Q with Q zero-free on [0,1]: rational (c_Q, M_R, L_R, L_R3) with |Q| >= c_Q and
    |R'| <= M_R, |R''| <= L_R, |R'''| <= L_R3 on [0, 1] (R' = N1/Q^2, R'' = N2/Q^3, R''' = N3/Q^4)."""
    N1 = padd(pmul(pder(P), Q), pscale(pmul(P, pder(Q)), -1))
    N2 = padd(pmul(pder(N1), Q), pscale(pmul(N1, pder(Q)), -2))
    N3 = padd(pmul(pder(N2), Q), pscale(pmul(N2, pder(Q)), -3))
    cQ = abs_lower_bound(Q)

    def snorm(g):
        return sum(abs(c) for c in g)
    return cQ, qdiv(snorm(N1), cQ ** 2), qdiv(snorm(N2), cQ ** 3), qdiv(snorm(N3), cQ ** 4), (N1, N2, N3)


def all_words(alph, n):
    out = [()]
    for _ in range(n):
        out = [w + (a,) for w in out for a in range(1, alph + 1)]
    return out


def cyl_ends(word):
    p, pm, q, qm = cf_matrix(word)
    e0, e1 = Fr(p, q), Fr(p + pm, q + qm)
    return (e0, e1) if e0 <= e1 else (e1, e0)


def f1f_rational():
    header("F1.F  Rational functions R = P/Q: poles in F_M, cylinder localisation, transported constants")
    sec = "F1.F"
    funcs = [
        # (name, P, Q, expected closed length-2 / length-4 cylinders meeting a pole)
        ("1/(X^2+X-1)", [1], [-1, 1, 1], {(1, 1)}, {(1, 1, 1, 1)}),          # pole [0;1,1,1,...]
        ("1/(2X-1)", [1], [-1, 2], {(1, 1)}, set()),                         # pole 1/2 = [0;1,1], an endpoint
        ("(X^3-2X+1)/(5X^2-5X+1)", [1, -2, 0, 1], [1, -5, 5],                 # poles [0;1,2,1,1,...], [0;3,1,1,...]
         {(1, 2), (3, 1)}, {(1, 2, 1, 1), (3, 1, 1, 1)}),
    ]
    # the pole of 1/(X^2+X-1) is the fixed point of T_(1,1): transporting Q by (1,1) returns Q itself
    EX(transport([-1, 1, 1], 2, (1, 1)) == ptrim([-1, 1, 1]), sec, "Q o T_(1,1) (2+t)^2 = Q")
    EX(not zero_free(ptrim([-1, 1, 1]), Fr(0), Fr(1)), sec, "pole of 1/(X^2+X-1) lies in [0,1]")
    n_sturm = n_free = 0
    for name, P, Q, exp2, exp4 in funcs:
        P, Q = ptrim(P), ptrim(Q)
        D = max(len(P), len(Q)) - 1
        N1o = padd(pmul(pder(P), Q), pscale(pmul(P, pder(Q)), -1))     # R' = N1o / Q^2
        for length, alph, expected in ((2, 11, exp2), (4, 6, exp4)):
            meets = set()
            for w in all_words(alph, length):
                Qt = transport(Q, D, w)
                lo, hi = cyl_ends(w)
                a1 = not zero_free(Qt, Fr(0), Fr(1))        # Sturm on the transported denominator
                a2 = not zero_free(Q, lo, hi)               # Sturm on Q over the closed cylinder
                EX(a1 == a2, sec, "two independent pole tests agree")
                n_sturm += 1
                if a1:
                    meets.add(w)
                elif length == 2:
                    # pole-free cylinder: R o T_a = Pt/Qt is pole-free on [0,1] with finite rational
                    # constants; check the transport identity and the Step 3(b) Lipschitz transfer
                    Pt = transport(P, D, w)
                    cQ, MR, LR, LR3, (N1, N2, N3) = rational_constants(Pt, Qt)
                    EX(cQ > 0 and MR > 0 and LR >= 0 and LR3 >= 0, sec, "finite rational constants")
                    p, pm, q, qm = cf_matrix(w)
                    det = pm * q - p * qm
                    Me = MR * (q + qm) ** 2
                    for i in range(9):
                        t = Fr(i, 8)
                        x = qdiv(p + pm * t, q + qm * t)
                        Ra1 = qdiv(pev(N1, t), pev(Qt, t) ** 2)
                        Ra2 = qdiv(pev(N2, t), pev(Qt, t) ** 3)
                        Ra3 = qdiv(pev(N3, t), pev(Qt, t) ** 4)
                        Rx1 = qdiv(pev(N1o, x), pev(Q, x) ** 2)
                        EX(Ra1 == Rx1 * qdiv(det, (q + qm * t) ** 2), sec, "transport (R o T)' = R'(T) T'")
                        EX(abs(Ra1) <= MR and abs(Ra2) <= LR and abs(Ra3) <= LR3, sec, "majorants")
                        EX(abs(Rx1) <= Me, sec, "Lipschitz transfer M_e = M_(R o T) (q_n + q_(n-1))^2")
                    n_free += 1
            EX(meets == expected, sec, "%s: cylinders meeting a pole" % name)
    print("  %d word/function pairs: transported and direct Sturm pole tests agree; cylinders meeting a pole"
          " are exactly the CF prefixes of the poles" % n_sturm)
    print("   1/(X^2+X-1): pole = fixed point of T_(1,1) (exact), in every all-ones cylinder, so in F_M for all M")
    print("   1/(2X-1): rational pole 1/2 = [0;1,1] is an endpoint of the closed cylinder (1,1) only")
    print("  %d pole-free length-2 cylinders: R o T_a has finite rational (c_Q, M_R, L_R, L_R''') on [0,1];"
          " transport identity and Lipschitz transfer checked at 9 rational points each" % n_free)
    # route 1 (pole-free on [0,1]) examples, including a non-affine Moebius map
    for name, P, Q in (("(X^2+1)/(X^2+X+1)", [1, 0, 1], [1, 1, 1]), ("(2X+1)/(X+3)", [1, 2], [3, 1])):
        P, Q = ptrim(P), ptrim(Q)
        EX(zero_free(Q, Fr(0), Fr(1)), sec, "%s pole-free on [0,1]" % name)
        cQ, MR, LR, LR3, (N1, N2, N3) = rational_constants(P, Q)
        EX(cQ > 0 and any(N2), sec, "%s non-affine with finite constants" % name)
        print("   pole-free %-20s c_Q >= %s, M_R <= %s, L_R <= %s, L_R''' <= %s (exact rationals)"
              % (name, cQ, MR, LR, LR3))
    # Step 3(b) alignment: for |cv| >= |a|, either cv extends a and I_cv is inside I_a, or the closed
    # cylinders share at most one point (interiors disjoint)
    n_al = 0
    shorts = all_words(4, 2)
    longs = all_words(4, 4)
    ends = {w: cyl_ends(w) for w in shorts + longs}
    for a in shorts:
        la, ha = ends[a]
        for w in longs:
            lw, hw = ends[w]
            if w[:2] == a:
                EX(la <= lw and hw <= ha, sec, "extension nested")
            else:
                EX(min(ha, hw) <= max(la, lw), sec, "incomparable: interiors disjoint")
            n_al += 1
    print("  cylinder alignment (Step 3(b)): %d (a, cv) pairs with |cv| > |a|: nested or interior-disjoint" % n_al)


# =====================================================================================
# F2  Reciprocal spectra: Phi6/Phi3 iteration in radix 3
# =====================================================================================

def series_div(num, den, n):
    """Power-series quotient num/den to n terms (integer coefficients, den[0] = 1)."""
    out = []
    num = list(num) + [0] * n
    for i in range(n):
        c = num[i]
        out.append(c)
        for j, dj in enumerate(den):
            if i + j < len(num):
                num[i + j] -= c * dj
    return out


def partial_sums(c):
    out = []
    acc = 0
    for v in c:
        acc += v
        out.append(acc)
    return out


def cycle_stats_x(num, den, period, thr):
    r = num % den
    tot = 0
    far = 0
    for _ in range(period):
        dd = min(r, den - r)
        tot += dd
        if dd * thr[1] >= thr[0] * den:
            far += 1
        r = (3 * r) % den
    return Fr(tot, den * period), far


def cycle_stats_y(num, den, period, thr):
    r = num % den
    tot = 0
    far = 0
    for _ in range(period):
        d2 = abs(2 * r - den)            # = 2 den |t - 1/2|
        tot += d2
        if d2 * thr[1] >= thr[0] * 2 * den:
            far += 1
        r = (3 * r) % den
    return Fr(tot, 2 * den * period), far


def phi(u):
    """|| t - 1/2 || for t = u mod 1 (exact Fraction)."""
    t = u - (u.numerator // u.denominator)
    return abs(t - Fr(1, 2))


def f2_reciprocal():
    header("F2  Base-3 delta_{1/2}: the iterated Phi6/Phi3 band mechanism")
    sec = "F2"
    Phi3 = [1, 1, 1]
    Phi6 = [1, -1, 1]
    g = series_div(Phi6, Phi3, 40)          # coefficients of G
    h = series_div(Phi3, Phi6, 40)          # coefficients of 1/G
    S = partial_sums(g)
    T = partial_sums(h)
    EX(S[:6] == [1, -1, 1, 1, -1, 1] and all(S[i] == S[i % 3] for i in range(40)), sec, "S pattern")
    EX(T[:6] == [1, 3, 5, 5, 3, 1] and all(T[i] == T[i % 6] for i in range(40)), sec, "T pattern")
    EX(all(g[i] == [0, -2, 2][i % 3] for i in range(3, 40)) and g[:3] == [1, -2, 2], sec, "g")
    EX(all(abs(v) == 1 for v in S), sec, "isometric S")
    # (a) exact iteration, schedule l = 8 * 6^(k-1)
    x0 = Fr(2, 5)
    y0 = Fr(5, 2)
    l1 = 8
    ls = [8, 48, 288, 1728, 10368]
    y = y0
    ys = [y0]
    print("  exact cycle data (x0 = 2/5, y0 = 5/2, l_k = 8*6^(k-1)):")
    prevM = Fr(3, 10)
    prevMy = Fr(0)
    for k, l in enumerate(ls, 1):
        u = 3 ** l
        y = y * Fr(u * u - u + 1, u * u + u + 1)
        ys.append(y)
        x = qdiv(1, y)
        EX(pow(3, 6 * l, x.denominator) == 1, sec, "x period divides 6 l")
        yd = y.denominator // 2
        EX(y.denominator % 2 == 0 and pow(3, 3 * l, yd) == 1, sec, "y period divides 3 l")
        Mx, fx = cycle_stats_x(x.numerator, x.denominator, 6 * l, (1, 10))
        My, fy = cycle_stats_y(y.numerator, y.denominator, 3 * l, (1, 10))
        EX(Mx < prevM, sec, "x cycle mean decreases through k = 5 (finite statement)")
        EX(My > prevMy, sec, "y cycle mean increases through k = 5 (finite statement)")
        prevM, prevMy = Mx, My
        print("   k=%d l=%-5d M(x_k)=%s  frac(||3^n x_k||>=1/10)=%s  mean||3^n y_k-1/2||=%s  frac(>=1/10)=%s"
              % (k, l, dec(Mx), dec(Fr(fx, 6 * l), 5), dec(My), dec(Fr(fy, 3 * l), 5)))
    # (b) exact band identity 3^n y_k = S_j 3^n y_{k-1} + R_k(n) (mod 1) at random positions
    rnd = random.Random(5)
    gp = [0, -2, 2]                       # g_i for i >= 1 by i mod 3 (g_1=-2, g_2=2, g_3=0)

    def gi(i):
        return 1 if i == 0 else gp[i % 3]
    nid = 0
    for k in (1, 2, 3):
        l = ls[k - 1]
        yk, ykm = ys[k], ys[k - 1]
        w = Fr(1, 3 ** l)
        for _ in range(60):
            n = rnd.randrange(0, 3 * l * 6)
            j, m = divmod(n, l)
            dd = l - m
            # R = 3^{-d} y_{k-1} sum_{t>=1} g_{j+t} w^{t-1} = 3^{-d} y (sum_{t=1}^3 g_{j+t} w^{t-1})/(1-w^3)
            per = sum(gi(j + t) * w ** (t - 1) for t in range(1, 4))
            R = Fr(1, 3 ** dd) * ykm * per * qdiv(1, 1 - w ** 3)
            lhs = 3 ** n * yk
            rhs = S[j % 3] * 3 ** n * ykm + R
            diff = lhs - rhs
            EX(diff.denominator == 1, sec, "band identity mod 1")
            nid += 1
    print("  band identity (E1.2(a), exact mod 1) verified at %d positions" % nid)
    # (c) Theorem F2.1 pointwise inequality on survivors (finite instances).
    #     Hypotheses (MAJOR-1 repair): A > 0 and 3^{l_1} > 3^{a+2} Y, i.e. the distance bound is > 0.
    #     Instance 1: y0 = 5/2 (A = 5, a = 0), l_k = 8*6^(k-1), steps K = 3, 4.
    EX(all(0 < ys[k + 1] < ys[k] for k in range(len(ys) - 1)), sec, "y_k decreasing, so Y = y0")
    EX(all(v3_den(v) == 0 for v in ys), sec, "v_3(den y_k) = a = 0 for all k")
    f21_survivors(sec, ys, ls, 0, y0, (3, 4))
    #     Instance 2: y0 = 7/18 (A = 7, a = 2), l_k = 4*6^(k-1), steps K = 2, 3; here 3^4 = 81 > 81*7/18.
    y0b = Fr(7, 18)
    lsb = [4, 24, 144, 864]
    ysb = [y0b]
    for l in lsb:
        u = 3 ** l
        ysb.append(ysb[-1] * Fr(u * u - u + 1, u * u + u + 1))
    EX(all(0 < ysb[k + 1] < ysb[k] for k in range(len(ysb) - 1)), sec, "y_k decreasing, so Y = y0")
    EX(all(v3_den(v) == 2 for v in ysb), sec, "v_3(den y_k) = a = 2 for all k (preperiod stays a)")
    f21_survivors(sec, ysb, lsb, 2, y0b, (2, 3))
    #     The positivity hypothesis is exactly the non-vacuity condition, and it is needed: the review's
    #     schedule y0 = 5/2, l_1 = 2 (all other hypotheses hold) gives the vacuous bound -1/2.
    EX(Fr(1, 3) - 3 * y0 * Fr(1, 9) == Fr(-1, 2) and not 3 ** 2 > 3 ** 2 * y0, sec, "review counterexample")
    for A in (1, 5, 7, 11, 13):
        for a in range(4):
            Y = Fr(A, 2 * 3 ** a)
            for l1x in range(a + 1, a + 9):
                pos = Fr(1, 3 ** (a + 1)) - 3 * Y * Fr(1, 3 ** l1x) > 0
                EX(pos == (3 ** l1x > 3 ** (a + 2) * Y), sec, "positivity <=> 3^{l1} > 3^{a+2} Y")
    # (d) classification of isometric delta_{1/2}-preserving factors in the E1.3A(2) family
    iso, repair, total = f2_classify()
    print("  E1.3A(2) family (odd m<=15, r<=3, one or two components): %d factors, %d isometric "
          "(all S_j = +-1), %d with S_j in +-3^N and some |S_j| >= 3" % (total, len(iso), len(repair)))
    print("   isometric single components (G = Phi_m(-v)/Phi_m(v), v = u^(2^(r-1))):",
          ", ".join(sorted(set(n for n in iso if "*" not in n))))
    print("   isometric two-component products:", ", ".join(n for n in iso if "*" in n))
    print("   signed-power-of-3 (repair-capable) factors:", ", ".join(repair))
    G15 = series_div(cyclo(15), subs_pow(cyclo(15), 1, -1), 60)
    H15 = series_div(subs_pow(cyclo(15), 1, -1), cyclo(15), 60)     # 1/G for the x side
    S15 = partial_sums(G15)
    T15 = partial_sums(H15)
    EX(all(S15[i] == S15[i % 30] for i in range(60)) and all(T15[i] == T15[i % 15] for i in range(60)),
       sec, "Phi15/Phi30: S has period 30, T period 15")
    EX(set(S15) == {1, -1, 3}, sec, "Phi15/Phi30 multipliers")
    EX(set(T15) == {-7, -5, -1, 1, 3, 5}, sec, "Phi15/Phi30 x-side multipliers T_j (attained set)")
    print("   example Phi15/Phi30: S_0..S_29 =", S15[:30])
    print("                        T_0..T_29 =", T15[:30], " set(T) =", sorted(set(T15)))
    return


def v3_den(y):
    d = Fr(y).denominator
    e = 0
    while d % 3 == 0:
        d //= 3
        e += 1
    return e


def f21_survivors(sec, ys, ls, a, Y, Ks):
    """Theorem F2.1 on survivors for G = Phi6/Phi3: for K in Ks every survivor n < l_{K+1} has
    ||3^n y_K - 1/2|| >= 3^{-a-1} - 3 Y 3^{-l_1} > 0 (exact)."""
    l1 = ls[0]
    bound = Fr(1, 3 ** (a + 1)) - 3 * Y * Fr(1, 3 ** l1)
    EX(l1 >= a + 1 and Y > 0 and 3 ** l1 > 3 ** (a + 2) * Y, sec, "F2.1 hypotheses incl. positivity")
    EX(bound > 0, sec, "distance bound positive (corollary non-vacuous)")
    for K in Ks:
        yK = ys[K]
        lK1 = ls[K]
        surv = 0
        for n in range(l1 - 1, lK1, l1):
            if (n // l1) % 3 == 2:
                continue
            ok = True
            for kk in range(2, K + 1):
                lk = ls[kk - 1]
                if lk - (n % lk) < (kk - 1) * l1 + 1:
                    ok = False
                    break
            # condition at k = K+1 (window end) -- d_{K+1} = l_{K+1} - n
            if ok and (lK1 - n) < K * l1 + 1:
                ok = False
            if not ok:
                continue
            surv += 1
            EX(all(n % ls[k] >= a for k in range(K)), sec, "survivor in the band regime n mod l_k >= a")
            r = (yK.numerator * pow(3, n, yK.denominator)) % yK.denominator
            EX(phi(Fr(r, yK.denominator)) >= bound, sec, "defect survives")
        EX(Fr(surv, lK1) >= Fr(32, 75 * l1) - Fr(K, lK1), sec, "survivor density")
        print("   y0=%s, l1=%d, K=%d: %d survivors in [0, %d) (density %s >= 32/(75*l1) - K/l = %s); each has "
              "||3^n y_K - 1/2|| >= 3^-(a+1) - 3 y0 3^-l1 = %s > 0"
              % (ys[0], l1, K, surv, lK1, dec(Fr(surv, lK1), 5), dec(Fr(32, 75 * l1) - Fr(K, lK1), 5), dec(bound, 6)))


def cyclo(n):
    """Integer coefficients of the cyclotomic polynomial Phi_n (low degree first)."""
    # Phi_n = prod_{d|n} (x^d - 1)^{mu(n/d)}
    num = [1]
    den = [1]

    def mul(a, b):
        out = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                out[i + j] += x * y
        return out

    def mu(k):
        res = 1
        p = 2
        while p * p <= k:
            if k % p == 0:
                k //= p
                if k % p == 0:
                    return 0
                res = -res
            p += 1
        if k > 1:
            res = -res
        return res
    for d in range(1, n + 1):
        if n % d == 0:
            f = [1] + [0] * (d - 1) + [-1]        # 1 - x^d ; Phi_n = prod (1 - x^d)^{mu(n/d)} for n >= 2
            e = mu(n // d)
            if e == 1:
                num = mul(num, f)
            elif e == -1:
                den = mul(den, f)
    q = series_div(num, den, len(num) - len(den) + 1)
    EX(q[0] == 1 and q[-1] == 1, "F2", "cyclotomic normalisation")
    return q


def subs_pow(poly, e, sign):
    """poly(sign * u^e) coefficients."""
    out = [0] * ((len(poly) - 1) * e + 1)
    for i, c in enumerate(poly):
        out[i * e] = c * (sign ** i)
    return out


def f2_classify():
    sec = "F2"
    comps = []
    for m in (3, 5, 7, 9, 11, 13, 15):
        P = cyclo(m)
        for r in (1, 2, 3):
            e = 2 ** (r - 1)
            A = subs_pow(P, e, 1)       # Phi_m(v)
            Bm = subs_pow(P, e, -1)     # Phi_m(-v)
            for sgn in (1, -1):
                comps.append(("(%d,%d,%s)" % (m, r, "+" if sgn == 1 else "-"), m, A if sgn == 1 else Bm,
                              Bm if sgn == 1 else A, (2 ** r) * m))

    def mulp(a, b):
        out = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                out[i + j] += x * y
        return out
    facs = [(n, num, den, per) for (n, m, num, den, per) in comps]
    for i in range(len(comps)):
        for j in range(i + 1, len(comps)):
            if comps[i][1] != comps[j][1]:
                facs.append((comps[i][0] + "*" + comps[j][0], mulp(comps[i][2], comps[j][2]),
                             mulp(comps[i][3], comps[j][3]), lcm(comps[i][4], comps[j][4])))
    iso = []
    repair = []
    NT = 400
    def is3(v):
        v = abs(v)
        while v % 3 == 0 and v > 1:
            v //= 3
        return v == 1
    for name, num, den, per in facs:
        G = series_div(num, den, NT)
        EX(all((c - (1 if i == 0 else 0)) % 2 == 0 for i, c in enumerate(G)), sec, "G = 1 mod 2")
        Sj = partial_sums(G)
        cand_iso = all(abs(v) == 1 for v in Sj)
        cand_rep = (not cand_iso) and all(is3(v) for v in Sj)
        if (cand_iso or cand_rep) and per > NT:
            # S = G/(1-u) is purely periodic with period dividing lcm(2^r m): extend to a full period
            Sj = partial_sums(series_div(num, den, 2 * per))
            cand_iso = all(abs(v) == 1 for v in Sj)
            cand_rep = (not cand_iso) and all(is3(v) for v in Sj)
        if cand_iso or cand_rep:
            EX(len(Sj) >= per and all(Sj[i] == Sj[i % per] for i in range(len(Sj))), sec, "full period covered")
        if cand_iso:
            iso.append(name)
        elif cand_rep:
            repair.append(name)
    return iso, repair, len(facs)


def _float_mc_xside(l1, K, samples, seed=1):
    """[heuristic] Monte Carlo of the x-side cycle mean via the exact identity
    3^n x_K = (prod T) 3^n x_0 + E_K(n) (mod 1); R_k evaluated in floating point."""
    rnd = random.Random(seed)
    hc = [0, 2, 2, 0, -2, -2]
    Tm = [1, 3, 5, 5, 3, 1]
    ls = [l1 * 6 ** k for k in range(K + 1)]
    xs = [0.4]
    for l in ls[:K]:
        u = 3.0 ** (-l) if l < 2000 else 0.0
        xs.append(xs[-1] * (1 + u + u * u) / (1 - u + u * u))
    tot = 0.0
    for _ in range(samples):
        n = rnd.randrange(ls[K])
        a5 = (2 * pow(3, n, 5)) % 5
        pT = 1
        E = 0.0
        for k in range(K):
            l = ls[k]
            j, m = divmod(n, l)
            dd = l - m
            R = 0.0
            for t in range(1, 4):
                ex = dd + (t - 1) * l
                if ex > 600:
                    break
                R += hc[(j + t) % 6] * 3.0 ** (-ex)
            T = Tm[j % 6]
            E = (E * T + R * xs[k]) % 1.0
            pT = pT * T % 5
        v = (a5 * pT / 5.0 + E) % 1.0
        tot += min(v, 1 - v)
    return tot / samples


def f2_heuristic():
    print("  [heuristic] x-side cycle means beyond exact reach (Monte Carlo through the exact identity):")
    vals = []
    for K in range(1, 13):
        vals.append("K=%d:%.4f" % (K, _float_mc_xside(8, K, 6000, seed=K)))
    print("   " + "  ".join(vals))


# =====================================================================================
# F3  Euler's square (beta-sieve constant) and the theta cube
# =====================================================================================

def _float_Ein(x):
    if x < 4.0:
        s = 0.0
        term = 1.0
        for k in range(1, 80):
            term *= x / k
            s += (-1) ** (k + 1) * term / k
        return s
    # E1 by continued fraction (modified Lentz)
    b = x + 1.0
    c = 1e300
    d = 1.0 / b
    hh = d
    for i in range(1, 200):
        an = -i * i
        b += 2.0
        d = 1.0 / (an * d + b)
        c = b + an / c
        de = c * d
        hh *= de
        if abs(de - 1.0) < 1e-16:
            break
    E1 = hh * math.exp(-x)
    return 0.5772156649015329 + math.log(x) + E1


def _float_beta_sieve(kn, kd):
    """[finite] float evaluation of beta_kappa and A_kappa from the adjoint characterisation
    <F+f, p>(beta+1) = 2 and <F-f, q>(beta+1) = 0 (Simpson quadrature; not a certificate)."""
    k = kn / kd
    NU = 2400
    # J(s) = int_0^inf e^{-sx} x^{-2k} (e^{k Ein(x)} - 1) dx.  With x = u^mq, mq = 1/(2(1-k)), the
    # integrand becomes e^{-s x} mq expm1(k Ein(x))/x, which tends to k*mq at u = 0 for every
    # k in (1/2, 1) (mq = 2 at k = 3/4).  For k = 1/2 and k = 1 the closed forms below are used.
    mq = 1 / (2 * (1 - k)) if k < 1 else 1.0
    U = 49.0 ** (1 / mq)
    us = [U * i / NU for i in range(NU + 1)]
    xq = [uu ** mq for uu in us]
    gq = []
    for uu, x in zip(us, xq):
        if uu == 0.0:
            gq.append(k * mq)
        else:
            gq.append(mq * math.expm1(k * _float_Ein(x)) / x)
    NX = 6000
    XM = 40.0
    xs = [XM * i / NX for i in range(NX + 1)]
    ein = [_float_Ein(x) for x in xs]

    def simpson(vals, hstep):
        n = len(vals) - 1
        return hstep / 3 * (vals[0] + vals[-1] + 4 * sum(vals[1:n:2]) + 2 * sum(vals[2:n - 1:2]))

    def q(s):
        if abs(k - 0.5) < 1e-12:
            return 1.0
        if abs(k - 1.0) < 1e-12:
            return s - 1.0
        J = simpson([math.exp(-s * x) * gq[i] for i, x in enumerate(xq)], U / NU)
        return s ** (2 * k - 1) + J / math.gamma(1 - 2 * k)

    def p(s):
        return simpson([math.exp(-s * x - k * ein[i]) for i, x in enumerate(xs)], XM / NX)

    NI = 480

    def Igrid(b):
        ts = [b + i / NI for i in range(NI + 1)]
        if abs(k - 0.5) < 1e-12 and abs(b - 1.0) < 1e-12:
            return ts, [math.log(math.sqrt(t) + math.sqrt(t - 1)) for t in ts]
        f = [t ** (k - 1) * (t - 1) ** (-k) for t in ts]
        Ih = [0.0]
        for i in range(1, NI + 1):
            Ih.append(Ih[-1] + (f[i - 1] + f[i]) / (2 * NI))
        I2 = [0.0]                                  # trapezoid with step 2/NI at the even nodes
        for i in range(2, NI + 1, 2):
            I2.append(I2[-1] + (f[i - 2] + f[i]) / NI)
        # Richardson extrapolation (4 T_h - T_2h)/3 at even nodes (error O(h^4): the integrand is
        # smooth on [b, b+1] since b > 1); odd nodes keep T_h and are never used below
        I = [(4 * Ih[i] - I2[i // 2]) / 3 if i % 2 == 0 else Ih[i] for i in range(NI + 1)]
        return ts, [k * v for v in I]

    def beta_eq(b):
        ts, I = Igrid(b)
        step = 8
        sel = list(range(0, NI + 1, step))
        vals = [q(ts[i] + 1) * ts[i] ** (-k) * (1 - I[i]) for i in sel]
        rhs = k * simpson(vals, step / NI)
        lhs = (b + 1) * q(b + 1) * (b + 1) ** (-k) * (1 - I[-1])
        return lhs - rhs

    def A_of(b):
        ts, I = Igrid(b)
        step = 8
        sel = list(range(0, NI + 1, step))
        vals = [p(ts[i] + 1) * ts[i] ** (-k) * (1 + I[i]) for i in sel]
        V = (b + 1) * p(b + 1) * (b + 1) ** (-k) * (1 + I[-1]) + k * simpson(vals, step / NI)
        return 2 / V
    if abs(k - 0.5) < 1e-12:
        return 1.0, A_of(1.0), beta_eq(1.0)
    lo, hi = (1.05, 1.9) if k < 1 else (1.5, 2.5)
    flo = beta_eq(lo)
    for _ in range(36):
        mid = (lo + hi) / 2
        fm = beta_eq(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    b = (lo + hi) / 2
    return b, A_of(b), beta_eq(b)


def hurwitz_H(n):
    """Hurwitz class number H(n) (exact Fraction), H(0) = -1/12."""
    if n == 0:
        return Fr(-1, 12)
    if n % 4 not in (0, 3):
        return Fr(0)
    tot = Fr(0)
    a = 1
    while 3 * a * a <= n:
        for b in range(-a + 1, a + 1):
            if (b * b + n) % (4 * a) != 0:
                continue
            c = (b * b + n) // (4 * a)
            if c < a:
                continue
            if (abs(b) == a or a == c) and b < 0:
                continue
            if a == b == c:
                tot += Fr(1, 3)
            elif b == 0 and a == c:
                tot += Fr(1, 2)
            else:
                tot += 1
        a += 1
    return tot


def pshift1(a):
    """a(s + 1) for a polynomial a (exact Taylor shift)."""
    out = [Fr(0)]
    for k, c in enumerate(a):
        term = [Fr(c)]
        for _ in range(k):
            term = pmul(term, [1, 1])
        out = padd(out, term)
    return out


def lp_der(e):
    """d/du of sum c u^k (ln u)^j, stored as {(k, j): c}."""
    out = {}
    for (k, j), c in e.items():
        if k != 0:
            out[(k - 1, j)] = out.get((k - 1, j), 0) + c * k
        if j != 0:
            out[(k - 1, j - 1)] = out.get((k - 1, j - 1), 0) + c * j
    return {key: v for key, v in out.items() if v != 0}


def lp_eval(e, u):
    """Value at rational u > 0 as {j: coefficient of (ln u)^j} (ln u kept as a formal symbol)."""
    out = {}
    for (k, j), c in e.items():
        out[j] = out.get(j, 0) + c * Fr(u) ** k
    return out


def qw_mul(x, y):
    """Product in Q(sqrt2)[w]; elements {(j, r): c} mean sum c w^j sqrt2^r, r in {0, 1}."""
    out = {}
    for (j1, r1), c1 in x.items():
        for (j2, r2), c2 in y.items():
            key = (j1 + j2, (r1 + r2) % 2)
            out[key] = out.get(key, 0) + c1 * c2 * (2 if r1 and r2 else 1)
    return {key: v for key, v in out.items() if v != 0}


def qw_add(x, y):
    out = dict(x)
    for key, c in y.items():
        out[key] = out.get(key, 0) + c
    return {key: v for key, v in out.items() if v != 0}


def qw_scale(x, c):
    return {key: v * c for key, v in x.items() if v * c != 0}


def ev_der(e):
    """d/dv of sum c v^k e^{sigma v}, stored as {(k, sigma): c}."""
    out = {}
    for (k, sg), c in e.items():
        if k != 0:
            out[(k - 1, sg)] = out.get((k - 1, sg), 0) + c * k
        if sg != 0:
            out[(k, sg)] = out.get((k, sg), 0) + c * sg
    return {key: v for key, v in out.items() if v != 0}


def ev_eval(e, ep, em, wv):
    """Value of sum c v^k e^{sigma v} given the values ep = e^v, em = e^{-v}, wv = v in Q(sqrt2)[w]."""
    tot = {}
    for (k, sg), c in e.items():
        val = {(0, 0): Fr(1)}
        for _ in range(k):
            val = qw_mul(val, wv)
        if sg == 1:
            val = qw_mul(val, ep)
        elif sg == -1:
            val = qw_mul(val, em)
        tot = qw_add(tot, qw_scale(val, c))
    return tot


def f3_euler_theta():
    header("F3  Euler's square: beta-sieve diagnosis; theta cube: class-number representation")
    sec = "F3"
    # (a) adjoint equations, by exact polynomial arithmetic: (s q)' = kappa (q(s) + q(s+1)) for
    #     q_1 = s - 1 (kappa = 1) and q_{1/2} = 1 (kappa = 1/2); q_1 does not solve the p-equation.
    for kap, qpol in ((Fr(1), [-1, 1]), (Fr(1, 2), [1])):
        lhs = pder(pmul([0, 1], qpol))
        EX(lhs == pscale(padd(qpol, pshift1(qpol)), kap), sec, "(s q)' = k q(s) + k q(s+1), k = %s" % kap)
    EX(pder(pmul([0, 1], [-1, 1])) != padd([-1, 1], pscale(pshift1([-1, 1]), -1)), sec, "q_1 not a p-solution")
    # (b) kappa = 1, every beta > 1 (MAJOR-2): on [beta, beta+1], F = A/t, f = A I(t)/t with
    #     I(t) = ln(t-1) - ln(beta-1).  In the formal basis (1, ln beta, ln(beta-1)) the beta-equation
    #     defect <Psi_0, q_1>(beta+1) = LHS - RHS equals beta - 2: it vanishes only at beta = 2, although
    #     F, f -> 1 for every beta.  Integrals use the antiderivative 2u - u ln u of 1 - ln u, whose
    #     derivative is verified symbolically; I' = (t-1)^{-1} likewise.
    EX(lp_der({(0, 1): Fr(1)}) == {(-1, 0): Fr(1)}, sec, "d/du ln u = 1/u")
    Fanti = {(1, 0): Fr(2), (1, 1): Fr(-1)}
    EX(lp_der(Fanti) == {(0, 0): Fr(1), (0, 1): Fr(-1)}, sec, "d/du (2u - u ln u) = 1 - ln u")
    for beta in (Fr(3, 2), Fr(2), Fr(5, 2), Fr(3), Fr(4)):
        # LHS = (beta+1) q_1(beta+1) Psi_0(beta+1), Psi_0(t) = (1 - I(t))/t, I(beta+1) = Lb - Lc
        c = qdiv((beta + 1) * beta, beta + 1)
        lhs = (c, -c, c)
        # RHS = int_beta^{beta+1} t (1 - I(t))/t dt = int_{beta-1}^{beta} (1 + Lc - ln u) du
        Fb = lp_eval(Fanti, beta)            # coefficients of (ln beta)^j
        Fc = lp_eval(Fanti, beta - 1)        # coefficients of (ln(beta-1))^j
        rhs = (Fb.get(0, 0) - Fc.get(0, 0), Fb.get(1, 0), -Fc.get(1, 0) + 1)
        diff = tuple(x - y for x, y in zip(lhs, rhs))
        EX(diff == (beta - 2, 0, 0), sec, "kappa=1: beta-equation defect = A(beta - 2)")
    # (c) kappa = 1/2, beta = 1: t = cosh^2 v turns I(t) = ln(sqrt t + sqrt(t-1)) into v and
    #     t^{-1/2} dt into 2 sinh v dv; values in Q(sqrt2)[w], w = ln(1 + sqrt2).
    ep, em, wv = {(0, 0): Fr(1), (0, 1): Fr(1)}, {(0, 0): Fr(-1), (0, 1): Fr(1)}, {(1, 0): Fr(1)}
    EX(qw_mul(ep, em) == {(0, 0): Fr(1)}, sec, "e^w e^-w = 1")
    cosh_w = qw_scale(qw_add(ep, em), Fr(1, 2))
    sinh_w = qw_scale(qw_add(ep, qw_scale(em, -1)), Fr(1, 2))
    EX(cosh_w == {(0, 1): Fr(1)} and sinh_w == {(0, 0): Fr(1)}, sec, "cosh w = sqrt2, sinh w = 1")
    EX(qw_mul(cosh_w, cosh_w) == {(0, 0): Fr(2)}, sec, "t = cosh^2 w = 2 = beta + 1")
    integrand = {(0, 1): Fr(1), (1, 1): Fr(-1), (0, -1): Fr(-1), (1, -1): Fr(1)}   # (1-v)(e^v - e^-v)
    G = {(0, 1): Fr(2), (1, 1): Fr(-1), (1, -1): Fr(-1)}                           # (2-v)e^v - v e^-v
    EX(ev_der(G) == integrand, sec, "G' = (1-v)(e^v - e^-v)")
    # RHS = kappa int_1^2 q(t+1) Psi_0(t) dt = (1/2) [G(w) - G(0)]   (q_{1/2} = 1)
    rhs = qw_scale(qw_add(ev_eval(G, ep, em, wv), qw_scale(ev_eval(G, {(0, 0): Fr(1)}, {(0, 0): Fr(1)}, {}), -1)),
                   Fr(1, 2))
    lhs = {(0, 1): Fr(1), (1, 1): Fr(-1)}        # 2 q(2) 2^{-1/2} (1 - I(2)) = sqrt2 (1 - w)
    EX(rhs == lhs, sec, "kappa=1/2 beta=1: both sides = A sqrt2 (1 - w)")
    print("  exact: adjoint equations of q_1, q_1/2 (polynomial arithmetic); kappa=1 beta-equation defect "
          "= A(beta-2) for beta in {3/2, 2, 5/2, 3, 4}; kappa=1/2, beta=1 identity in Q(sqrt2)[ln(1+sqrt2)]")
    t0 = time.time()
    out = []
    for lab, kn, kd in (("1/2", 1, 2), ("1", 1, 1), ("3/4", 3, 4)):
        b, A, res = _float_beta_sieve(kn, kd)
        out.append((lab, b, A, res))
    print("  [finite] adjoint-quadrature evaluation (floats, %.1fs):" % (time.time() - t0))
    for kap, b, A, res in out:
        print("    kappa=%-4s beta=%.7f  A=%.7f  (residual %.1e)" % (kap, b, A, res))
    print("    reference values: A_1 = 2e^gamma = 3.5621448, A_1/2 = 2 sqrt(e^gamma/pi) = 1.5058990, "
          "A_Sel(3/4) = 2.3830258 ; implied lower frequency A_Sel/(3 pi A_3/4) = 0.11483 (vs 1/(3 pi) = 0.10610)")
    # (c) theta cube: r_3(n) = 12 (H(4n) - 2 H(n)) (Gauss-Hurwitz; External input) exact for n <= 400
    NMAX = 400
    r3 = [0] * (4 * NMAX + 1)
    lim = iroot(4 * NMAX, 2) + 1
    for x in range(-lim, lim + 1):
        for y in range(-lim, lim + 1):
            s2 = x * x + y * y
            if s2 > 4 * NMAX:
                continue
            z = 0
            while s2 + z * z <= 4 * NMAX:
                r3[s2 + z * z] += 1 if z == 0 else 2
                z += 1
    Hc = {}
    for n in range(0, 4 * NMAX + 1):
        if n % 4 in (0, 3) or n == 0:
            Hc[n] = hurwitz_H(n)
    for n in range(1, NMAX + 1):
        EX(r3[n] == 12 * (Hc.get(4 * n, Fr(0)) - 2 * Hc.get(n, Fr(0))), sec, "Gauss-Hurwitz n=%d" % n)
        if 4 * n <= 4 * NMAX:
            EX(r3[4 * n] == r3[n], sec, "r3(4n) = r3(n)")
    EX(r3[0] == 1 == 12 * (Hc[0] - 2 * Hc[0]), sec, "n = 0 term")
    print("  r_3(n) = 12(H(4n) - 2H(n)) and r_3(4n) = r_3(n) verified exactly for 1 <= n <= %d" % NMAX)
    # scope of representation inertness (Minor-7): for n = 7 mod 8, r_3(n) = 0 but H(n) > 0, and the
    # terms cancel only in the recombination H(4n) - 2H(n); H and H_4 separately are not r_3-data
    n7 = [n for n in range(1, NMAX + 1) if n % 8 == 7]
    for n in n7:
        EX(r3[n] == 0 and Hc[n] > 0 and Hc[4 * n] == 2 * Hc[n], sec, "n = 7 mod 8: r3 = 0 < H(n)")
    print("  %d values n = 7 mod 8, n <= %d: r_3(n) = 0, H(n) > 0 and H(4n) = 2H(n) (cancellation)" % (len(n7), NMAX))


# =====================================================================================
# F4  Partition constant (shape check) and the equality-boundary cube C_1(3)^3
# =====================================================================================

def f4_partition_cube():
    header("F4  P_b = 1/E_b: restricted-shape transposition; C_1(3)^3 finite exclusion")
    sec = "F4"
    # (a) E_q(q) = sum_k q^k/(q;q)_k = 1/(q;q)_inf = sum p(n) q^n : exact to degree 80
    N = 80
    pn = [0] * (N + 1)
    pn[0] = 1
    for n in range(1, N + 1):
        tot = 0
        k = 1
        while True:
            g1 = k * (3 * k - 1) // 2
            if g1 > n:
                break
            sgn = 1 if k % 2 == 1 else -1
            tot += sgn * pn[n - g1]
            g2 = k * (3 * k + 1) // 2
            if g2 <= n:
                tot += sgn * pn[n - g2]
            k += 1
        pn[n] = tot
    acc = [0] * (N + 1)
    for k in range(0, N + 1):
        # q^k / (q;q)_k  = q^k * prod_{j<=k} 1/(1-q^j)
        ser = [0] * (N + 1)
        if k <= N:
            ser[k] = 1
        for j in range(1, k + 1):
            for i in range(j, N + 1):
                ser[i] += ser[i - j]
        for i in range(N + 1):
            acc[i] += ser[i]
    EX(acc == pn, sec, "E_q(q) = partition generating function")
    print("  E_q(q) = sum q^k/(q;q)_k = sum p(n) q^n verified to degree %d: the LLM 2016 Theorem 2 number"
          " tau = E_{1/d}(1/d) is the partition constant P_d" % N)
    # run <-> approximation shape: a run of length L of digit c after position n in base b gives
    # |P_b - A/((b-1) b^n)| <= b^{-n-L};  check the algebra exactly on random digit strings
    rnd = random.Random(41)
    for _ in range(300):
        b = rnd.randint(2, 10)
        n = rnd.randint(1, 30)
        L = rnd.randint(1, 30)
        c = rnd.randint(0, b - 1)
        pre = rnd.randint(0, b ** n - 1)
        tail = Fr(rnd.randint(0, 10 ** 6), 10 ** 6)
        xval = Fr(pre, b ** n) + c * Fr(b ** L - 1, (b - 1) * b ** (n + L)) + tail * Fr(1, b ** (n + L))
        Aint = pre * (b - 1) + c
        EX(abs(xval - Fr(Aint, (b - 1) * b ** n)) <= Fr(1, b ** (n + L)), sec, "run shape")
    print("  run-shape lemma checked on 300 random digit strings: runs of P_b <-> approximations A/((b-1) b^n)")
    # (b) C_1(3)^3 = sum_m c_m 4^{-m}, c_m = sum_{i^3+j^3+k^3=m, ordered} 3^{-(v(i)+v(j)+v(k))}
    MMAX = 60000
    W = 220
    top = MMAX + W
    cub = []
    i = 1
    while i ** 3 <= top:
        cub.append(i)
        i += 1

    def v3(x):
        e = 0
        while x % 3 == 0:
            x //= 3
            e += 1
        return e
    E = 3 * max(v3(x) for x in cub) + 1
    c3E = [0] * (top + 1)                  # c_m * 3^E (integers)
    for a in cub:
        for b2 in cub:
            s2 = a ** 3 + b2 ** 3
            if s2 >= top:
                break
            for c in cub:
                m = s2 + c ** 3
                if m > top:
                    break
                c3E[m] += 3 ** (E - v3(a) - v3(b2) - v3(c))
    mod = 3 ** E
    Nmod = 0
    best = None
    rows = []
    # depth e_M via R_M * 3^E mod 3^E
    nonzero = [m for m in range(top + 1) if c3E[m]]
    nz_next = {}
    j = len(nonzero) - 1
    nxt = None
    for m in range(top, -1, -1):
        nz_next[m] = nxt
        if c3E[m]:
            nxt = m
    for M in range(1, MMAX + 1):
        Nmod = (4 * Nmod + c3E[M]) % mod
        if Nmod == 0:
            e = 0
        else:
            vv = 0
            t = Nmod
            while t % 3 == 0:
                t //= 3
                vv += 1
            e = E - vv
        mp = nz_next[M]
        if mp is None or mp - M < 30:
            continue
        # T_M <= sum_{M<m<=M+W} c_m 4^{M-m} + sum_{m>M+W} m 4^{M-m}  (c_m <= m^{2/3} <= m)
        Tup = sum(Fr(c3E[m], mod) * Fr(1, 4 ** (m - M)) for m in range(M + 1, M + W + 1) if c3E[m])
        Tup += Fr(4 * (M + W + 2), 3 * 4 ** W)
        vbound = qdiv(1, 3 ** e * Tup)
        rows.append((vbound, M, mp, e))
        if best is None or vbound > best[0]:
            best = (vbound, M, mp, e)
    # reproduce GF-55's certificate at M = 3331
    gf55 = [r for r in rows if r[1] == 3331]
    EX(len(gf55) == 1 and gf55[0][2] == 3377 and gf55[0][3] == 6, sec, "GF-55 shift reproduced")
    EX(gf55[0][0] > 6636 * 10 ** 21, sec, "GF-55 exclusion 6.636e24 reproduced")
    vb, M, mp, e = best
    EX(vb > 10 ** 30, sec, "new exclusion")
    digits = len(str(vb.numerator // vb.denominator)) - 1
    lead = str(vb.numerator // vb.denominator)[:4]
    print("  C_1(3)^3: GF-55 shift M=3331 (gap to 3377, e_M=6) reproduced: excludes v <= %s" % dec(gf55[0][0] * Fr(1, 10 ** 24), 3)
          + "e24")
    print("  best shift up to M=%d: M=%d, next support point %d (gap %d), depth e_M=%d:" % (MMAX, M, mp, mp - M, e))
    print("    C_1(3)^3 != u/v for every integer 1 <= v <= %s.%se%d" % (lead[0], lead[1:], digits))
    big = sorted(rows, reverse=True)[:5]
    print("    top shifts:", "; ".join("M=%d gap=%d e=%d" % (r[1], r[2] - r[1], r[3]) for r in big))
    return vb


# =====================================================================================
# AST zero-float self-check
# =====================================================================================

def ast_zero_float_check():
    header("AST zero-float check of all non-_float_ code")
    src = open(__file__, encoding="utf-8").read()
    tree = ast.parse(src)
    bad = []
    allowed_div = {"qdiv"}
    n_pow = [0]

    def bad_exponent(e):
        """A literal exponent that is negative, non-integer or complex (dynamic exponents are
        nonnegative integers by construction and are not literals)."""
        if isinstance(e, ast.UnaryOp) and isinstance(e.op, ast.USub):
            return isinstance(e.operand, ast.Constant)
        return isinstance(e, ast.Constant) and not isinstance(e.value, int)

    def scan(node, fname):
        for sub in ast.walk(node):
            if isinstance(sub, ast.Constant) and isinstance(sub.value, (float, complex)):
                bad.append((fname, sub.lineno, "float/complex literal"))
            if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name) and sub.func.id in ("float", "complex"):
                bad.append((fname, sub.lineno, "%s()" % sub.func.id))
            if isinstance(sub, ast.BinOp) and isinstance(sub.op, ast.Pow):
                n_pow[0] += 1
                if bad_exponent(sub.right):
                    bad.append((fname, sub.lineno, "negative/non-integer literal exponent"))
            if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name) and sub.func.id == "pow":
                n_pow[0] += 1
                # 2-argument pow must not have a bad literal exponent; 3-argument pow is modular (int)
                if len(sub.args) == 2 and bad_exponent(sub.args[1]):
                    bad.append((fname, sub.lineno, "pow() with negative/non-integer literal exponent"))
            if isinstance(sub, ast.Attribute) and isinstance(sub.value, ast.Name) and sub.value.id == "math" \
                    and sub.attr not in ("gcd",):
                bad.append((fname, sub.lineno, "math.%s" % sub.attr))
            if isinstance(sub, ast.BinOp) and isinstance(sub.op, ast.Div) and fname not in allowed_div:
                bad.append((fname, sub.lineno, "true division"))
            if isinstance(sub, ast.AugAssign) and isinstance(sub.op, ast.Div) and fname not in allowed_div:
                bad.append((fname, sub.lineno, "true division"))
    n_fun = 0
    exact_calls = 0
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            if node.name.startswith("_float_"):
                continue
            n_fun += 1
            scan(node, node.name)
            for sub in ast.walk(node):
                if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name) and sub.func.id in ("EX", "EN"):
                    exact_calls += 1
        elif isinstance(node, (ast.Assign, ast.Expr, ast.If)):
            scan(node, "<module>")
    # the [finite] print lines inside f3 use only floats returned by _float_ functions via % formatting:
    # formatting is not arithmetic; allow the explicit literals there to be absent (checked above).
    if bad:
        for b in bad:
            print("  violation:", b)
    EX(not bad, "AST", "zero-float violations: %s" % bad[:5])
    print("  %d exact-zone functions scanned, %d EX/EN call sites: no float literal, float(), math.* "
          "(except gcd) or '/' outside qdiv" % (n_fun, exact_calls))
    print("  also: no complex literal or complex(); %d power expressions (** and pow) inspected, none with a "
          "negative or non-integer literal exponent; 3-argument pow is modular" % n_pow[0])


def main():
    f10_dimensions()
    f1a_thresholds()
    f1b_primitives()
    f1c_certificates()
    f1d_parameters()
    f1e_strips()
    f1f_rational()
    f2_reciprocal()
    f2_heuristic()
    f3_euler_theta()
    f4_partition_cube()
    ast_zero_float_check()
    header("Summary of exact certificate counts")
    te = ti = 0
    for sec in sorted(COUNTS):
        e, n = COUNTS[sec]
        te += e
        ti += n
        print("  %-6s [exact] %8d   [encl] %6d" % (sec, e, n))
    print("  TOTAL  [exact] %8d   [encl] %6d   (all assertions passed; %.1fs)" % (te, ti, time.time() - T_START))
    return 0


if __name__ == "__main__":
    sys.exit(main())
