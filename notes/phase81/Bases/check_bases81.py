"""Phase 81 Package E: exact checker.

Parts
  A  Liouville witness x = 1 + sum 10^(-k!): the non-square exponent mu_sq(x^2) is 3.
  B  Tribonacci base: language, Parry law, norm form, separation inequalities, tests.
  C  Transition-count arithmetic for the four constant dossiers (BC-14, 15, 19, 20).

Stdlib only.  Proof-bearing statements use integers, Fractions and exact arithmetic in
Q(beta) with beta^3 = beta^2 + beta + 1 (elements are triples of Fractions).  Real
constants enter only through integer enclosures.  No assertion statement is used, so
`python3 -I -B` and `python3 -I -B -O` must print byte-identical output.  Finite
computations are finite measurements: they certify the printed row and nothing else.
Decimal columns marked "display" are not certified; printed bounds are rounded outward.
"""
import sys
import time
from decimal import Decimal, getcontext, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as Fr
from itertools import product
from math import factorial, gcd, isqrt

sys.set_int_max_str_digits(0)
getcontext().prec = 60
OUT = []
MARG = Decimal(10) ** -50


_T0 = [time.time()]


def tick(tag):
    if '--time' in sys.argv:
        sys.stderr.write('%s %.1fs\n' % (tag, time.time() - _T0[0]))


def say(*a):
    OUT.append(" ".join(str(t) for t in a))


NCHECK = [0]


def require(cond, msg="failed exact check"):
    NCHECK[0] += 1
    if not cond:
        raise ArithmeticError(msg)


def fl(x, pl=4):
    with localcontext() as c:
        c.prec = 120
        return str(x.quantize(Decimal(1).scaleb(-pl), rounding=ROUND_FLOOR))


def ce(x, pl=4):
    with localcontext() as c:
        c.prec = 120
        return str(x.quantize(Decimal(1).scaleb(-pl), rounding=ROUND_CEILING))


def rd(x, pl=4):
    with localcontext() as c:
        c.prec = 120
        return str(x.quantize(Decimal(1).scaleb(-pl)))


def dec(f, prec=70):
    with localcontext() as c:
        c.prec = prec
        return Decimal(f.numerator) / Decimal(f.denominator)


def ln_int(n):
    with localcontext() as c:
        c.prec = 90
        v = Decimal(n).ln()
    return v - MARG, v + MARG


def log10_int(n):
    """(lo, hi) enclosure of log10 of a positive integer, any size."""
    s = str(n)
    lead = int(s[:30])
    e = len(s) - 30 if len(s) > 30 else 0
    with localcontext() as c:
        c.prec = 90
        v = Decimal(lead).log10() + e
    return v - MARG, v + MARG


# ==========================================================================
# PART A.  The Liouville witness and the exact non-square exponent
# ==========================================================================
def Uj(j):
    f = factorial(j)
    return 10 ** f + sum(10 ** (f - factorial(k)) for k in range(1, j + 1))


def is_sq(n):
    r = isqrt(n)
    return r * r == n


def cf_rows(num, den):
    """Convergents of num/den: list of (q_n, a_{n+1}, p_n) for all but the last."""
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


def part_a():
    say("=== PART A. x = 1 + sum_k 10^(-k!),  y = x^2,  restricted exponent mu_sq(y) ===")
    # A1 definitions
    for j in range(3, 8):
        u = Uj(j)
        f = factorial(j)
        require(u % 10 == 1, "U_j = 1 mod 10")
        require(gcd(u, 10) == 1, "x_j reduced")
        require(is_sq(10 ** (2 * f)), "10^(2 j!) is a square")
    say("A1  U_j = 1 (mod 10), x_j = U_j/10^(j!) reduced, s_j = x_j^2 = U_j^2/10^(2 j!) reduced with square denominator, j = 3..7: ok")
    # A2 upper bound table (Phase 80 Theorem 5, restated for the record)
    rowsb = []
    for j in range(4, 15):
        f = factorial(j)
        # Q'_{j-1} = 10^(j! - 2 (j-1)!) / 9 ;  bound = 1 + (log 2 + 2 j! log 10) / log Q'_{j-1}
        l10hi = ln_int(10)[1]
        l2hi = ln_int(2)[1]
        lq_lo = (factorial(j) - 2 * factorial(j - 1)) * ln_int(10)[0] - ln_int(9)[1]
        b = 1 + (l2hi + 2 * f * l10hi) / lq_lo
        rowsb.append((j, ce(b)))
    say("A2  upper bound 1 + (log 2 + 2 j! log 10)/log Q'_(j-1) on non-square exponents for q in (Q'_(j-1), Q'_j], rounded up:")
    say("    " + ", ".join("j=%d: %s" % r for r in rowsb))
    # A2b: exact separation inequality that gives it, j = 4..7
    for j in range(4, 8):
        f = factorial(j)
        f1 = factorial(j + 1)
        qprime = 10 ** (f1 - 2 * f) // 9
        require(9 * qprime * 10 ** (2 * f) <= 10 ** f1, "q <= Q'_j gives y - s_j < 1/(2 q 10^(2 j!))")
    say("A2b exact: 9 Q'_j 10^(2 j!) <= 10^((j+1)!) for j = 4..7 (so 4.5*10^(-(j+1)!) <= 1/(2 Q'_j 10^(2 j!)))")
    # A3 the exceptional non-square rationals r_j
    say("A3  r_j = U_j^2 (m_j + 3) / (10^(2 j!) (m_j - 1)),  m_j = 2 U_j 10^((j+1)! - j!)   [Pade-type rewriting of x_(j+1)^2]")
    say("    columns: j, digits of Q*, exponent lower bound E_j (rounded down), 3(j+1)/(j+3) display, a_(n+1) >= 10^k (k)")
    summary = {}
    for j in range(4, 8):
        f, f1, f2 = factorial(j), factorial(j + 1), factorial(j + 2)
        u = Uj(j)
        m = 2 * u * 10 ** (f1 - f)
        P = u * u * (m + 3)
        Qs = 10 ** (2 * f) * (m - 1)
        require(m % 4 == 0, "m divisible by 4")
        require(not is_sq(Qs), "denominator is not a square")  # m-1 = 3 mod 4
        require(not is_sq(m - 1), "m-1 is not a square")
        require(gcd(P, Qs) == 1, "r_j reduced")
        # y enclosure from x_{j+1}: x in [x_{j+1}, x_{j+1} + (10/9) 10^(-(j+2)!)]
        sc = 10 ** f2                      # x scaled by sc
        xlo = Uj(j + 1) * 10 ** (f2 - f1)
        xhi = xlo + 2                      # (10/9) < 2
        S = sc * sc
        ylo, yhi = xlo * xlo, xhi * xhi    # y in [ylo/S, yhi/S]
        # |y - P/Qs| < 10^(-3 (j+1)!)  <=>  |N Qs - P S| * 10^(3 (j+1)!) < S * Qs
        T3 = 10 ** (3 * f1)
        for N in (ylo, yhi):
            require(abs(N * Qs - P * S) * T3 < S * Qs, "|y - r_j| < 10^(-3 (j+1)!)")
        # Legendre: 2 Qs^2 < 10^(3 (j+1)!)  => r_j is a convergent of y
        require(2 * Qs * Qs < T3, "Legendre condition")
        # a_{n+1} >= 1/(q^2 err) - 2 >= 10^(3(j+1)!)/Qs^2 - 2
        lower_a = T3 // (Qs * Qs) - 2
        k = len(str(lower_a)) - 1
        # exponent: -log(err)/log(Qs) >= 3 (j+1)! ln10 / ln Qs, Qs < 2.3 * 10^((j+1)! + 2 j!)
        require(Qs < 23 * 10 ** (f1 + 2 * f - 1), "size of Q*")
        l10_q_hi = (f1 + 2 * f - 1) + log10_int(23)[1]
        e_lo = Decimal(3 * f1) / l10_q_hi
        formula = Decimal(3 * (j + 1)) / Decimal(j + 3)
        say("    j=%d  digits(Q*)=%d  E_j >= %s  3(j+1)/(j+3)=%s  k=%d" % (j, len(str(Qs)), fl(e_lo), rd(formula), k))
        summary[j] = (P, Qs, k)
    # A3b: limit of the exponent formula
    say("A3b E_j >= 3 (j+1)! / ((j+1)! + 2 j! + 1) -> 3 as j -> infinity; the upper bound of A2 -> 3 as well, hence mu_sq(y) = 3")
    lim_rows = []
    for j in (10, 20, 50, 100, 1000):
        # exact rational lower bound of exponent: 3 (j+1)! / ((j+1)! + 2 j! + 1), computed as 3 (j+1)/(j + 3 + 1/j!) >= 3 (j+1)/(j+4)
        lim_rows.append((j, fl(dec(Fr(3 * (j + 1), j + 4)))))
    say("    3(j+1)/(j+4) for j = 10, 20, 50, 100, 1000: " + ", ".join("%d: %s" % r for r in lim_rows))
    # A4 comparison with the continued fraction of the proxy s_7 (finite measurement)
    J = 7
    fJ = factorial(J)
    uJ = Uj(J)
    rows = cf_rows(uJ * uJ, 10 ** (2 * fJ))
    say("A4  continued fraction of the proxy s_7 = U_7^2/10^(10080): %d partial quotients (finite measurement)" % len(rows))
    say("    convergents with a_(n+1) >= 10^20 and q_n < 10^8000 (digits of q_n, digits of a_(n+1), square?, exponent log a/log q display):")
    big = []
    for (q, t, p) in rows:
        if len(str(t)) >= 20 and len(str(q)) < 8000 and q > 1:
            sq = is_sq(p) and is_sq(q)
            ex = Decimal(len(str(t)) - 1) / Decimal(len(str(q)) - 1)
            big.append((len(str(q)), len(str(t)), sq, ex))
            say("      q:%5d  a:%5d  %-10s  %s" % (len(str(q)), len(str(t)), "SQUARE" if sq else "non-square", rd(ex)))
    # which of those equals r_j?
    idx = {(q, p): t for (q, t, p) in rows}
    for j in (4, 5, 6):
        P, Qs, k = summary[j]
        found = (Qs, P) in idx
        require(found, "r_j is a convergent of the proxy")
        a_actual = idx[(Qs, P)]
        require(len(str(a_actual)) - 1 >= k, "proxy partial quotient respects the rigorous lower bound")
        say("    r_%d is the convergent with q_n = Q*_%d: proven a_(n+1) >= 10^%d, proxy has %d digits (a_(n+1) ~ 10^((j-3) j!) = 10^%d)" % (j, j, k, len(str(a_actual)), (j - 3) * factorial(j)))
    # squares s_j: partial quotient after
    for j in (4, 5, 6):
        q = 10 ** (2 * factorial(j))
        u = Uj(j)
        t = idx[(q, u * u)]
        require(is_sq(u * u) and is_sq(q), "s_j is a convergent square")
        say("    s_%d (square) has next partial quotient with %d digits; (j-3) j! = %d" % (j, len(str(t)), (j - 3) * factorial(j)))
    say("A5  verdict: mu(y) = infinity (squares s_j), mu_sq(y) = 3 exactly (r_j non-square, E_j -> 3; separation from the s_j gives <= 3); not 2")
    # A6: the exponent 3 is attained by no single non-square fraction (Theorem 1(iv))
    #   (analytic range) q > Q'_6: j >= 7, Q'_(j-1) < q <= Q'_j; case q^2 > 2*10^(2 j!) uses A2b; case q^2 <= 2*10^(2 j!)
    #   uses the convergent gap q_(k+1) <= Q*_(j-1) and needs (Q'_(j-1))^2 >= 2 Q*_(j-1), i.e. 10^(j! - 6 (j-1)!) >= 81 * 4.6
    gap = []
    for j in range(7, 15):
        ej = factorial(j) - 6 * factorial(j - 1)
        require(ej >= 3, "(Q'_(j-1))^2 >= 2 Q*_(j-1) (up to the stated constants)")
        gap.append("j=%d: %d" % (j, ej))
    for j in (4, 5, 6):
        require(summary[j][1] ** 2 > 2 * 10 ** (2 * factorial(j + 1)), "Q*_j > sqrt(2) 10^((j+1)!)")
    say("A6  no non-square p/q (q >= 2) has |y - p/q| <= q^(-3).  Analytic range q > Q'_6 (j >= 7): exponent e_j = j! - 6 (j-1)! with e_j >= 3, so 10^(e_j) >= 1000 > 374 (j = 7..14; e_j = (j-6)(j-1)! increases): " + ", ".join(gap) + "; Q*_j > sqrt(2) 10^((j+1)!) for j = 4..6")
    #   q = 2: y in (1.2321, 1.2322), the fractions p/2 (p odd) nearest to y are 1/2 and 3/2
    f7_, f8_ = factorial(7), factorial(8)
    ylo2 = Fr(Uj(3) ** 2, 10 ** (2 * 6))
    yhi2 = Fr(Uj(3) + 1, 10 ** 6) ** 2
    require(Fr(12321, 10000) < ylo2 and yhi2 < Fr(12322, 10000), "y in (1.2321, 1.2322)")
    require(Fr(3, 2) - Fr(12322, 10000) > Fr(1, 8) and Fr(12321, 10000) - Fr(1, 2) > Fr(1, 8), "q = 2: |y - p/2| > 1/8")
    #   finite range 3 <= q <= 10^3600 >= Q'_6: every p/q with |y - p/q| <= q^(-3) is a convergent of z = s_7 (Legendre, since
    #   |z - p/q| <= q^(-3) + 5/T < 1/(2 q^2)), so it suffices to test the non-square convergents of s_7 with q <= 10^3600
    Nn = Uj(7) ** 2
    Dd = 10 ** (2 * f7_)
    TT = 10 ** f8_
    require(((Uj(8) + 1) ** 2 - Uj(7) ** 2 * 10 ** (2 * (f8_ - f7_))) * TT < 5 * 10 ** (2 * f8_), "0 < y - s_7 < 5*10^(-8!)")
    require(Uj(8) ** 2 > Uj(7) ** 2 * 10 ** (2 * (f8_ - f7_)), "y > s_7")
    BND = 10 ** 3600
    require(10 ** (factorial(7) - 2 * factorial(6)) // 9 < BND, "Q'_6 < 10^3600")
    a_, b_ = Nn, Dd
    p0, q0, p1, q1 = 1, 0, a_ // b_, 1
    a_, b_ = b_, a_ % b_
    nconv = nsqc = 0
    lDd = log10_int(Dd)
    emax = Decimal(0)
    emax_at = None
    while q1 <= BND:
        if q1 >= 3:
            nconv += 1
            if is_sq(p1) and is_sq(q1):
                nsqc += 1
            else:
                aa = abs(Nn * q1 - p1 * Dd)
                require(aa * q1 * q1 * TT - 5 * q1 ** 3 * Dd > Dd * TT, "|y - p/q| > q^(-3) for a non-square convergent of s_7")
                lqe = log10_int(q1)
                ex = (lqe[0] + lDd[0] - log10_int(aa)[1]) / lqe[1]
                if ex > emax:
                    emax = ex
                    emax_at = (p1, q1)
        if b_ == 0:
            break
        t_ = a_ // b_
        a_, b_ = b_, a_ % b_
        p0, q0, p1, q1 = p1, q1, t_ * p1 + p0, t_ * q1 + q0
    say("A6b finite range 3 <= q <= 10^3600: %d convergents of z = s_7 in that range, %d of them rational squares (skipped), every other one has |z - p/q| - 5*10^(-8!) > q^(-3) exactly (0 < y - z < 5*10^(-8!)); largest exponent among them (display) %s at %s" % (nconv, nsqc, rd(emax, 4), "%d/%d" % emax_at if len(str(emax_at[1])) < 6 else "q with %d digits" % len(str(emax_at[1]))))
    say("    so no reduced non-square p/q with q >= 2 has exponent >= 3, and the value 3 is not attained")


# ==========================================================================
# PART B.  The Tribonacci base
# ==========================================================================
def beta_enclosure(N):
    """integers (lo, hi) with lo/10^N < beta < hi/10^N, hi = lo+1."""
    S = 10 ** N
    lo, hi = 10 ** N, 2 * 10 ** N

    def f(v):
        return v ** 3 - v * v * S - v * S * S - S ** 3

    while hi - lo > 1:
        mid = (lo + hi) // 2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    require(f(lo) < 0 and f(lo + 1) > 0, "beta enclosure")
    return lo, lo + 1


_BE = {}


def bint(N):
    if N not in _BE:
        _BE[N] = beta_enclosure(N)
    return _BE[N]


class K:
    """Element a + b*beta + c*beta^2 of Q(beta), beta^3 = beta^2 + beta + 1."""
    __slots__ = ("a", "b", "c")

    def __init__(self, a=0, b=0, c=0):
        self.a, self.b, self.c = Fr(a), Fr(b), Fr(c)

    def __add__(s, o):
        o = kk(o)
        return K(s.a + o.a, s.b + o.b, s.c + o.c)

    __radd__ = __add__

    def __neg__(s):
        return K(-s.a, -s.b, -s.c)

    def __sub__(s, o):
        o = kk(o)
        return K(s.a - o.a, s.b - o.b, s.c - o.c)

    def __rsub__(s, o):
        return kk(o) - s

    def __mul__(s, o):
        o = kk(o)
        r = [Fr(0)] * 5
        A = (s.a, s.b, s.c)
        B = (o.a, o.b, o.c)
        for i in range(3):
            for k2 in range(3):
                r[i + k2] += A[i] * B[k2]
        # beta^4 = 2 beta^2 + 2 beta + 1 ; beta^3 = beta^2 + beta + 1
        c4, c3 = r[4], r[3]
        return K(r[0] + c3 + c4, r[1] + c3 + 2 * c4, r[2] + c3 + 2 * c4)

    __rmul__ = __mul__

    def __eq__(s, o):
        o = kk(o)
        return s.a == o.a and s.b == o.b and s.c == o.c

    def __hash__(s):
        return hash((s.a, s.b, s.c))

    def is_zero(s):
        return s.a == 0 and s.b == 0 and s.c == 0

    def is_rational(s):
        return s.b == 0 and s.c == 0

    def interval(s, N=120):
        bl, bh = bint(N)
        S = Fr(10 ** N)
        b1l, b1h = Fr(bl) / S, Fr(bh) / S
        b2l, b2h = b1l * b1l, b1h * b1h
        lo = s.a + (s.b * b1l if s.b >= 0 else s.b * b1h) + (s.c * b2l if s.c >= 0 else s.c * b2h)
        hi = s.a + (s.b * b1h if s.b >= 0 else s.b * b1l) + (s.c * b2h if s.c >= 0 else s.c * b2l)
        return lo, hi

    def sign(s):
        if s.is_zero():
            return 0
        for N in (60, 120, 240, 480, 960):
            lo, hi = s.interval(N)
            if lo > 0:
                return 1
            if hi < 0:
                return -1
        raise ArithmeticError("sign undecided")

    def floor(s):
        if s.is_rational():
            return s.a.numerator // s.a.denominator
        for N in (60, 120, 240, 480, 960):
            lo, hi = s.interval(N)
            fl_lo = lo.numerator // lo.denominator
            fl_hi = hi.numerator // hi.denominator
            if fl_lo == fl_hi:
                return fl_lo
        raise ArithmeticError("floor undecided")

    def dec(s, prec=40):
        lo, hi = s.interval(120)
        return dec((lo + hi) / 2, prec)

    def lt(s, o):
        return (kk(o) - s).sign() > 0


def kk(x):
    return x if isinstance(x, K) else K(x)


BETA = K(0, 1, 0)
BINV = K(-1, -1, 1)        # beta^-1 = beta^2 - beta - 1
ONE = K(1)


def kmin(x, y):
    return x if x.lt(y) or x == y else y


def kmax(x, y):
    return y if x.lt(y) else x


def kpow(x, n):
    r = ONE
    for _ in range(n):
        r = r * x
    return r


def norm_k(x):
    """norm of a + b beta + c beta^2 = determinant of multiplication matrix (a rational number)."""
    cols = [x * ONE, x * BETA, x * (BETA * BETA)]
    M = [[c.a, c.b, c.c] for c in cols]
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def real_floor_frac(z):
    f = z.floor()
    return f, z - K(f)


def part_b():
    say("")
    tick("A done")
    say("=== PART B. Tribonacci constant beta: x^3 = x^2 + x + 1 ===")
    # B1 arithmetic of beta
    require(BETA * BETA * BETA == BETA * BETA + BETA + 1, "beta^3 = beta^2 + beta + 1")
    require(BETA * BINV == ONE, "beta^-1")
    lo, hi = BETA.interval(60)
    say("B1  beta in [%s, %s] (certified), beta^-1 = beta^2 - beta - 1 = %s, norm(beta) = %s (a unit), disc(x^3-x^2-x-1) = -44" % (fl(dec(lo)), ce(dec(hi)), rd(BINV.dec()), norm_k(BETA)))
    # irreducibility: no rational root
    require(all(r ** 3 - r ** 2 - r - 1 != 0 for r in (1, -1)), "no rational root => irreducible cubic")
    # discriminant of x^3 + a x^2 + b x + c: a^2b^2 - 4b^3 - 4a^3c - 27c^2 + 18abc  with a=-1,b=-1,c=-1
    a, b, c = -1, -1, -1
    disc = a * a * b * b - 4 * b ** 3 - 4 * a ** 3 * c - 27 * c * c + 18 * a * b * c
    require(disc == -44, "discriminant")
    # conjugates: x^3-x^2-x-1 = (x - beta)(x^2 + (beta-1) x + beta^-1)
    # expand coefficients exactly in Q(beta)
    q1 = BETA - 1
    q0 = BINV
    cx2 = q1 - BETA                    # coefficient of x^2 : (beta-1) - beta = -1
    cx1 = q0 - BETA * q1               # coefficient of x   : beta^-1 - beta (beta-1)
    cx0 = -(BETA * q0)                 # constant           : -beta beta^-1 = -1
    require(cx2 == K(-1) and cx1 == K(-1) and cx0 == K(-1), "factorisation over Q(beta)")
    dsc = q1 * q1 - 4 * q0
    require(dsc.sign() < 0, "quadratic factor has negative discriminant: two complex conjugates")
    say("B1b x^3-x^2-x-1 = (x - beta)(x^2 + (beta-1)x + beta^-1) exactly; discriminant (beta-1)^2 - 4/beta is negative (display %s):"
        " the two other roots beta_2, beta_3 are complex conjugates with beta_2 beta_3 = |beta_2|^2 = 1/beta = %s < 1 exactly (product of the roots is 1)"
        % (rd(dsc.dec()), rd(BINV.dec())))
    require(BINV.lt(ONE), "|beta_2|^2 = 1/beta < 1")
    # B2 expansion of 1
    require(BINV + BINV * BINV + kpow(BINV, 3) == ONE, "d(1) = 111")
    t1 = BETA * ONE - 1
    t2 = BETA * t1 - 1
    t3 = BETA * t2 - 1
    require(t1 == BETA - 1 and t2 == BINV and t3.is_zero(), "orbit of 1")
    require((BINV + BINV * BINV) * ONE == ONE - kpow(BINV, 3), "")
    require(((BINV + BINV * BINV) * (K(1)) ) .lt(ONE), "")
    say("B2  d_beta(1) = 111 (1 = beta^-1 + beta^-2 + beta^-3); orbit of 1: 1, beta-1 = %s, 1/beta = %s, 0; quasi-greedy d*(1) = (110)^inf, value (beta^-1 + beta^-2)/(1 - beta^-3) = 1 exactly"
        % (rd(t1.dec()), rd(t2.dec())))
    # B3 admissible language via the cylinder automaton, tau in {1, beta-1, 1/beta}
    TAU = [ONE, BETA - 1, BINV]

    def step(r, d):
        tau = TAU[r]
        if d == 0:
            nt = BETA * tau
            nt = ONE if ONE.lt(nt) or nt == ONE else nt
            return 0 if nt == ONE else None
        if tau.lt(BINV) or tau == BINV:
            return None                       # empty cylinder
        nt = BETA * tau - 1
        for rr in range(3):
            if nt == TAU[rr]:
                return rr
        return -1

    delta = {}
    for r in range(3):
        for d in (0, 1):
            s = step(r, d)
            require(s != -1, "closed automaton")
            delta[(r, d)] = s
    say("B3  cylinder automaton on tau = length-factor of the image T^n[w]: transitions " + ", ".join("%d-%d->%s" % (r, d, ("%d" % delta[(r, d)]) if delta[(r, d)] is not None else "empty") for r in range(3) for d in (0, 1)))
    require(delta[(2, 1)] is None and delta[(1, 1)] == 2 and delta[(0, 1)] == 1 and delta[(0, 0)] == 0 and delta[(1, 0)] == 0 and delta[(2, 0)] == 0, "no factor 111")
    # enumerate words
    words = {0: [((), ONE * 0, 0)]}   # (word, left endpoint, state)
    cur = [((), K(0), 0)]
    counts = []
    pw = [ONE]
    for n in range(1, 15):
        pw.append(pw[-1] * BINV)
    levels = {0: cur}
    for n in range(1, 15):
        nxt = []
        for (w, a, r) in cur:
            for d in (0, 1):
                s = delta[(r, d)]
                if s is None:
                    continue
                nxt.append((w + (d,), a + (pw[n] if d else K(0)), s))
        cur = nxt
        levels[n] = cur
        counts.append(len(cur))
    brute = []
    for n in range(1, 15):
        c = 0
        for w in product((0, 1), repeat=n):
            ok = True
            for i in range(n - 2):
                if w[i] == w[i + 1] == w[i + 2] == 1:
                    ok = False
                    break
            if ok:
                c += 1
        brute.append(c)
    require(counts == brute, "admissible = no 111")
    trib = [2, 4, 7]
    while len(trib) < 14:
        trib.append(trib[-1] + trib[-2] + trib[-3])
    require(counts == trib, "tribonacci counts")
    tick("B3b")
    say("B3b admissible words of length n = 1..14 (cylinders with non-empty interior): " + ", ".join(str(c) for c in counts) + "; equals the number of binary words without the factor 111 (brute force) and the tribonacci recursion")
    # tiling check n <= 8
    for n in range(1, 9):
        L = sorted(levels[n], key=lambda t: t[1].interval(120)[0])
        pos = K(0)
        for (w, a, r) in L:
            require(a == pos, "tiling")
            pos = a + pw[n] * TAU[r]
        require(pos == ONE, "tiling ends at 1")
    tick("B3c")
    say("B3c cylinders of length n = 1..8 [a_w, a_w + beta^-n tau_w) tile [0,1) exactly (equality in Q(beta))")
    # B4 Parry density and masses
    def h0(x):
        v = ONE
        if x.lt(BETA - 1):
            v = v + BINV
        if x.lt(BINV):
            v = v + BINV * BINV
        return v

    Cn = ONE + BINV * (BETA - 1) + BINV * BINV * BINV
    require(Cn == 3 - 2 * BINV - BINV * BINV, "normalising constant identity")
    say("B4  h0(x) = 1 + beta^-1 [x < beta-1] + beta^-2 [x < 1/beta] ; C = integral of h0 = 1 + beta^-1 (beta-1) + beta^-3 = 3 - 2/beta - 1/beta^2 = %s (display)" % rd(Cn.dec()))
    # invariance: pieces [0,1/beta), [1/beta, beta-1), [beta-1, 1)
    for x in (K(Fr(1, 10)), K(Fr(3, 4)), K(Fr(9, 10))):
        lhs = h0(x)
        rhs = h0(x * BINV)
        if x.lt(BETA - 1):
            rhs = rhs + h0((x + 1) * BINV)
        rhs = rhs * BINV
        require(lhs == rhs, "Perron-Frobenius")
    say("B4b Perron-Frobenius h0(x) = (1/beta) [h0(x/beta) + 1[x < beta-1] h0((x+1)/beta)] holds exactly on each of the three pieces [0,1/beta), [1/beta,beta-1), [beta-1,1) (h0 and both branch images are constant on them): T-invariance of h0 dx")
    breaks = [K(0), BINV, BETA - 1, ONE]

    def integral(a, b):
        # integral of h0 over [a, b), a < b in [0,1]
        tot = b - a
        for (thr, wt) in ((BETA - 1, BINV), (BINV, BINV * BINV)):
            hi_ = kmin(b, thr)
            if a.lt(hi_):
                tot = tot + wt * (hi_ - a)
        return tot

    H = {(0, 0): ONE + BINV + BINV * BINV, (0, 1): ONE + BINV + BINV * BINV, (1, 0): ONE + BINV, (1, 1): ONE}
    mass_checked = 0
    mu1 = {}
    for n in range(1, 13):
        tot = K(0)
        for (w, a, r) in levels[n]:
            ln_ = pw[n] * TAU[r]
            m0 = integral(a, a + ln_)
            tot = tot + m0
            if n >= 2:
                require(m0 == H[(w[0], w[1])] * ln_, "mass = H(w1 w2) beta^-n tau")
            mass_checked += 1
        require(tot == Cn, "masses sum to C")
    tick("B4c")
    say("B4c unnormalised cylinder masses m0[w] = integral of h0 over the cylinder, all %d admissible words of length n <= 12: m0[w] = H(w1 w2) beta^-n tau(w) exactly for n >= 2, with H(00)=H(01)=1+1/beta+1/beta^2 (= beta), H(10)=1+1/beta, H(11)=1; each level sums to C" % mass_checked)
    # consistency: m0[w] = sum_d m0[wd] = sum_d m0[dw]
    ms = {}
    for n in range(1, 11):
        for (w, a, r) in levels[n]:
            ms[w] = integral(a, a + pw[n] * TAU[r])
    for n in range(1, 10):
        for (w, a, r) in levels[n]:
            s = K(0)
            for d in (0, 1):
                if w + (d,) in ms:
                    s = s + ms[w + (d,)]
            require(s == ms[w], "right additivity")
            s = K(0)
            for d in (0, 1):
                if (d,) + w in ms:
                    s = s + ms[(d,) + w]
            require(s == ms[w], "left additivity (invariance)")
    tick("B4d")
    say("B4d right additivity m0[w] = sum_d m0[wd] and left additivity m0[w] = sum_d m0[dw] (T-invariance) for all admissible w with n <= 9: exact")
    names = {(0,): "0", (1,): "1", (0, 0): "00", (0, 1): "01", (1, 0): "10", (1, 0, 1): "101", (0, 1, 1): "011", (1, 1, 0): "110"}
    parts = []
    for w, nm in names.items():
        parts.append("mu[%s]=%s" % (nm, rd((ms[w].dec(60) / Cn.dec(60)), 5)))
    say("    Parry masses (display): " + ", ".join(parts))
    # Markov chain cross-check of mu[1]
    v = [ONE, BINV + BINV * BINV, BINV]       # right eigenvector (states = trailing ones)
    u = [ONE, BINV, BINV * BINV]
    require(BETA * v[0] == v[0] + v[1] and BETA * v[1] == v[0] + v[2] and BETA * v[2] == v[0], "right eigenvector")
    require(BETA * u[0] == u[0] + u[1] + u[2] and BETA * u[1] == u[0] and BETA * u[2] == u[1], "left eigenvector")
    pi = [u[i] * v[i] for i in range(3)]
    z = pi[0] + pi[1] + pi[2]
    p01 = v[1] * BINV                          # P(0 -> 1) = v1/(beta v0)
    p12 = (v[2] * BINV) * kinv_pos(v[1])      # P(1 -> 2) = v2/(beta v1)
    mu1_markov = (pi[0] * p01 + pi[1] * p12) * kinv_pos(z)
    require(mu1_markov == ms[(1,)] * kinv_pos(Cn), "mu[1] from the Markov chain equals mu[1] from the density")
    say("B4e independent Markov-chain derivation (states = trailing ones, left/right Perron vectors u=(1,1/beta,1/beta^2), v=(1,1/beta+1/beta^2,1/beta)): mu[1] = %s agrees exactly with the density computation; Parry measure is the measure of maximal entropy log beta" % rd(mu1_markov.dec(), 6))
    # Lebesgue frequency of digit 1 at time n
    lebs = []
    for n in range(1, 15):
        t = K(0)
        for (w, a, r) in levels[n]:
            if w[-1] == 1:
                t = t + pw[n] * TAU[r]
        lebs.append(rd(t.dec(), 4))
    tick("B4f")
    say("B4f Lebesgue measure of {d_n = 1}, n = 1..14 (display): " + ", ".join(lebs) + "  -> mu[1] =", rd(mu1_markov.dec(), 4), "(not 1/2; Lebesgue measure is not T-invariant)")
    # B5 commutation
    com = 0
    tot = 0
    for b_ in range(1, 9):
        for a_ in range(0, b_):
            x = K(Fr(a_, b_))
            for m_ in range(1, 7):
                mx = K(Fr(m_ * a_, b_))
                fm = mx.floor()
                Mx = mx - K(fm)
                d1 = (BETA * Mx).floor()
                TM = BETA * Mx - K(d1)
                Tx = BETA * x - K((BETA * x).floor())
                mTx = K(m_) * Tx
                MT = mTx - K(mTx.floor())                 # M_m(Tx) = fract(m Tx) = fract(m beta x)
                diff = TM - MT
                # diff = -beta*floor(mx) mod 1
                e = diff + BETA * K(fm)
                require(e.is_rational() and e.a.denominator == 1, "T(Mx) - M(Tx) = -beta floor(mx) mod 1")
                tot += 1
                if diff.is_zero():
                    com += 1
                    require(fm == 0, "commute only if floor(mx) = 0")
    tick("B5 ")
    say("B5  T(M_m x) - M_m(T x) = -beta floor(m x) (mod 1) holds exactly for all %d pairs x = a/b (b <= 8), m <= 6; the two maps agree in exactly %d of them (all have floor(m x) = 0): multiplication does not commute with the greedy map and no step below uses commutation" % (tot, com))
    # B6 norm form
    import random
    rng = random.Random(81)
    for _ in range(200):
        A, B = rng.randint(-50, 50), rng.randint(-50, 50)
        F = A ** 3 - A * A * B - A * B * B - B ** 3
        qf = K(A * A) + (BETA - 1) * K(A * B) + BINV * K(B * B)
        prod_ = (K(A) - BETA * K(B)) * qf
        require(prod_ == K(F), "F(A,B) = (A - beta B)(A^2 + (beta-1) A B + B^2/beta)")
    require(all(A ** 3 - A * A * B - A * B * B - B ** 3 != 0 for A in range(-40, 41) for B in range(-40, 41) if (A, B) != (0, 0)), "F has no non-trivial zero on the box (finite instance of irrationality of beta)")
    qmax = K(4) + (BETA - 1) * K(2) + BINV
    tick("B6 ")
    say("B6  norm form F(A,B) = A^3 - A^2 B - A B^2 - B^3 = (A - beta B)(A^2 + (beta-1) A B + B^2/beta): the second factor is |A - beta_2 B|^2 = |A - beta_3 B|^2 exactly (both conjugates controlled at once); on 0 <= A <= 2 Q^2, 0 <= B <= Q^2 it is <= (4 + 2(beta-1) + 1/beta) Q^4 = %s Q^4 (display) because all its coefficients are positive" % rd(qmax.dec(), 6))
    c18 = qmax * (BETA + 1)
    require(c18.lt(K(18)), "6.2224 * (1 + beta) < 18")
    say("B6b (1 + beta)(4 + 2(beta-1) + 1/beta) = %s < 18 exactly (certified); this is the constant in Theorem T2 below" % rd(c18.dec(), 5))
    # integer step of T1: identity
    for _ in range(100):
        qs = [rng.randint(1, 9) for _ in range(4)]
        As = [rng.randint(0, 50) for _ in range(4)]
        Es = [Fr(rng.randint(-5, 5), 7) for _ in range(4)]
        ys = [Fr(As[i]) / qs[i] + Es[i] / qs[i] for i in range(4)]
        # fix y3 so that the recurrence holds: y3 = y2 + y1 + y0 (indices n, n+1, n+2, n+3)
        y0, y1, y2 = ys[0], ys[1], ys[2]
        y3 = y2 + y1 + y0
        # choose a3,q3, E3 with y3 = (a3 + E3)/q3 : set a3 = round, E3 = q3*y3 - a3
        a3 = (y3 * qs[3]).numerator // (y3 * qs[3]).denominator
        E3 = y3 * qs[3] - a3
        a_ = [As[0], As[1], As[2], a3]
        E_ = [Es[0], Es[1], Es[2], E3]
        qd = qs
        J = qd[0] * qd[1] * qd[2] * a_[3] - qd[0] * qd[1] * qd[3] * a_[2] - qd[0] * qd[2] * qd[3] * a_[1] - qd[1] * qd[2] * qd[3] * a_[0]
        Jerr = -(qd[0] * qd[1] * qd[2] * E_[3] - qd[0] * qd[1] * qd[3] * E_[2] - qd[0] * qd[2] * qd[3] * E_[1] - qd[1] * qd[2] * qd[3] * E_[0])
        # y_k are chosen so that q_k y_k = a_k + E_k for k=0,1,2 and y3 = sum, hence identity must hold exactly
        y_ok = [(a_[i] + E_[i]) / qd[i] for i in range(4)]
        require(y_ok[3] == y_ok[2] + y_ok[1] + y_ok[0], "recurrence")
        require(J == Jerr, "four-term integer identity J = -(sum of q q q E)")
    say("B6c the four-term identity J = q_n q_(n+1) q_(n+2) a_(n+3) - ... = -(q_n q_(n+1) q_(n+2) E_(n+3) - ...) behind Theorem T1 checked exactly on 100 random instances (finite instances of an algebraic identity)")

    # B7 tests
    say("")
    say("--- B7 tests: field elements, periodic points, irrational input outside Q(beta) ---")
    # (i) field elements: x in Q(beta), D x in Z[beta], || D beta^n x || -> 0
    def D_of(x):
        d = 1
        den = 1
        for c_ in (x.a, x.b, x.c):
            den = den * c_.denominator // gcd(den, c_.denominator)
        return den

    def dist_int(z, N=400):
        """(lo, hi) enclosure of the distance of z to the nearest integer."""
        if z.is_rational():
            fr = z.a - (z.a.numerator // z.a.denominator)
            d = min(fr, 1 - fr)
            return d, d
        lo, hi = z.interval(N)
        k = (lo + hi) / 2
        k = (k.numerator * 2 + k.denominator) // (2 * k.denominator)
        dl, dh = abs(lo - k), abs(hi - k)
        if lo <= k <= hi:
            return Fr(0), max(dl, dh)
        return min(dl, dh), max(dl, dh)

    rowsx = []
    for name, x in (("1/2", K(Fr(1, 2))), ("beta/3", BETA * Fr(1, 3)), ("(1+2beta+beta^2)/5", K(Fr(1, 5), Fr(2, 5), Fr(1, 5))), ("1/beta^2", BINV * BINV)):
        D = D_of(x)
        Dx = x * K(D)
        nrm = norm_k(Dx)
        sig2 = K(4 * nrm) * kinv_pos(Dx)          # (2 |sigma(Dx)|)^2 = 4 N(Dx)/(Dx) in Q(beta)
        thr = Fr(1, 4 * D ** 3)
        first = None
        z = Dx
        pw_ = ONE
        for n in range(0, 201):
            # rigorous: ||z_n||^2 <= sig2 * beta^-n  (trace argument)
            bsq = sig2 * pw_
            if first is None and bsq.lt(K(thr * thr)):
                first = n
            lo_, hi_ = dist_int(z, 400)
            bl_, bh_ = bsq.interval(120)
            if first is not None:
                require(hi_ < thr, "||D beta^n x|| < 1/(4 D^3) for all n in [n0, 200]")
            require(lo_ * lo_ <= bh_ + Fr(1, 10 ** 100), "||z_n||^2 <= 4 N(Dx) beta^-n/(Dx) (trace bound)")
            z = z * BETA
            pw_ = pw_ * BINV
        require(first is not None, "bound reaches the threshold")
        rowsx.append((name, D, first))
    tick("B7a")
    say("B7a x in Q(beta): D = least positive integer with D x in Z[beta]; first n0 with ||D beta^n x|| < 1/(4 D^3), and it stays below for every n in [n0, 200] (certified enclosures):")
    for r in rowsx:
        say("      x = %-20s D = %d  n0 = %d" % r)
    say("     (rigorous reason: z = D beta^n x in Z[beta] has trace z + z_2 + z_3 in Z, so ||z|| <= |z_2| + |z_3| = 2 |sigma(Dx)| beta^(-n/2) -> 0; so for Q >= D the separation conclusion of Theorem T1 fails for these x, which is why T1 excludes Q(beta))")
    # (ii) cycles of the greedy map on Q(beta)
    def Tmap(z):
        d = (BETA * z).floor()
        return BETA * z - K(d), d

    pts = []
    for D in (1, 2, 3, 4):
        for u_, v_, w_ in product(range(-4, 5), repeat=3):
            z = K(Fr(u_, D), Fr(v_, D), Fr(w_, D))
            if z.sign() >= 0 and z.lt(ONE):
                pts.append(z)
    pts = list(dict.fromkeys(pts))
    cycles = {}
    nstart = 0
    for z0 in pts:
        seen = {}
        z = z0
        i = 0
        while z not in seen:
            seen[z] = i
            z, _ = Tmap(z)
            i += 1
            require(i < 2000, "orbit eventually periodic")
        start = seen[z]
        orb = [k_ for k_, v_ in sorted(seen.items(), key=lambda t: t[1])]
        cyc = orb[start:]
        # canonical rotation by key
        keys = [(c.a, c.b, c.c) for c in cyc]
        r0 = keys.index(min(keys))
        cyc = cyc[r0:] + cyc[:r0]
        cycles[tuple((c.a, c.b, c.c) for c in cyc)] = cyc
        nstart += 1
    cyc_list = sorted(cycles.values(), key=lambda c: (len(c), [(x.a, x.b, x.c) for x in c]))
    tick("B7b")
    say("B7b periodic points: %d start points (u + v beta + w beta^2)/D in [0,1), D <= 4, |u|,|v|,|w| <= 4; every orbit is eventually periodic (checked); %d distinct cycles, lengths %s" % (nstart, len(cyc_list), sorted(len(c) for c in cyc_list)))
    # separation values
    QMAX = 30
    sep_cache = {}

    def cyc_arrays(cyc):
        key = tuple((c.a, c.b, c.c) for c in cyc)
        if key not in sep_cache:
            arr = []
            for z in cyc:
                lo_l, hi_l = [], []
                mlo = mhi = None
                for q in range(1, QMAX + 1):
                    lo_, hi_ = dist_int(z * K(q), 200)
                    mlo = lo_ if mlo is None else min(mlo, lo_)
                    mhi = hi_ if mhi is None else min(mhi, hi_)
                    lo_l.append(mlo)
                    hi_l.append(mhi)
                arr.append((lo_l, hi_l))
            sep_cache[key] = arr
        return sep_cache[key]

    def best_sep(cyc, Q):
        arr = cyc_arrays(cyc)
        return max(a[0][Q - 1] for a in arr), max(a[1][Q - 1] for a in arr)

    nonterm = [c for c in cyc_list if not (len(c) == 1 and c[0].is_zero())]
    Qs_list = (1, 2, 3, 4, 5, 6, 8, 10, 13, 21, 30)
    bl, bh = bint(120)
    tick("B7c")
    say("B7c cycle separation S(c,Q) = max over z in cycle of min_(q <= Q) ||q z||; the zero cycle {0} (terminating expansions) has S = 0 for every Q (excluded case).")
    bad_lin = []
    tab = {}
    for Q in Qs_list:
        worst_lo = None
        for ci, c in enumerate(nonterm):
            slo, shi = best_sep(c, Q)
            tab[(Q, ci)] = (slo, shi)
            worst_lo = slo if worst_lo is None else min(worst_lo, slo)
            t2 = Fr(1, 18 * Q ** 5)
            require(slo >= t2, "G2 threshold met on every non-terminating cycle")
            thr_lin_lo = Fr(10 ** 120, (10 ** 120 + bh) * Q)           # 1/((1+beta) Q) lower bound  ... uses beta < bh/10^120
            thr_lin_hi = Fr(10 ** 120, (10 ** 120 + bl) * Q)
            if shi < thr_lin_lo:
                bad_lin.append((Q, ci, len(c)))
        say("      Q = %2d: min over the %d non-terminating cycles of S(c,Q) >= %s ; 1/(18 Q^5) = %s ; 1/((1+beta)Q) = %s (display)" % (Q, len(nonterm), fl(dec(worst_lo), 5), fl(dec(Fr(1, 18 * Q ** 5)), 10), rd(dec(thr_lin_hi), 5)))
    require(len(bad_lin) > 0, "linear threshold fails somewhere")
    fq, fci, fl_ = bad_lin[0]
    fcyc = nonterm[fci]
    fs = best_sep(fcyc, fq)
    say("B7d' failing cycle at Q = %d: %s ; S(c,Q) in [%s, %s] < 1/((1+beta)Q) = %s (display); it contains the rational point %s" % (fq, " -> ".join("(%s + %s b + %s b^2)" % (z.a, z.b, z.c) for z in fcyc), fl(dec(fs[0]), 5), ce(dec(fs[1]), 5), rd(dec(Fr(10 ** 120, (10 ** 120 + bl) * fq)), 5), ", ".join(str(z.a) for z in fcyc if z.is_rational()) or "none"))
    say("B7d naive linear threshold 1/((1+beta) Q) FAILS on a cycle in %d (Q, cycle) pairs; first: Q = %d on a cycle of length %d. G2-type threshold 1/(18 Q^5) holds on every non-terminating cycle for every Q in %s (finite instance of Theorem T2)" % (len(bad_lin), bad_lin[0][0], bad_lin[0][2], list(Qs_list)))
    # terminating points: beta^-k
    for k_ in range(1, 8):
        z = kpow(BINV, k_)
        digs = []
        for _ in range(k_ + 2):
            z, d = Tmap(z)
            digs.append(d)
        require(z.is_zero() and sum(digs) == 1, "beta^-k has a finite expansion")
    say("B7e terminating points: beta^-k = 0.0^(k-1)1 reaches 0 for k = 1..7 (all digits afterwards 0): S = 0, Theorem T2 excluded; they are irrational (not rational) elements of Z[beta]")
    # (iii) irrational inputs outside Q(beta)
    SC = 10 ** 800
    # sqrt2 - 1
    s2 = isqrt(2 * SC * SC)
    x_sqrt2 = (s2 - SC, s2 + 1 - SC)
    # e - 2
    e_lo = 0
    term = SC
    k_ = 1
    tot_ = 0
    k_ = 0
    while term > 0:
        tot_ += term
        k_ += 1
        term = term // k_
    e_int = tot_                     # sum_{k<=K} SC/k!  (floor errors <= K units)
    x_e = (e_int - 2 * SC - 800, e_int - 2 * SC + 1200)
    # pi - 3 via Machin
    def atan_inv(xx):
        total = 0
        p = SC * 10 ** 10 // xx
        n = 1
        sign = 1
        x2 = xx * xx
        while p:
            total += sign * (p // n)
            p //= x2
            n += 2
            sign = -sign
        return total
    pi_big = 16 * atan_inv(5) - 4 * atan_inv(239)
    pi_int = pi_big // 10 ** 10
    x_pi = (pi_int - 3 * SC - 2000, pi_int - 3 * SC + 2000)
    xs = (("sqrt2-1", x_sqrt2), ("e-2", x_e), ("pi-3", x_pi))
    bl8, bh8 = beta_enclosure(800)
    # check that the enclosures overlap known values (consistency): sqrt2 - 1 squared
    require((x_sqrt2[0] + SC) ** 2 <= 2 * SC * SC <= (x_sqrt2[1] + SC) ** 2, "sqrt2 enclosure")
    # digits of the greedy expansion by interval propagation
    NDIG = 1500
    freq_rows = []
    word_rows = []
    for name, (xl, xh) in xs:
        tl, th = xl, xh                       # integers scaled by SC, outward rounded below
        digs = []
        ok = True
        for i in range(NDIG):
            vl = (bl8 * tl) // SC                 # floor
            vh = -((-bh8 * th) // SC)             # ceiling
            dl, dh = vl // SC, vh // SC
            if dl != dh:
                ok = False
                break
            digs.append(dl)
            tl, th = vl - dl * SC, vh - dl * SC
        require(ok and len(digs) == NDIG and all(d in (0, 1) for d in digs), "certified digits")
        require(all(not (digs[i] == digs[i + 1] == digs[i + 2] == 1) for i in range(NDIG - 2)), "no 111 in certified digits")
        f1 = Fr(sum(digs), NDIG)
        # frequency of 11 and 101
        c11 = sum(1 for i in range(NDIG - 1) if digs[i] == digs[i + 1] == 1)
        c101 = sum(1 for i in range(NDIG - 2) if digs[i] == 1 and digs[i + 1] == 0 and digs[i + 2] == 1)
        freq_rows.append((name, rd(dec(f1), 4), rd(dec(Fr(c11, NDIG - 1)), 4), rd(dec(Fr(c101, NDIG - 2)), 4)))
        xs_digits = digs
    tick("B7f")
    say("B7f irrational input outside Q(beta): first %d certified greedy digits (enclosures at 10^-800, widths stay below 10^-380; no digit is ambiguous; no factor 111 occurs):" % NDIG)
    p11 = (ms[(1, 1)].dec(60) / Cn.dec(60))
    p101 = (ms[(1, 0, 1)].dec(60) / Cn.dec(60))
    for r in freq_rows:
        say("      %-8s freq(1) = %s  freq(11) = %s  freq(101) = %s   [Parry: mu[1] = %s, mu[11] = %s, mu[101] = %s; equipartition would give 0.5 for the digit 1]" % (r[0], r[1], r[2], r[3], rd(mu1_markov.dec(), 4), rd(p11, 4), rd(p101, 4)))
    say("     finite digit counts are measurements only; they are not evidence of Parry-normality")
    # G1 on x = sqrt2 - 1 (power form) and orbit separation on the same inputs
    xl, xh = x_sqrt2
    tl, th = xl, xh
    good = {Q: [] for Q in (1, 2, 3, 5, 8)}
    for n in range(0, 201):
        for Q in good:
            ok = True
            thr = Fr(1, 4 * Q ** 3)
            for q in range(1, Q + 1):
                a_, b_ = q * tl, q * th
                fa, fb = a_ // SC, b_ // SC
                if fa != fb:
                    ok = False        # straddles an integer: treated as not certified good
                    break
                d_lo = min(Fr(a_ - fa * SC, SC), 1 - Fr(b_ - fa * SC, SC))
                if d_lo < thr:
                    ok = False
                    break
            if ok:
                good[Q].append(n)
        tl = (bl8 * tl) // SC
        th = -((-bh8 * th) // SC)
    say("B7g power form on x = sqrt2 - 1 (outside Q(beta)): n in [0,200] with ||q beta^n x|| >= 1/(4 Q^3) for all q <= Q (certified rows): "
        + "; ".join("Q=%d: %d values (largest n = %d)" % (Q, len(good[Q]), good[Q][-1] if good[Q] else -1) for Q in good))
    for Q in good:
        require(len(good[Q]) > 0 and good[Q][-1] >= 100, "theorem T1 finite instance: separating n exists beyond 100")
    # B8 a.e. linear constant
    cgood = ONE - BETA * kinv_pos(Cn) * Fr(1, 2)
    require(cgood.sign() > 0, "")
    tick("B8 ")
    say("B8  a.e. linear form (Theorem T3): the bad set {t : ||q t|| < 1/(4Q) for some q <= Q} has Lebesgue measure <= 1/2 and Parry measure <= (beta/C)/2, so the good set has Parry measure >= 1 - beta/(2C) = %s (rounded down, certified)" % fl(dec(Fr((cgood.interval(120)[0])))))
    require(Fr(43, 100) < cgood.interval(120)[0], "good set has Parry measure > 0.43")
    # B9 Fibonacci remark: improvement of the Phase 80 orbit constant (exact arithmetic in Q(phi) = {a + b phi})
    def pm(x, y):                       # (a + b phi)(c + d phi), phi^2 = phi + 1
        return (x[0] * y[0] + x[1] * y[1], x[0] * y[1] + x[1] * y[0] + x[1] * y[1])
    ph = (Fr(0), Fr(1))
    ph2 = pm(ph, ph)
    ph4 = pm(ph2, ph2)
    require(ph2 == (Fr(1), Fr(1)) and ph4 == (Fr(2), Fr(3)), "phi^2 = phi+1, phi^4 = 3 phi + 2")
    require(Fr(5, 3) ** 2 > Fr(5, 3) + 1, "5/3 > phi (x^2 > x + 1 for x > phi)")
    require(3 * Fr(5, 3) + 2 == 7, "so phi^4 = 3 phi + 2 < 3 (5/3) + 2 = 7")
    say("B9  Fibonacci remark (golden-mean orbit constant): the same argument gives, for x with infinitely many digits 1, a cut with ||q T^n x|| >= 1/(7 Q^3) for all q <= Q: |A - phi B| < (1+phi) delta Q, N(A - phi B) = A^2 - AB - B^2 nonzero integer, |A - psi B| = A + B/phi <= (2 + 1/phi) Q^2 = phi^2 Q^2, so delta >= 1/(phi^4 Q^3), and phi^4 = 3 phi + 2 < 7 exactly; this replaces 1/(9 Q^4) of Phase 80 (G2) with a cubic power")
    return


def kinv_pos(x):
    """inverse of a nonzero element via solving (matrix) linear system over Fractions."""
    cols = [x * ONE, x * BETA, x * (BETA * BETA)]
    M = [[cols[j].a if i == 0 else (cols[j].b if i == 1 else cols[j].c) for j in range(3)] for i in range(3)]
    rhs = [Fr(1), Fr(0), Fr(0)]
    # Gaussian elimination
    n = 3
    A = [M[i][:] + [rhs[i]] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            raise ArithmeticError("singular")
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [t / pv for t in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [A[r][k2] - f * A[col][k2] for k2 in range(n + 1)]
    res = K(A[0][3], A[1][3], A[2][3])
    require(x * res == ONE, "inverse")
    return res


# ==========================================================================
# PART C.  Transition-count arithmetic for the dossiers
# ==========================================================================
def part_c():
    say("")
    say("=== PART C. Digit-transition arithmetic behind the four constant dossiers ===")
    # Lemma R (binary instance): ||2^n x|| <= 2^(-L) for a run of L equal digits after position n.  Instance: e, n <= 1500.
    NB = 3200
    SC = 1 << (NB + 64)
    tot = 0
    term = SC
    k = 0
    while term:
        tot += term
        k += 1
        term //= k
    e_int = tot                         # e * 2^(NB+64), error <= number of terms (< 2^10)
    require(e_int >> (NB + 64) == 2, "integer part of e is 2 (the k = 0 term 1/0! is included)")
    require(e_int >> (NB + 64 - 8) == 695, "floor(256 e) = 695")
    runs = []
    for n in range(0, 1500):
        # bits n+1.. of e = (e_int >> (NB+64-n-1-i)) & 1 ; use exact integer bits; the 64-bit guard exceeds the error 2^10
        def bit(pos):
            return (e_int >> (NB + 64 - pos)) & 1
        d0 = bit(n + 1)
        L = 1
        while L < 400 and bit(n + 1 + L) == d0:
            L += 1
        # exact check of the lemma for this instance: frac(2^n e) lies within 2^-L of 0 or 1
        fr_ = e_int & ((1 << (NB + 64 - n)) - 1)
        full = 1 << (NB + 64 - n)
        dist = min(fr_, full - fr_)
        require(dist * (1 << L) <= full + (1 << (12 + L)), "||2^n e|| <= 2^-L (up to the 2^-3254 guard)")
        runs.append(L)
    nt = sum(1 for n in range(1, 1500) if (e_int >> (NB + 64 - n)) & 1 != (e_int >> (NB + 64 - n - 1)) & 1)
    say("C1  lemma instance: for e, every position n <= 1500: if the binary digits n+1..n+L coincide then ||2^n e|| <= 2^-L (checked on 3200 certified bits); longest run starting at any n <= 1500 is %d; binary transitions among the first 1500 positions: %d (a finite measurement)" % (max(runs), nt))
    # C2a: run lemma in base b.  A run of L equal digits d after position n: u = {b^n x} = d (1 - b^-L)/(b-1) + b^-L w, w in [0, 1].
    #      Then |u - d/(b-1)| <= b^-L, so x is within b^(-n-L) of m/((b-1) b^n); ||(b-1) b^n x|| <= (b-1) b^-L.  Extremes w = 0, 1.
    cnt = 0
    for b in range(2, 11):
        Lr = 12
        for d in range(b):
            for w in (0, 1):
                u = Fr(d, b - 1) * (1 - Fr(1, b ** Lr)) + Fr(w, b ** Lr)
                require(abs(u - Fr(d, b - 1)) <= Fr(1, b ** Lr), "|u - d/(b-1)| <= b^-L")
                v = (b - 1) * u
                dv = abs(v - round(v))
                require(dv <= Fr(b - 1, b ** Lr), "||(b-1) b^n x|| <= (b-1) b^-L")
                cnt += 1
    u5 = Fr(5, 9) * (1 - Fr(1, 10 ** 12))
    require(min(u5, 1 - u5) > Fr(2, 5), "digit 5 in base 10: ||10^n x|| is about 4/9, not <= 10^-L")
    say("C2a run lemma, base b: a run of L equal digits d after position n puts x within b^(-n-L) of a rational with denominator dividing (b-1) b^n, i.e. ||(b-1) b^n x|| <= (b-1) b^(-L) (exact check: %d cases b = 2..10, d = 0..b-1, tail 0 or 1, L = 12); only for b = 2 is this ||2^n x|| <= 2^-L.  For b = 10, d = 5: ||10^n x|| = 0.4444... is not <= 10^-L (so the base-b lemma needs the factor b - 1)" % cnt)
    # C2b: anchored binary transfer.  At a transition t (d_t != d_(t+1)) the numerator m = floor(2^t x) + d_(t+1) is odd, so the reduced denominator is 2^t.
    ntr = 0
    for t in range(1, 1500):
        dt = (e_int >> (NB + 64 - t)) & 1
        dt1 = (e_int >> (NB + 64 - t - 1)) & 1
        if dt != dt1:
            m_ = (e_int >> (NB + 64 - t)) + dt1
            require(m_ % 2 == 1, "numerator at a binary transition is odd")
            ntr += 1
    require(ntr == nt, "same transitions")
    say("C2b anchored binary transfer (Lemma T1): if t >= n0 is a transition (d_t != d_(t+1)) then m = floor(2^t x) + d_(t+1) is odd, so the reduced denominator is exactly 2^t >= 2^(n0) (checked at all %d transitions of e below position 1500).  Under |x - p/q| > q^(-mu) for reduced q >= 2^(n0) only, the next transition satisfies t' < mu t, hence t_(k+1) < mu t_k and the number of transitions in (t_0, N] is >= floor(log(N/t_0)/log mu) for N >= t_0 (relative rate; t_0 itself is not controlled)" % ntr)
    # C2c: why the threshold alone cannot locate the first transition (counterexample, hypothesis proved in README 3.0)
    K2 = 10100
    X = (1 << (K2 - 1)) + isqrt(2 << 200)          # x 2^10100, x = 1/2 + 2^(-10000) sqrt 2, floor, bits 1..10100 exact
    xb = lambda pos: (X >> (K2 - pos)) & 1
    require(xb(1) == 1 and all(xb(pos) == 0 for pos in range(2, 10000)) and xb(10000) == 1, "binary digits of the counterexample")
    say("C2c counterexample to a threshold-only transfer: x = 1/2 + 2^(-10000) sqrt 2 (n0 = 10, mu = 4) satisfies |x - p/q| > q^(-4) for every reduced p/q with q >= 2^10 (proof in README), yet its binary digits 2..9999 are all 0 (exact check), so the only transitions are at positions 1 and 9999: no transition in [2, 9998] although mu n0 = 40")
    say("C2d unconditional onset (Lemma T2): if |x - p/q| > max(q, 2^(n0))^(-mu) for ALL reduced p/q, then a run of L digits after any n >= n0 has L < (mu - 1) n, so the first transition t_1 >= n0 + 1 satisfies t_1 < mu n0, then t_(k+1) < mu t_k and t_k < mu^k n0")
    say("    Gamma(1/4), mu <= 10^143 (Bruiltet 2002, as quoted: (q e)^(-mu), stated for h(p/q) >= 10^75, i.e. q >= exp(10^75) suffices since p/q > 1; source text not read, whether it is uniform below that height is UNVERIFIED):")
    lg2 = ln_int(2)
    n0_log10 = (Decimal(10) ** 75 / lg2[0]).log10()
    for kk_ in (1, 2, 3, 10):
        say("      N_%d (k = %d transitions by position N_k, UNDER THE UNIFORM BOUND ONLY, rounded up) < 10^%s  [log10 N_k = log10 n0 + %d*143, n0 = 10^75/ln 2]" % (kk_, kk_, ce(n0_log10 + 143 * kk_, 2), kk_))
    n0_log10_3 = (Decimal(10) ** 79 / lg2[0]).log10()
    say("    Gamma(1/3), mu <= 10^151 for h(p/q) >= 10^79 (same caveat): N_k < 10^%s for k = 1; 10^%s for k = 3 (log10 n0 = %s, rounded up); the factor (q e)^(-mu) = q^(-mu (1 + 1/log q)) changes mu by a factor 1 + 10^(-75) resp. 10^(-79), invisible at this precision" % (ce(n0_log10_3 + 151, 2), ce(n0_log10_3 + 151 * 3, 2), ce(n0_log10_3, 2)))
    # GF-501 / Phase 55 section 1 transfer: liminf N(1 - D_N(x;b))/(log N)^2 >= 1/(log b * log mu(x)) for finite mu(x)
    l10hi = ln_int(10)[1]
    rows_c = []
    for nm, e10 in (("Gamma(1/4)", 143), ("Gamma(1/3)", 151)):
        for b in (2, 10):
            den = ln_int(b)[1] * e10 * l10hi          # upper bound of log b * log(10^e10)
            rows_c.append("%s, b = %d: coefficient >= %s" % (nm, b, fl(Decimal(1) / den, 6)))
    say("C2e GF-501 transfer (Phase 55 section 1, External input = Bruiltet exponent; asymptotic liminf, independent of C2b-C2d): liminf N (1 - D_N)/(log N)^2 >= 1/(log b log mu); with mu <= 10^143 resp. 10^151 (rounded down): " + "; ".join(rows_c))
    say("    e^pi and 2^sqrt2: mu(x) < infinity is not available, so the formula gives no coefficient (not even a positive one)")
    say("    consequence: the Gamma transfer is effective but, under the uniform bound, only from N_1 > 10^200 on: no finite computation, and no bound D_N <= 1 - c for any practical N, follows; a linear transition density (D_infinity < 1) is not obtained")
    # Waldschmidt condition data
    say("C3  e^pi = (-1)^(-i) and 2^sqrt2 = exp(sqrt2 log 2): |theta - p/q| ~ |Lambda| with Lambda = beta_1 log alpha_1 - log(p/q): beta_1 = -i (resp. sqrt2) fixed, alpha_2 = p/q with log A_2 >= log q.")
    say("    Waldschmidt (Open Diophantine Problems, section 4.3, after Conjecture 4.15): |Lambda| > exp(-C^n D^(n+2) (log A_1)...(log A_n)(log B + log D)(log D)); for algebraic coefficients one needs B >= max log A_j, where B is a FREE upper bound for the multiplicative heights of the beta_j (log B >= max h(beta_j)).")
    say("    B := max(B_0, log q) is therefore admissible for every q (B >= log A_2), and the bound becomes |theta - p/q| > exp(-C (log q)(log log q)) = q^(-C log log q): an effective measure whose exponent C log log q is unbounded, so it does not give a finite irrationality exponent.  The factor log B = log log q is what blocks GF-501.")
    for qq in (10, 10 ** 3, 10 ** 6, 10 ** 12, 10 ** 100):
        lq_ = ln_int(qq)[0]
        say("      q = 10^%d : B = log q = %s, log B = log log q = %s (display)" % (len(str(qq)) - 1, rd(lq_, 2), rd(lq_.ln(), 2)))
    say("    dyadic q = 2^n: Lambda = (-i) log(-1) - log m + n log 2, beta_3 = n, so B = n (log B = log n = log log q) and log A_m ~ n log 2 <= B up to a constant: the same loss exp(-C n log n)")
    say("    transition consequence (External input shape; C not extracted from a read source, no explicit onset claimed): at a transition t the reduced denominator is 2^t, so 2^(-t-L) >= |theta - p/q| > exp(-C t log t) gives t' <= C' t log t, hence log t_k = O(k log k) and Omega(log N / log log N) transitions among the first N positions; still no GF-501 coefficient and no D^+ < 1")
    say("    finiteness of mu(e^pi), mu(2^sqrt2) is stated open in Waldschmidt (2004) sections 2.3, 4.3 (not located in any later source in this audit); neither benchmark changes status")


def main():
    part_a()
    part_b()
    part_c()
    say("")
    say("checks passed: %d (exact comparisons; no assertion statements)" % NCHECK[0])
    sys.stdout.buffer.write(("\n".join(OUT) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
