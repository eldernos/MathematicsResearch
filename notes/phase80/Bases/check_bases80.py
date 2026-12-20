"""Phase 80 Package D: exact checker for algebraic families, powers and the golden mean.

Stdlib only.  Proof-bearing statements use integers, Fractions and exact arithmetic in
Q(sqrt 5) = {a + b*phi}.  Real constants (cube root of 2, e) enter only through integer
enclosures [lo/S, (lo+1)/S] or rational series with explicit tail bounds.  Decimal
logarithms are used for displayed scores and for printed bounds, and every printed bound
is widened by 10^-50 before it is rounded outward (ROUND_FLOOR for a lower bound,
ROUND_CEILING for an upper bound).  No `assert` is used, so `python3 -I -B` and
`python3 -I -B -O` must print byte-identical output.  Finite computations below are
finite measurements: they certify the printed row, never a limsup, an exponent or
normality.
"""
import sys
from decimal import Decimal, getcontext, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as Fr
from itertools import product
from math import comb, gcd, isqrt

getcontext().prec = 60
OUT = []
MARG = Decimal(10) ** -50


def say(*a):
    OUT.append(" ".join(str(t) for t in a))


NCHECK = [0]


def require(cond, msg="failed exact check"):
    NCHECK[0] += 1
    if not cond:
        raise ArithmeticError(msg)


# --------------------------------------------------------------------------
# directed decimal helpers
# --------------------------------------------------------------------------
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


def ln_int(n):
    """(lo, hi) enclosure of ln n for a positive integer n."""
    with localcontext() as c:
        c.prec = 90
        v = Decimal(n).ln()
    return v - MARG, v + MARG


def ln_frac(f):
    a = ln_int(f.numerator)
    b = ln_int(f.denominator)
    return a[0] - b[1], a[1] - b[0]


def dec(f, prec=70):
    with localcontext() as c:
        c.prec = prec
        return Decimal(f.numerator) / Decimal(f.denominator)


def ratio_bounds(num_lo, num_hi, den_lo, den_hi):
    """enclosure of num/den for positive enclosures."""
    with localcontext() as c:
        c.prec = 90
        return num_lo / den_hi - MARG, num_hi / den_lo + MARG


def issq(n):
    return n >= 0 and isqrt(n) ** 2 == n


def iroot(n, l):
    """floor of the l-th root of a nonnegative integer."""
    if n < 2:
        return n
    lo, hi = 0, 1 << (n.bit_length() // l + 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid ** l <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo


def is_pow(n, l):
    return iroot(n, l) ** l == n


def factor(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def mobius_upto(n):
    mu = [1] * (n + 1)
    isp = [True] * (n + 1)
    mu[0] = 0
    for p in range(2, n + 1):
        if isp[p]:
            for m in range(p, n + 1, p):
                if m > p:
                    isp[m] = False
                mu[m] = -mu[m]
            pp = p * p
            for m in range(pp, n + 1, pp):
                mu[m] = 0
    return mu


# --------------------------------------------------------------------------
# continued fractions
# --------------------------------------------------------------------------
def cf_rational(P, Q):
    out = []
    while Q:
        a, r = divmod(P, Q)
        out.append(a)
        P, Q = Q, r
    return out


def convergents(terms):
    p0, q0, p1, q1 = 1, 0, terms[0], 1
    res = [(p1, q1)]
    for a in terms[1:]:
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
        res.append((p1, q1))
    return res


def cf_enclosure(lo, hi, maxn=100000):
    """common leading partial quotients of every real in [lo, hi] (Fractions)."""
    out = []
    while len(out) < maxn:
        a = lo.numerator // lo.denominator
        if hi.numerator // hi.denominator != a or lo == a or hi == a + 1:
            break
        out.append(a)
        lo, hi = 1 / (hi - a), 1 / (lo - a)
    return out


# ==========================================================================
# exact arithmetic in Q(sqrt 5): a + b*phi with phi^2 = phi + 1
# ==========================================================================
def sign2(s, t):
    """sign of s + t*sqrt5 for rationals s, t."""
    if t == 0:
        return (s > 0) - (s < 0)
    if s == 0:
        return (t > 0) - (t < 0)
    if s > 0 and t > 0:
        return 1
    if s < 0 and t < 0:
        return -1
    s2, t5 = s * s, 5 * t * t
    if s > 0:  # t < 0
        return 1 if s2 > t5 else -1
    return 1 if t5 > s2 else -1  # s < 0 < t


class E:
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = Fr(a)
        self.b = Fr(b)

    def __add__(self, o):
        return E(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        return E(self.a - o.a, self.b - o.b)

    def __neg__(self):
        return E(-self.a, -self.b)

    def __mul__(self, o):
        return E(self.a * o.a + self.b * o.b, self.a * o.b + self.b * o.a + self.b * o.b)

    def __eq__(self, o):
        return self.a == o.a and self.b == o.b

    def __hash__(self):
        return hash((self.a, self.b))

    def conj(self):
        # conjugate of a + b*phi is a + b*psi = (a + b) - b*phi
        return E(self.a + self.b, -self.b)

    def sgn(self):
        return sign2(2 * self.a + self.b, self.b)

    def floor(self):
        s, t = 2 * self.a + self.b, self.b
        d = s.denominator * t.denominator // gcd(s.denominator, t.denominator)
        sn, tn = int(s * d), int(t * d)
        if tn == 0:
            w = 0
        elif tn > 0:
            w = isqrt(5 * tn * tn)
        else:
            w = -isqrt(5 * tn * tn) - 1
        return (sn + w) // (2 * d)

    def val(self, prec=60):
        with localcontext() as c:
            c.prec = prec
            r5 = Decimal(5).sqrt()
            return Decimal(self.a.numerator) / Decimal(self.a.denominator) + (
                Decimal(self.b.numerator) / Decimal(self.b.denominator)
            ) * (1 + r5) / 2

    def __repr__(self):
        return "(%s + %s*phi)" % (self.a, self.b)


ZERO, ONE, PHI = E(0), E(1), E(0, 1)
IPHI = E(-1, 1)  # phi^-1 = phi - 1
PSI = E(1, -1)  # conjugate of phi


def epow(x, n):
    r = ONE
    for _ in range(n):
        r = r * x
    return r


def elt_lt(x, y):
    return (y - x).sgn() > 0


def elt_le(x, y):
    return (y - x).sgn() >= 0


def fract(x):
    return x - E(x.floor())


def dist_int(x):
    r = fract(x)
    r2 = ONE - r
    return r if elt_le(r, r2) else r2


def T_phi(t):
    u = PHI * t
    d = u.floor()
    return u - E(d), d


def I(n):
    return E(n)


# ==========================================================================
# Section 1. The family F = { sqrt(p/q) } and its heights
# ==========================================================================
def ceil_div(a, b):
    return -((-a) // b)


def pairs_count_all(T, A, B):
    """prefix counts N0[P] = #{(p,q): 1<=p<=P, 1<=q, A <= p/q <= B} for Fractions 1 < A < B."""
    N0 = [0] * (T + 1)
    run = 0
    for p in range(1, T + 1):
        hi_q = (p * A.denominator) // A.numerator  # largest q with p/q >= A
        lo_q = ceil_div(p * B.denominator, B.numerator)  # smallest q with p/q <= B
        if hi_q >= lo_q:
            run += hi_q - lo_q + 1
        N0[p] = run
    return N0


def coprime_count(T, A, B, mu, N0=None):
    if N0 is None:
        N0 = pairs_count_all(T, A, B)
    return sum(mu[d] * N0[T // d] for d in range(1, T + 1) if mu[d])


def power_pairs(T, A, B, l):
    """reduced pairs (u^l, v^l), u^l <= T, with A <= u^l/v^l <= B (set of (p,q))."""
    res = set()
    u = 1
    while u ** l <= T:
        for v in range(1, u + 1):
            if gcd(u, v) == 1:
                p, q = u ** l, v ** l
                if A * q <= p <= B * q:
                    res.add((p, q))
        u += 1
    return res


def pi_dec(prec=60):
    with localcontext() as c:
        c.prec = prec + 10

        def arctan_inv(n):
            x = Decimal(1) / n
            s = x
            t = x
            k = 1
            n2 = n * n
            while True:
                t = t / n2
                k += 2
                term = t / k
                if term < Decimal(10) ** (-(prec + 8)):
                    break
                s += term if (k // 2) % 2 == 0 else -term
            return s

        return 4 * (4 * arctan_inv(5) - arctan_inv(239))


def sec_family():
    say("== 1. The family F: beta = sqrt(p/q), gcd(p,q) = 1, p > q >= 1, p/q not a square")
    cnt = nonsq = 0
    ratios = set()
    for p in range(2, 301):
        for q in range(1, p):
            if gcd(p, q) != 1:
                continue
            cnt += 1
            ratios.add(Fr(p, q))
            sq_ratio = issq(p) and issq(q)
            require(sq_ratio == issq(p * q), "coprime pair: ratio square iff p*q square")
            if not sq_ratio:
                nonsq += 1
                require(not issq(4 * p * q), "discriminant of q X^2 - p must be a nonsquare")
                require(gcd(q, p) == 1, "primitive")
    require(len(ratios) == cnt, "the map (p,q) -> p/q (hence beta) is injective")
    say("reduced pairs 1<=q<p<=300:", cnt, "; nonsquare ratios:", nonsq,
        "; distinct beta^2 values:", len(ratios), "; discriminant 4pq nonsquare iff ratio nonsquare: yes")
    # reflected height (Lemma 2 of Phase 79, d = 2, A = 3): K(2,3) = 13
    A = 3
    K = max(sum(comb(i, j) * A ** (i - j) for i in range(j, 3)) for j in range(3))
    worst_lo, worst_hi = Fr(10 ** 9), Fr(0)
    for p in range(2, 201):
        for q in range(1, p):
            if gcd(p, q) != 1 or (issq(p) and issq(q)):
                continue
            # (A - X)^2 q - p = q X^2 - 2 A q X + (q A^2 - p)
            c = (q, -2 * A * q, q * A * A - p)
            require(gcd(gcd(c[0], c[1]), c[2]) == 1, "reflected polynomial primitive")
            Hr = max(abs(t) for t in c)
            r = Fr(Hr, p)
            worst_lo, worst_hi = min(worst_lo, r), max(worst_hi, r)
            require(Hr <= K * p and p <= K * Hr, "Lemma 2 bound")
            require(c[1] != 0, "working base A - beta has nonzero trace: not of the form sqrt(rational)")
    say("reflection t -> 3 - t: K(2,3) =", K, "; H(3-beta)/H(beta) over all nonsquare pairs p<=200 lies in [",
        worst_lo, ",", worst_hi, "] subset [1/13, 13]; linear coefficient 2Aq nonzero, so 3-beta is a quadratic",
        "irrational that is NOT a square root of a rational: the reflected family is a different family")
    say()


def translate_count(T, a, b):
    """# alpha = p/q + sqrt2 in [a,b] (Fractions), gcd(p,q)=1, q>=1, with
    H = max(q^2, 2|p|q, |p^2-2q^2|) <= T   (Phase 79 Proposition 6(a)); membership decided exactly."""
    total = 0
    q = 1
    while q * q <= T:
        plo = int(q * (float(a) - 1.4143)) - 2
        phi_ = int(q * (float(b) - 1.4141)) + 2
        for p in range(plo, phi_ + 1):
            if gcd(abs(p), q) != 1 or not alpha_in(p, q, a, b):
                continue
            if max(q * q, 2 * abs(p) * q, abs(p * p - 2 * q * q)) <= T:
                total += 1
        q += 1
    return total


def alpha_in(p, q, a, b):
    """a <= p/q + sqrt2 <= b, exact (a, b Fractions); sqrt2 irrational."""
    # p/q + sqrt2 >= a  <=>  sqrt2 >= a - p/q
    return sqrt2_ge(a - Fr(p, q)) and sqrt2_le(b - Fr(p, q))


def sqrt2_ge(r):
    if r <= 0:
        return True
    return 2 * r.denominator ** 2 >= r.numerator ** 2


def sqrt2_le(r):
    if r <= 0:
        return False
    return 2 * r.denominator ** 2 <= r.numerator ** 2


def sec_counts():
    say("== 2. Counting at matched height (counting exponent 2 for F against 1 for the Phase 79 translates)")
    Tmax = 100000
    mu = mobius_upto(Tmax)
    # inherited check: Phase 79 translate counts in [1,3]
    inh = [translate_count(10 ** e, Fr(1), Fr(3)) for e in (2, 3, 4, 5)]
    require(inh == [32, 307, 3051, 30557], "must reproduce Phase 79 translate counts")
    say("inherited Phase 79 translate counts in [1,3] for H <= 10^2..10^5:", inh, "(reproduced exactly)")
    a, b = Fr(3, 2), Fr(3)
    A, B = a * a, b * b
    # brute-force cross-check of the Moebius count
    for T in (60, 200, 400):
        brute = 0
        for p in range(1, T + 1):
            for q in range(1, p + 1):
                if gcd(p, q) == 1 and A * q <= p <= B * q and not (issq(p) and issq(q)):
                    brute += 1
        N0 = pairs_count_all(T, A, B)
        fast = coprime_count(T, A, B, mu, N0) - len(power_pairs(T, A, B, 2))
        require(brute == fast, "Moebius count must equal brute force")
    say("Moebius-sieve count equals brute-force count of nonsquare reduced pairs for T = 60, 200, 400 on I = [3/2, 3]")
    pi = pi_dec()
    cI = 3 / (pi * pi) * (Decimal(4) / 9 - Decimal(1) / 9)  # a^-2 - b^-2 = 4/9 - 1/9 = 1/3 -> 1/pi^2
    say("I = [3/2, 3]; predicted leading constant (3/pi^2)(a^-2 - b^-2) = 1/pi^2 =", rd(cI, 6))
    say("      T     N_F(T)   N_F/T^2   N_T(T)   N_T/T   N_F/N_T   (N_F/N_T)/T")
    for e in (2, 3, 4, 5):
        T = 10 ** e
        NF = coprime_count(T, A, B, mu, pairs_count_all(T, A, B)) - len(power_pairs(T, A, B, 2))
        NT = translate_count(T, a, b)
        require(NT <= (b - a + 1) * T, "Phase 79 Proposition 7 count N_T <= (b-a+1) T")
        say("%7d %9d %9s %8d %7s %9s %9s" % (T, NF, rd(Decimal(NF) / T / T, 5), NT, rd(Decimal(NT) / T, 4),
                                           rd(Decimal(NF) / NT, 2), rd(Decimal(NF) / NT / T, 5)))
    say("N_T(T) <= (b-a+1) T verified in each row (exact integer comparison); the ratio N_F/N_T grows like T")
    # higher roots
    say()
    say("higher roots F_k = {(p/q)^(1/k) : qX^k - p irreducible} on I = [3/2, 3]: count of reduced pairs with p<=T")
    say("   k   T        N_Fk     N_Fk/T^2  predicted c_k=(3/pi^2)(a^-k-b^-k)   excluded l-th powers")
    for k, T in ((2, 20000), (3, 20000), (4, 20000), (5, 20000), (6, 20000)):
        Ak, Bk = a ** k, b ** k
        N0 = pairs_count_all(T, Ak, Bk)
        C = coprime_count(T, Ak, Bk, mu, N0) if T <= Tmax else None
        ex = set()
        for l in (2, 3, 5):
            if k % l == 0:
                ex |= power_pairs(T, Ak, Bk, l)
        NF = C - len(ex)
        ck = 3 / (pi * pi) * (Decimal(Ak.denominator) / Decimal(Ak.numerator) - Decimal(Bk.denominator) / Decimal(Bk.numerator))
        say("%4d %7d %9d %10s %12s %22d" % (k, T, NF, rd(Decimal(NF) / T / T, 5), rd(ck, 5), len(ex)))
    say("the counting exponent is 2 for every k (excluded pairs number O(T), unrestricted degree-k numbers have exponent k+1)")
    say()


# ==========================================================================
# Section 3. Farey neighbours that are powers
# ==========================================================================
def sec_neighbours():
    say("== 3. No two positive rational squares are Farey neighbours (consecutive convergents cannot both be squares)")
    N = 30
    nviol = 0
    mind = None
    for a, b, c, d in product(range(1, N + 1), repeat=4):
        det = c * c * b * b - a * a * d * d
        if det == 0:
            continue
        require(abs(det) == abs(c * b - a * d) * (c * b + a * d), "difference of squares identity")
        require(abs(det) >= c * b + a * d, "|(cb-ad)(cb+ad)| >= cb+ad")
        if abs(det) == 1:
            nviol += 1
        mind = abs(det) if mind is None else min(mind, abs(det))
    say("all (a,b,c,d) in [1,30]^4: |c^2 b^2 - a^2 d^2| = |cb-ad|(cb+ad) >= cb+ad >= 2 whenever nonzero;",
        "determinant +-1 occurs", nviol, "times; smallest nonzero |det| =", mind)
    best = {}
    for l in range(2, 8):
        m = min((X ** l - Y ** l) for X in range(2, 60) for Y in range(1, X))
        best[l] = m
    say("min over 1<=Y<X<60 of X^l - Y^l for l = 2..7:", best, "(= 2^l - 1 at X=2, Y=1; never 1)")
    say("conclusion for l-th powers (l>=2): c^l b^l - a^l d^l = +-1 forces a = 0; hence no two positive l-th powers are Farey neighbours")
    # squares union cubes: Catalan pair
    pairs = []
    for a in range(1, 15):
        for b in range(1, 15):
            if gcd(a, b) != 1 or a * a > 200 or b * b > 200:
                continue
            for c in range(1, 6):
                for d in range(1, 6):
                    if gcd(c, d) != 1 or c ** 3 > 200 or d ** 3 > 200:
                        continue
                    det = a * a * d ** 3 - b * b * c ** 3
                    if abs(det) == 1:
                        pairs.append("%d/%d (square) ~ %d/%d (cube)" % (a * a, b * b, c ** 3, d ** 3))
    say("Farey neighbours (square, cube) with numerators and denominators <= 200:", "; ".join(pairs))
    say("so for k = 6 (excluded set = squares U cubes) two consecutive convergents CAN both be excluded, e.g. y = [8; 1, ...] has convergents 8/1 and 9/1")
    cv = convergents([8, 1, 2, 3])
    say("convergents of [8;1,2,3]:", cv, " -> 8/1 is a cube, 9/1 is a square")
    # neighbours of a square are nonsquares: example y = 2
    say()


# ==========================================================================
# Section 4. zero-run tables with the working base beta
# ==========================================================================
SC = 10 ** 400


def sqrt_enc(p, q, S=SC):
    lo = isqrt(p * S * S // q)
    return lo, lo + 1


def zero_run(xl, xh, bl, bh, S=SC):
    """greedy zero run after '10.' for base beta in [bl,bh]/S, target in [xl,xh]/S: r = x - beta in (0,1).
    returns L = # fractional zeros before the first nonzero digit (certified), via s_j = beta^j r."""
    rl, rh = xl - bh, xh - bl
    require(rl > 0 and rh < S, "need 0 < x - beta < 1 on the whole enclosure")
    sl, sh = rl, rh
    j = 0
    while True:
        j += 1
        sl = (sl * bl) // S
        sh = -((-(sh * bh)) // S)
        if sl >= S:
            return j - 1
        require(sh < S, "ambiguous digit in zero-run enclosure")


def exp_rows(xl, xh, rows, upper=False, A=None):
    """rows: list of (p,q) with beta = sqrt(p/q), H = p.  Returns (p,q,L,sigma,e) with
    L certified; sigma = L ln(base)/ln H and e = -ln|x-beta|/ln H are display values."""
    out = []
    for (p, q) in rows:
        bl, bh = sqrt_enc(p, q)
        if not upper:
            require(bl * bl > xh * SC, "window: beta^2 > x")
            rl, rh = xl - bh, xh - bl
            L = zero_run(xl, xh, bl, bh)
            base_l, base_h = bl, bh
        else:
            rl, rh = bl - xh, bh - xl
            L = zero_run(A * SC - xh, A * SC - xl, A * SC - bh, A * SC - bl)
            base_l, base_h = A * SC - bh, A * SC - bl
        require(rl > 0, "enclosure too coarse")
        if upper:
            xpl, xph = A * SC - xh, A * SC - xl
            require(base_l * base_l > xph * SC, "upper window: (A - beta)^2 > A - x")
        # the greedy zero run equals ceil(-ln r / ln base) - 1 (Phase 79 Lemma 1(2)); decided on enclosures
        lr_lo = ln_frac(Fr(rl, SC))[0]
        lr_hi = ln_frac(Fr(rh, SC))[1]
        lb_lo = ln_frac(Fr(base_l, SC))[0]
        lb_hi = ln_frac(Fr(base_h, SC))[1]
        with localcontext() as c:
            c.prec = 90
            t_min = (-lr_hi) / lb_hi
            t_max = (-lr_lo) / lb_lo
            c1 = int(t_min.to_integral_value(rounding=ROUND_CEILING)) - 1
            c2 = int(t_max.to_integral_value(rounding=ROUND_CEILING)) - 1
        require(c1 == c2 == L, "formula L = ceil(-ln r/ln base) - 1 equals the greedy zero run")
        lnH = ln_int(p)
        lnr = ln_frac(Fr(rl + rh, 2 * SC))
        lnb = ln_frac(Fr(base_l + base_h, 2 * SC))
        with localcontext() as c:
            c.prec = 80
            e = -lnr[0] / lnH[0]
            sig = L * lnb[0] / lnH[0]
        out.append((p, q, L, sig, e))
    return out


def sec_controls():
    say("== 4. Controls: zero-run score with the WORKING BASE beta (H = p = numerator of beta^2; display columns)")
    # --- sqrt 2 : y = 2 rational
    x2l = isqrt(2 * SC * SC)
    x2h = x2l + 1
    rows = [((2 * q - 1), q) for q in (10 ** 3 + 1, 10 ** 5 + 1, 10 ** 8 + 1, 10 ** 12 + 1)]
    # make sure rows are reduced and nonsquare
    rows = [(p, q) for (p, q) in rows if gcd(p, q) == 1 and not (issq(p) and issq(q))]
    res = exp_rows(x2l, x2h, rows)
    say("x = sqrt 2 (x^2 = 2 rational; beta = x itself is the excluded exact match); beta = sqrt((2q-1)/q) < x:")
    say("         p            q         L   sigma     e")
    for (p, q, L, sig, e) in res:
        say("%12d %12d %5d %8s %8s" % (p, q, L, rd(sig, 4), rd(e, 4)))
    say("the proved value is S = 1 (error |2 - p/q| = 1/q, H = p ~ 2q): scores tend to 1 from above (finite rows)")
    # x = 3/2 : x^2 = 9/4 is a rational square, x is rational and is not in F at all
    x15l = (3 * SC) // 2
    rows = []
    for q in (10 ** 3 + 1, 10 ** 5 + 1, 10 ** 8 + 1, 10 ** 12 + 1):
        require(q % 4 == 1)
        p = (9 * q - 1) // 4
        require(4 * p - 9 * q == -1 and gcd(p, q) == 1 and not (issq(p) and issq(q)))
        rows.append((p, q))
    res = exp_rows(x15l, x15l, rows)
    say("x = 3/2 (x^2 = 9/4 is a rational square; x is rational, so no beta in F equals x): beta = sqrt(p/q), 4p - 9q = -1 (Farey neighbours of 9/4, never squares):")
    say("         p            q         L   sigma     e")
    for (p, q, L, sig, e) in res:
        say("%12d %12d %5d %8s %8s" % (p, q, L, rd(sig, 4), rd(e, 4)))
    say("again S = 1: |9/4 - p/q| = 1/(4q) and H = p ~ 9q/4")
    # neighbours of 2 : 9/4 is a square and is excluded, its neighbours are not
    nb = [(2 * q + 1, q) for q in range(1, 40) if issq(2 * q + 1) and issq(q)]
    say("Farey neighbours (2q+1)/q of 2 that are squares for q<40:", nb, "-> excluded; infinitely many neighbours remain (squares never are neighbours of squares)")
    # --- cube root of 2 : y = 2^(2/3) = cbrt(4)
    c2l = iroot(2 * SC ** 3, 3)
    c2h = c2l + 1
    y4l = iroot(4 * SC ** 3, 3)
    y4h = y4l + 1
    cf = cf_enclosure(Fr(y4l, SC), Fr(y4h, SC))
    cv = convergents(cf)
    say("x = 2^(1/3), y = x^2 = 4^(1/3): certified continued fraction [%s;%s...] (%d terms)" % (cf[0], ",".join(map(str, cf[1:12])), len(cf)))
    low = [(p, q) for (p, q) in cv if q > 50 and not (issq(p) and issq(q)) and Fr(p, q) < Fr(y4l, SC)][:5]
    up = [(p, q) for (p, q) in cv if q > 50 and not (issq(p) and issq(q)) and Fr(p, q) > Fr(y4h, SC)][:4]
    res = exp_rows(c2l, c2h, low)
    say("lower approximants beta = sqrt(p/q) < x from nonsquare convergents of y:")
    say("        p           q        L   sigma     e")
    for (p, q, L, sig, e) in res:
        say("%12d %12d %5d %8s %8s" % (p, q, L, rd(sig, 4), rd(e, 4)))
    resu = exp_rows(c2l, c2h, up, upper=True, A=3)
    say("upper approximants beta > x, reflected with A = 3: working base is 3 - beta, r = beta - x:")
    for (p, q, L, sig, e) in resu:
        say("%12d %12d %5d %8s %8s" % (p, q, L, rd(sig, 4), rd(e, 4)))
    say("S^F(2^(1/3)) = mu_sq(4^(1/3)) lies in [2, 3] elementarily (Liouville) and equals 2 by Roth (External input);",
        "S for the cubic family F_3 is 1 (x^3 = 2 rational, exact match excluded)")
    # --- e
    K = 160
    s = Fr(0)
    fact = 1
    for k in range(0, K + 1):
        if k:
            fact *= k
        s += Fr(2 ** k, fact)
    tail = Fr(2 ** (K + 1), 1)
    ff = 1
    for k in range(1, K + 2):
        ff *= k
    tail = Fr(2 ** (K + 1), ff) * 2  # sum_{k>K} 2^k/k! <= 2^(K+1)/(K+1)! * 1/(1-2/(K+2)) <= 2 * 2^(K+1)/(K+1)!
    e2l, e2h = s, s + tail
    s1 = Fr(0)
    fact = 1
    for k in range(0, K + 1):
        if k:
            fact *= k
        s1 += Fr(1, fact)
    t1 = Fr(2, ff)
    el, eh = s1, s1 + t1
    cf = cf_enclosure(e2l, e2h)
    # Euler's pattern for e^2 : [7; 2,1,1,3,18, 5,1,1,6,30, 8,1,1,9,42, ...] = [7; (3m-1,1,1,3m,12m+6) for m>=1]
    pat = [7]
    m = 1
    while len(pat) < len(cf):
        pat += [3 * m - 1, 1, 1, 3 * m, 12 * m + 6]
        m += 1
    pat = pat[: len(cf)]
    require(cf == pat, "certified continued fraction of e^2 must match Euler's pattern")
    say("x = e (named transcendental input), y = e^2: certified partial quotients (%d terms) equal Euler's pattern [7; 2,1,1,3,18, 5,1,1,6,30, 8,1,1,9,42, ...]" % len(cf))
    say("   pattern: a_{5m-4..5m} = (3m-1, 1, 1, 3m, 12m+6); partial quotients grow linearly, so log a_{n+1}/log q_n -> 0 and mu(e^2) = 2 (External input: Euler 1737; the pattern is verified here only for the printed terms)")
    cv = convergents(cf)
    elo = (el.numerator * SC) // el.denominator
    ehi = -((-(eh.numerator * SC)) // eh.denominator)
    lows = [(p, q) for (p, q) in cv if q > 100 and not (issq(p) and issq(q)) and Fr(p, q) < e2l][:5]
    res = exp_rows(elo, ehi, lows)
    say("lower approximants beta = sqrt(p/q) < e from nonsquare convergents of e^2:")
    say("        p              q         L   sigma     e")
    for (p, q, L, sig, e) in res:
        say("%15d %15d %5d %8s %8s" % (p, q, L, rd(sig, 4), rd(e, 4)))
    nsq = sum(1 for (p, q) in cv if issq(p) and issq(q))
    say("squares among the first %d convergents of e^2: %d" % (len(cv), nsq))
    say("S^F(e) = mu_sq(e^2) = 2: mu_sq(y) <= mu(y) = 2 and mu_sq(y) >= 2 for irrational y (Lemma in section 3); printed rows are finite measurements")
    say()


# ==========================================================================
# Section 5. Designed examples: squares carry the exponent; nonsquare Liouville
# ==========================================================================
def sec_liouville():
    say("== 5. Designed Liouville examples")
    from math import factorial
    # A: x = 1 + sum 10^(-k!), y = x^2, s_j = x_j^2
    J = 6
    ok_gcd = []
    xj = {}
    for j in range(1, J + 1):
        Uj = sum(10 ** (factorial(j) - factorial(k)) for k in range(1, j + 1)) + 10 ** factorial(j)
        # x_j = 1 + sum_{k<=j} 10^{-k!} = (10^{j!} + sum 10^{j!-k!}) / 10^{j!}
        require(gcd(Uj, 10) == 1, "numerator coprime to 10: lowest terms")
        require(Uj % 10 == 1)
        xj[j] = (Uj, 10 ** factorial(j))
        ok_gcd.append(j)
    say("A. x = 1 + sum_k 10^(-k!) : x_j = U_j/10^(j!) in lowest terms for j = 1..%d (U_j = 1 mod 10); s_j = x_j^2 has denominator 10^(2 j!)" % J)
    # tail bound: x - x_j < 2*10^-((j+1)!) ; delta_j = x^2 - s_j = (x - x_j)(x + x_j) < 4.5 * 10^-((j+1)!)
    for j in range(1, J):
        tb = Fr(2, 10 ** factorial(j + 1))
        # sum_{k>j} 10^-k! <= 10^-(j+1)! (1 + 10^-1 + ...) < (10/9) 10^-(j+1)!  <= 2 * 10^-(j+1)!
        s_tail = sum(Fr(1, 10 ** factorial(k)) for k in range(j + 1, j + 4))
        require(s_tail < tb)
    # separation for rationals != s_j
    say("   for every rational r = p/q (lowest terms) with r != s_j:  |r - s_j| >= 1/(q 10^(2 j!)), and 0 < y - s_j < 4.5 * 10^-((j+1)!)  (exact, tail <= (10/9) 10^-(j+1)!)")
    say("   hence |y - r| >= 1/(2 q 10^(2 j!)) whenever q <= Q_j := 10^((j+1)! - 2 j!)/9;  exponent bound on (Q_{j-1}, Q_j]:")
    say("   j   Q_{j-1}   upper bound for -ln|y-r|/ln q on (Q_{j-1}, Q_j]  [1 + (ln 2 + 2 j! ln 10)/ln Q_{j-1}, rounded up]")
    ln10 = ln_int(10)
    ln2 = ln_int(2)
    ln9 = ln_int(9)
    for j in range(4, 15):
        lnQ_lo = (factorial(j) - 2 * factorial(j - 1)) * ln10[0] - ln9[1]
        num_hi = ln2[1] + 2 * factorial(j) * ln10[1]
        with localcontext() as c:
            c.prec = 90
            ub = 1 + num_hi / lnQ_lo + MARG
        say("  %2d   10^(%d)/9   %s" % (j, factorial(j) - 2 * factorial(j - 1), ce(ub, 4)))
    say("   the bounds decrease to 3 (limit 1 + 2/(1-2/j)); therefore mu_sq(y) <= 3 while s_j are rationals (squares) with exponent -> infinity: mu(y) = infinity")
    for j in (4, 5):
        require(9 * 10 ** (4 * factorial(j)) < 10 ** factorial(j + 1), "delta_j < 1/(2 den^2): s_j is a convergent of y (Legendre)")
    say("   Legendre: 4.5 * 10^-((j+1)!) < 1/(2 * 10^(4 j!)) holds exactly for j = 4, 5 (and for every j >= 4 since (j+1)! > 4 j! + 1), so s_j is a convergent of y for j >= 4")
    # proxy: continued fraction of s_6 and the squares among its convergents
    Uj, Dj = xj[6]
    P, Q = Uj * Uj, Dj * Dj
    terms = cf_rational(P, Q)
    cv = convergents(terms)
    sq_idx = [(n, p, q) for n, (p, q) in enumerate(cv) if issq(p) and issq(q) and q > 1]
    say("   proxy s_6 (den 10^1440): %d partial quotients; convergents that are rational squares (with q > 1): %d" % (len(terms), len(sq_idx)))
    prev_sq_check = {}
    for j in range(1, 6):
        Uj_, Dj_ = xj[j]
        sj = (Uj_ * Uj_, Dj_ * Dj_)
        idxs = [n for n, (p, q) in enumerate(cv) if (p, q) == sj]
        if idxs:
            n = idxs[0]
            a_next = terms[n + 1]
            # exponent of s_j as an approximation of s_6 (proxy of y; y - s_6 < 10^-5000 is negligible)
            err_num = abs(P * sj[1] - sj[0] * Q)
            lnerr = ln_int(err_num)
            lnden = ln_int(Q * sj[1])
            lnq = ln_int(sj[1])
            with localcontext() as c:
                c.prec = 80
                ex = (lnden[0] - lnerr[1]) / lnq[1]
            say("   s_%d is convergent #%d: q = 10^%d, next partial quotient has %d digits, exponent -ln|y-s_%d|/ln q = %s" % (
                j, n, 2 * factorial(j), len(str(a_next)), j, rd(ex, 3)))
            prev_sq_check[j] = n
        else:
            say("   s_%d is not a convergent of the proxy (needs (j+1)! > 4 j! + 1)" % j)
    # nonsquare convergents: max exponent over windows of q
    wins = [(10 ** 3, 10 ** 48), (10 ** 48, 10 ** 240), (10 ** 240, 10 ** 480)]
    for (lo_q, hi_q) in wins:
        mx = Decimal(0)
        where = None
        for n, (p, q) in enumerate(cv):
            if q <= lo_q or q > hi_q or (issq(p) and issq(q)):
                continue
            err_num = abs(P * q - p * Q)
            if err_num == 0:
                continue
            lerr = ln_int(err_num)
            lden = ln_int(Q * q)
            lq = ln_int(q)
            with localcontext() as c:
                c.prec = 80
                ex = (lden[0] - lerr[1]) / lq[1]
            if ex > mx:
                mx, where = ex, (n, len(str(q)))
        say("   max over NONSQUARE convergents with 10^%d < q <= 10^%d of -ln|y - p/q|/ln q (finite measurement, proxy s_6): %s at convergent #%d (q has %d digits)" % (
            len(str(lo_q)) - 1, len(str(hi_q)) - 1, rd(mx, 3), where[0], where[1]))
    say("   the exponent of s_j as an approximation of y is (j+1)!/(2 j!) = (j+1)/2 up to O(1/ln q) (error ~ 10^-(j+1)!, q = 10^(2 j!)): unbounded, but it is carried by rational squares only")
    # B: y_B = 1 + sum 3^-(k!+1) : truncations are nonsquare
    say()
    say("B. y = 1 + sum_k 3^-(k!+1) (Liouville); truncations y_j = U_j/3^(j!+1) are NONSQUARE rationals (j >= 2: odd exponent j!+1 in the denominator; j = 1: 10/9 has nonsquare numerator):")
    say("   j     q = 3^(j!+1)   exponent lower bound (floor)  [error y - y_j in (3^-((j+1)!+1), 2*3^-((j+1)!+1))]")
    for j in range(1, 7):
        Uj = 3 ** (factorial(j) + 1) + sum(3 ** (factorial(j) - factorial(k)) for k in range(1, j + 1))
        require(Uj % 3 == 1 and gcd(Uj, 3) == 1)
        require(not (issq(Uj) and issq(3 ** (factorial(j) + 1))), "truncation is a nonsquare rational")
        # error y - y_j < sum_{k>j} 3^-(k!+1) <= 1.5 * 3^-((j+1)!+1)
        lnq = ln_int(3 ** (factorial(j) + 1))
        err_hi_ln = ln_int(3 ** (factorial(j + 1) + 1))  # error < 2 * 3^-((j+1)!+1) <= 3^-((j+1)!)
        with localcontext() as c:
            c.prec = 90
            lb = (factorial(j + 1) * ln_int(3)[0] - MARG) / lnq[1] - MARG
        say("  %2d   3^%d   %s" % (j, factorial(j) + 1, fl(lb, 3)))
    say("   exponents -> infinity, so mu_sq(y_B) = infinity and S^F(sqrt(y_B)) = infinity with every approximant in the family")
    say()


# ==========================================================================
# Section 6. Higher roots: irreducibility, height after reduction
# ==========================================================================
def poly_mod_irreducible(coeffs, r):
    """coeffs high->low over F_r; Rabin test for irreducibility of a polynomial (leading coeff invertible)."""
    n = len(coeffs) - 1

    def trim(a):
        while a and a[-1] == 0:
            a.pop()
        return a

    def pmod(a, m):
        a = a[:]
        inv = pow(m[-1], -1, r)
        while len(a) >= len(m):
            if a[-1] == 0:
                a.pop()
                continue
            f = a[-1] * inv % r
            sh = len(a) - len(m)
            for i in range(len(m)):
                a[sh + i] = (a[sh + i] - f * m[i]) % r
            a.pop()
        return trim(a)

    def pmul(a, b):
        res = [0] * (len(a) + len(b) - 1) if a and b else []
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    res[i + j] = (res[i + j] + x * y) % r
        return res

    def pgcd(a, b):
        a, b = trim(a[:]), trim(b[:])
        while b:
            a, b = b, pmod(a, b)
        return a

    def psub(a, b):
        L = max(len(a), len(b))
        res = [((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % r for i in range(L)]
        return trim(res)

    m = [c % r for c in reversed(coeffs)]  # low->high
    if m[-1] == 0:
        return False
    x = [0, 1]

    def powx(e):
        # x^(r^e) mod m by repeated r-th powering
        cur = x[:]
        for _ in range(e):
            res = [1]
            base = cur[:]
            ee = r
            while ee:
                if ee & 1:
                    res = pmod(pmul(res, base), m)
                base = pmod(pmul(base, base), m)
                ee >>= 1
            cur = res
        return cur

    primes_n = [l for l in range(2, n + 1) if n % l == 0 and all(l % d for d in range(2, l))]
    xr = powx(n)
    if psub(xr, x):
        return False
    for l in primes_n:
        g = pgcd(m, psub(powx(n // l), x))
        if len(g) > 1:
            return False
    return True


def degree_via_roots(p, q, k):
    """minimal m>=1 with beta^m rational, beta=(p/q)^(1/k): p^m and q^m must both be k-th powers."""
    for m in range(1, k + 1):
        if is_pow(p ** m, k) and is_pow(q ** m, k):
            return m
    return None


def sec_roots():
    say("== 6. Higher roots beta = (p/q)^(1/k): irreducibility (Capelli), height after reduction, repeated representations")
    from math import gcd as g2
    mism = 0
    tot = 0
    for k in range(2, 9):
        for p in range(2, 61):
            for q in range(1, p):
                if g2(p, q) != 1:
                    continue
                tot += 1
                ev = list(factor(p).values()) + list(factor(q).values())
                g = 0
                for v in ev:
                    g = g2(g, v)
                m_exp = k // g2(k, g)
                m_dir = degree_via_roots(p, q, k)
                if m_exp != m_dir:
                    mism += 1
                    continue
                irr = g2(k, g) == 1
                capelli = all(not (is_pow(p, l) and is_pow(q, l)) for l in range(2, k + 1) if k % l == 0 and all(l % d for d in range(2, l)))
                require(irr == capelli, "gcd(k, g) = 1 iff p/q is not an l-th power for every prime l | k")
    require(mism == 0, "degree by exponent vector must equal degree by integer k-th-root test")
    say("%d triples (k in 2..8, coprime 1<=q<p<=60): degree of beta from the exponent vector equals degree from the integer k-th-root test; qX^k - p irreducible iff p/q is not an l-th power for each prime l | k (Capelli; -4y^4 cannot occur for p/q > 0)" % tot)
    say("   k  p/q      g  deg  reduced polynomial (primitive)            height  naive qX^k-p height  certificate")
    ex = [(3, 2, 1), (3, 8, 1), (3, 27, 8), (4, 4, 1), (4, 2, 1), (4, 9, 4), (4, 81, 16), (6, 4, 1), (6, 8, 1), (6, 36, 1), (6, 12, 1),
          (6, 64, 1), (5, 32, 1), (5, 3, 2)]
    for (k, p, q) in ex:
        ev = list(factor(p).values()) + list(factor(q).values())
        g = 0
        for v in ev:
            g = g2(g, v)
        e = g2(k, g)
        m = k // e
        # c = c0^g ; beta^m = c0^s with s = g/e
        c0p, c0q = iroot(p, g), iroot(q, g)
        require(c0p ** g == p and c0q ** g == q)
        s = g // e
        pr, qr = c0p ** s, c0q ** s
        if m == 1:
            poly = "%d X - %d" % (qr, pr)
        else:
            poly = "%d X^%d - %d" % (qr, m, pr)
        if e == 1:
            # modular witness
            wit = "none<=97"
            coeffs = [q] + [0] * (k - 1) + [-p]
            for r in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97):
                if q % r == 0 or p % r == 0:
                    continue
                if poly_mod_irreducible(coeffs, r):
                    wit = "irreducible mod %d" % r
                    break
            cert = wit + " (Capelli)"
        else:
            # explicit proper factor: q0^e X^k - p0^e divisible by q0 X^(k/e) - p0 with c0 = c0p/c0q ... verify division
            qq, pp = c0q ** g, c0p ** g
            # X^k = (X^(k/e))^e ; (qq X^k - pp) with qq = c0q^g, pp = c0p^g and g = e*s: factor q' Y - p' where Y = X^(k/e) has
            # c0^(g/e)=c0^s: qq Y^e - pp = (c0q^s Y - c0p^s) * (sum ...)
            a_, b_ = c0q ** s, c0p ** s
            # polynomial identity in Y: a_^e Y^e - b_^e = (a_ Y - b_) * sum_{i<e} a_^i Y^i b_^(e-1-i)
            lhs = [a_ ** e] + [0] * (e - 1) + [-(b_ ** e)]
            fac = [a_ ** (e - 1 - i) * b_ ** i * 1 for i in range(e)]  # coefficients of Y^(e-1-i) are a_^(e-1-i) b_^i
            prod = [0] * (e + 1)
            lin = [a_, -b_]
            for i, c in enumerate(fac):
                for j2, d in enumerate(lin):
                    prod[i + j2] += c * d
            require(prod == lhs, "explicit factorization identity")
            cert = "factor %d Y - %d, Y = X^%d" % (a_, b_, k // e) if k // e > 1 else "factor %d X - %d" % (a_, b_)
        say("%4d %5s %3d %4d  %-40s %8d %10d  %s" % (k, "%d/%d" % (p, q), g, m, poly, max(pr, qr), max(p, q), cert))
    # repeated representations across k
    seen = {}
    coll = 0
    for k in range(2, 7):
        for p in range(2, 41):
            for q in range(1, p):
                if g2(p, q) != 1:
                    continue
                ev = list(factor(p).values()) + list(factor(q).values())
                g = 0
                for v in ev:
                    g = g2(g, v)
                if g2(k, g) != 1:
                    continue
                # beta^(60) = (p/q)^(60/k): a rational number identifying beta up to the degree-k irreducible classes
                key = Fr(p, q) ** (60 // k) if 60 % k == 0 else None
                if key is None:
                    continue
                if key in seen and seen[key][0] != k:
                    coll += 1
                seen[key] = (k, p, q)
    require(coll == 0)
    say("repeated representations: beta = (p/q)^(1/k) with qX^k-p irreducible determines (p,q) uniquely for fixed k, and the families F_k (k = 2..6, p<=40) are pairwise disjoint (degree k): 0 collisions")
    say("a reducible choice reduces the degree and the height: (6; 36/1) gives beta = 6^(1/3), height 6 instead of 36")
    say()



# ==========================================================================
# Section 7. The golden mean: greedy map, Parry measure, orbit versus integer reduction
# ==========================================================================
PH = {0: ONE}
for _k in range(1, 40):
    PH[_k] = PH[_k - 1] * PHI
    PH[-_k] = PH[-_k + 1] * IPHI
PHI2 = PHI * PHI
C_PARRY = E(Fr(2, 5), Fr(1, 5))  # density constant c = phi^2/(phi^2+1) = (phi+2)/5
INV_PHI_PLUS2 = E(Fr(3, 5), Fr(-1, 5))  # 1/(phi+2) = (3 - phi)/5


def emin(a, b):
    return a if elt_le(a, b) else b


def emax(a, b):
    return b if elt_le(a, b) else a


def adm_words(n):
    ws = [""]
    for _ in range(n):
        ws = [w + c for w in ws for c in "01" if not (w.endswith("1") and c == "1")]
    return ws


def cyl_interval(w):
    n = len(w)
    lo = ZERO
    for i, ch in enumerate(w, 1):
        if ch == "1":
            lo = lo + PH[-i]
    ln = PH[-n] if w[-1] == "0" else PH[-n - 1]
    return lo, lo + ln


def density_mass(lo, hi):
    """integral of h(x) = c (1 + phi^-1 [x < phi^-1]) over [lo, hi]."""
    cut = emax(lo, emin(hi, IPHI))
    return C_PARRY * ((hi - lo) + IPHI * (cut - lo))


def markov_mass(w):
    n = len(w)
    return PH[3 - n - (w[0] == "1") - (w[-1] == "1")] * INV_PHI_PLUS2


def floor_phi(u, v, B):
    """floor((u + v*phi)/B) for integers u, v and B > 0."""
    if v == 0:
        w = 0
    elif v > 0:
        w = isqrt(5 * v * v)
    else:
        w = -isqrt(5 * v * v) - 1
    return (2 * u + v + w) // (2 * B)


def greedy_digits_int(N, B, n):
    """first n greedy phi-digits of x = N/B (0 <= x < 1) by exact integer arithmetic on (u + v phi)/B."""
    u, v = N, 0
    out = []
    for _ in range(n):
        u, v = v, u + v
        d = floor_phi(u, v, B)
        out.append(d)
        u -= d * B
    return out


def arctan_inv_int(n, S):
    x = S // n
    total = x
    term = x
    k = 1
    n2 = n * n
    sign = 1
    while term:
        term //= n2
        k += 2
        sign = -sign
        total += sign * (term // k)
    return total


def sec_golden():
    say("== 7. Golden mean: greedy map, admissible words, Parry measure")
    # field arithmetic sanity
    require(PHI * PHI == PHI + ONE and IPHI * PHI == ONE and PSI * PHI == E(-1))
    require(C_PARRY * (ONE + PH[-2]) == ONE, "c (1 + phi^-2) = 1")
    require(INV_PHI_PLUS2 * (PHI + E(2)) == ONE)
    require(C_PARRY == PH[2] * INV_PHI_PLUS2, "c = phi^2/(phi+2)")
    # endpoint conventions
    require(PH[-1] + PH[-2] == ONE, "greedy expansion of 1 is 0.11 (finite)")
    require(PH[-1] == (ONE - PH[-2]), "quasi-greedy 1 = 0.(10)^infinity: phi^-1/(1-phi^-2) = 1")
    require(PH[-2] * PHI == PH[-1], "0.0(10)^infinity = phi^-2/(1-phi^-2) = phi^-1 = 0.1 (finite)")
    x, d = T_phi(IPHI)
    require(x == ZERO and d == 1)
    say("endpoint convention: T(x) = phi x - floor(phi x) on [0,1); 1 = 0.11 (greedy, finite; 1 is outside [0,1)), quasi-greedy 1 = 0.(10)^oo; 1/phi = 0.1 = 0.0(10)^oo (second form not greedy)")
    say("admissible words: no factor 11 and no tail (10)^oo; number of admissible words of length n = Fibonacci: " + ",".join(str(len(adm_words(n))) for n in range(1, 10)))
    # density and Perron-Frobenius
    def h(xx):
        return C_PARRY * (ONE + (IPHI if elt_lt(xx, IPHI) else ZERO))

    for xx in (E(Fr(1, 3)), E(Fr(1, 2)), E(Fr(3, 5)), E(Fr(7, 10)), E(Fr(9, 10)), E(0, Fr(1, 3))):
        pre = [xx * IPHI]
        y1 = (xx + ONE) * IPHI
        if elt_lt(y1, ONE):
            pre.append(y1)
        lhs = ZERO
        for y in pre:
            lhs = lhs + h(y) * IPHI
        require(lhs == h(xx), "Perron-Frobenius: h(x) = sum_{Ty=x} h(y)/phi")
    say("Perron-Frobenius operator fixes h(x) = c (1 + phi^-1 [x < phi^-1]) with c = (phi+2)/5 (exact at six test points of both branches); mu[0,1/phi) = %s, mu[1/phi,1) = 1/(phi+2) = %s" % (
        rd(density_mass(ZERO, IPHI).val(), 6), rd(INV_PHI_PLUS2.val(), 6)))
    require(density_mass(IPHI, ONE) == INV_PHI_PLUS2 and density_mass(ZERO, IPHI) + density_mass(IPHI, ONE) == ONE)
    # cylinder masses: integral of h vs Markov product formula
    nbad = 0
    for n in range(1, 13):
        tot = ZERO
        for w in adm_words(n):
            lo, hi = cyl_interval(w)
            m1 = density_mass(lo, hi)
            m2 = markov_mass(w)
            if m1 != m2:
                nbad += 1
            tot = tot + m2
        require(tot == ONE, "masses of length-n cylinders sum to 1")
    require(nbad == 0, "integral of h over each cylinder equals phi^(3-n-[w1=1]-[wn=1])/(phi+2)")
    say("cylinder mass formula  mu[w] = phi^(3 - n - [w_1=1] - [w_n=1]) / (phi+2)  verified exactly in Q(sqrt5) for all admissible w, n <= 12 (integral of h over the cylinder interval; Markov chain P(0->1) = phi^-2, P(0->0) = phi^-1, P(1->0) = 1, stationary (phi^2, 1)/(phi+2))")
    # invariance mu(T^-1 [w]) = mu[w]
    for n in range(1, 11):
        for w in adm_words(n):
            s = markov_mass("0" + w)
            if w[0] == "0":
                s = s + markov_mass("1" + w)
            require(s == markov_mass(w), "invariance")
    say("invariance mu[w] = sum over admissible d of mu[d w] verified exactly for all admissible w of length <= 10")
    say("   word     Parry mass        value     equipartition 2^-n")
    for w in ("0", "1", "00", "01", "10", "000", "001", "010", "100", "101"):
        say("   %-5s  %-16s %8s     %s" % (w, "phi^%d/(phi+2)" % (3 - len(w) - (w[0] == "1") - (w[-1] == "1")),
                                         rd(markov_mass(w).val(), 5), rd(Decimal(1) / 2 ** len(w), 5)))
    # Lebesgue marginal of d_n versus Parry
    say("Lebesgue measure of {d_n = 1} for n = 1..12 (exact cylinder lengths) versus the stationary Parry value 1/(phi+2) = %s:" % rd(INV_PHI_PLUS2.val(), 5))
    row = []
    for n in range(1, 13):
        tot = ZERO
        for w in adm_words(n):
            if w[-1] == "1":
                tot = tot + PH[-n - 1]
        row.append(rd(tot.val(), 4))
    say("   " + " ".join(row))
    say("   (Lebesgue measure is not T-invariant: the marginal converges to the Parry value, and frequencies along an orbit are governed by mu, not by 1/2)")
    say()

    # ----- orbit iteration versus fract(phi^n x) versus integer reduction
    say("== 8. Orbit iteration T^n x versus reduction fract(phi^n x), and integer multiplication M_m x = fract(m x)")
    x = E(Fr(1, 2))
    t = x
    rowl = []
    for n in range(0, 9):
        f = fract(epow(PHI, n) * x)
        rowl.append((n, t, f, t == f))
        t, _d = T_phi(t)
    say("x = 1/2:  n  T^n(x)   fract(phi^n x)  equal")
    for (n, tt, ff, eq) in rowl:
        say("   %d  %s  %s  %s" % (n, rd(tt.val(), 5), rd(ff.val(), 5), "yes" if eq else "NO"))
    require(rowl[3][3] is False and rowl[2][3] is True)
    say("T^n x = phi^n x - P_n with P_n = sum_k d_k phi^(n-k) in Z[phi] (not in Z): the orbit and fract(phi^n x) differ from n = 3 on")
    # identity T^n x = phi^n x - P_n
    for x0 in (E(Fr(1, 2)), E(Fr(3, 7)), E(Fr(2, 9), Fr(1, 3))):
        t = x0
        P = ZERO
        for n in range(1, 25):
            t, d = T_phi(t)
            P = P * PHI + E(d)
            require(t == epow(PHI, n) * x0 - P, "T^n x = phi^n x - P_n")
    # commutation with integer multiplication
    ngrid = nbad = neq = 0
    for b in range(2, 10):
        for a in range(1, b):
            for m in range(1, 7):
                x0 = E(Fr(a, b))
                lhs = T_phi(fract(E(m) * x0))[0]
                rhs = fract(E(m) * T_phi(x0)[0])
                kfl = (E(m) * x0).floor()
                ngrid += 1
                diff = lhs - rhs
                require(fract(diff + PHI * E(kfl)) == ZERO, "T(M_m x) - M_m(T x) = -phi*floor(m x) mod 1")
                eq = lhs == rhs
                require(eq == (kfl == 0), "commutation iff floor(m x) = 0")
                neq += eq
    say("T(M_m x) - M_m(T x) = -phi floor(m x) (mod 1): exact for %d pairs (x = a/b, b<9, m<7); T and M_m commute exactly when floor(m x) = 0 (%d of %d pairs)" % (ngrid, neq, ngrid))
    # integer base 2 commutes (control)
    n2 = 0
    for b in range(2, 10):
        for a in range(1, b):
            for m in range(1, 7):
                x0 = Fr(a, b)
                lhs = (2 * (m * x0 - (m * x0).__floor__())) % 1
                rhs = (m * ((2 * x0) % 1)) % 1
                require(lhs == rhs)
                n2 += 1
    say("control: for the integer base 2, T_2 M_m = M_m T_2 for the same %d pairs (digit shift commutes with integer multiplication; used in cut_card of Phase78Multipliers.lean for GF-589)" % n2)
    # rational base 3/2: raw power orbit is not a greedy orbit
    xr = Fr(1, 2)
    br = Fr(3, 2)
    tt = xr
    out = []
    for n in range(0, 7):
        raw = (br ** n * xr) % 1
        out.append("%d: T=%s raw=%s%s" % (n, tt, raw, "" if tt == raw else " (differ)"))
        u = br * tt
        tt = u - (u.numerator // u.denominator)
    say("rational base 3/2, x = 1/2: " + "; ".join(out))
    say("so the raw power orbit fract(beta^n x) is not the greedy beta-orbit: Lemma R (rational base, Phase 79) concerns the raw sequence ||q beta^n x||, not greedy beta-expansions")
    say()

    # ----- GF-589 at the golden mean
    say("== 9. GF-589 at beta = phi: refutation families")
    # (a) power form: x = phi
    L = [2, 1]
    for _ in range(100):
        L.append(L[-1] + L[-2])  # Lucas L_0 = 2, L_1 = 1
    for n in range(2, 80):
        z = epow(PHI, n + 1) - E(L[n + 1])
        require(z == -epow(PSI, n + 1), "phi^m - L_m = -psi^m")
        require(elt_lt((PHI + ONE) * (z if z.sgn() >= 0 else -z), ONE))
    say("x = phi: |phi^n x - L_{n+1}| = phi^-(n+1) and (phi+1)|phi^n x - L_{n+1}| = phi^(1-n) < 1 for 2 <= n <= 79 (exact in Q(sqrt5)); the cut inequality of GF-589 fails for every n >= 2 with q = 1")
    # (b) all of Q(sqrt5): power form
    say("(R1) power form, x in Q(sqrt5) with D = lcm of denominators of (a, b) in x = a + b phi: ||D phi^n x|| = D |psi^n x'| -> 0")
    say("   x                    D    n=10         n=20         n=30     first n with ||D phi^n x|| < 1/(3 D^2)")
    for x0 in (PHI, E(Fr(1, 2)), E(Fr(1, 3), Fr(1, 3)), E(0, Fr(1, 7)), E(Fr(-1, 9), Fr(2, 9)), E(Fr(5, 4), Fr(-3, 8))):
        Dn = x0.a.denominator * x0.b.denominator // gcd(x0.a.denominator, x0.b.denominator)
        vals = {}
        first = None
        for n in range(1, 61):
            z = E(Dn) * epow(PHI, n) * x0
            require(z.a.denominator == 1 and z.b.denominator == 1, "D phi^n x in Z[phi]")
            zc = z.conj()
            az = zc if zc.sgn() >= 0 else -zc
            dz = dist_int(z)
            if elt_lt(az, E(Fr(1, 2))):
                require(dz == az, "||z|| = |z'| when |z'| < 1/2")
            if first is None and elt_lt(dz * E(3 * Dn * Dn), ONE):
                first = n
            if n in (10, 20, 30):
                vals[n] = dz.val()
        say("   %-18s %3d  %-11s  %-11s  %-11s  %s" % ("%s+%sphi" % (x0.a, x0.b), Dn, "%.2e" % float(vals[10]), "%.2e" % float(vals[20]),
                                                    "%.2e" % float(vals[30]), first))
    say("hence for every x in Q(sqrt5) and every Q >= D(x) the power-form cut fails for all large n: no cut exists (for every positive threshold)")
    # (c) orbit form: terminating expansions
    cnt = tot = 0
    maxlen = 0
    lens = {}
    for a in range(-100, 101):
        for b in list(range(-60, 0)) + list(range(1, 61)):
            z = E(a, b)
            if not (z.sgn() > 0 and elt_lt(z, ONE)):
                continue
            tot += 1
            t = z
            for step in range(1, 400):
                t, d = T_phi(t)
                if t == ZERO:
                    break
            else:
                step = None
            require(step is not None, "every element of Z[phi] in (0,1) has a finite greedy expansion")
            cnt += 1
            maxlen = max(maxlen, step)
            lens[step] = lens.get(step, 0) + 1
    say("(R2) orbit form, terminating x: all %d irrational elements a + b phi (|a|<=100, 1<=|b|<=60) of Z[phi] in (0,1) have a finite greedy expansion (T^n x = 0 for n >= length; longest length %d)" % (tot, maxlen))
    say("   so ||q T^n x|| = 0 for every q and every n >= length: the naive orbit cut fails for EVERY Q >= 1 and N >= length(x); x = 1/phi = 0.1, phi^-2 = 0.01 are irrational (over Q)")
    # (d) orbit form: cycles of the phi-transformation on elements of Q(sqrt5)
    cycles = []
    seen = set()
    nstart = 0
    for Dn in range(1, 7):
        for v in range(-3 * Dn, 3 * Dn + 1):
            for u in range(-3 * Dn, 3 * Dn + 1):
                z = E(Fr(u, Dn), Fr(v, Dn))
                if not (z.sgn() >= 0 and elt_lt(z, ONE)):
                    continue
                nstart += 1
                path = []
                idx = {}
                cur = z
                cyc = None
                for i in range(70):
                    if cur in idx:
                        cyc = tuple(path[idx[cur]:])
                        break
                    idx[cur] = i
                    path.append(cur)
                    cur, _d = T_phi(cur)
                require(cyc is not None, "orbit of an element of Q(sqrt5) is eventually periodic")
                key = frozenset(cyc)
                if key not in seen:
                    seen.add(key)
                    cycles.append(cyc)
    cycles.sort(key=lambda c: (len(c), min((p.a, p.b) for p in c)))
    say("(R3) %d start points (u + v phi)/D in [0,1), D <= 6: every orbit is eventually periodic (T^n x lies in (1/D)Z[phi] with bounded conjugate); distinct cycles found: %d" % (nstart, len(cycles)))
    say("   threshold test: Q is BAD for a cycle if no cycle point z satisfies ||q z|| >= 1/(phi^2 Q) for all q <= Q")
    say("   length  contains rational  smallest point (decimal)         bad Q <= 30   G2 threshold 1/(9Q^4) met for all Q <= 30")
    for cy in cycles:
        bad = []
        for Q in range(1, 31):
            good = False
            for z in cy:
                ok = True
                for q in range(1, Q + 1):
                    dz = dist_int(E(q) * z)
                    if (dz * PHI2 * E(Q) - ONE).sgn() < 0:
                        ok = False
                        break
                if ok:
                    good = True
                    break
            if not good:
                bad.append(Q)
        zmin = min(cy, key=lambda p: p.val())
        g2ok = True
        for Q in range(1, 31):
            good = False
            for z in cy:
                if all((dist_int(E(q) * z) * E(9 * Q ** 4) - ONE).sgn() >= 0 for q in range(1, Q + 1)):
                    good = True
                    break
            g2ok = g2ok and good
        if cy != (ZERO,):
            require(g2ok, "Theorem G2 must hold on every cycle other than {0}")
        say("   %5d   %-16s  %-12s %-26s %-30s %s" % (len(cy), "yes" if any(p.b == 0 and p.a != 0 for p in cy) else ("zero only" if cy == (ZERO,) else "no"),
                                              rd(zmin.val(), 5), "", bad if len(bad) < 12 else str(bad[:6]) + "... (%d values)" % len(bad),
                                              ("yes" if g2ok else "no (x terminates)")))
    # witness: cycle (001)^oo, Q = 5
    z0 = E(Fr(-1, 2), Fr(1, 2))  # (phi - 1)/2 = 1/(2 phi)
    cyc = [z0]
    while True:
        nx, _d = T_phi(cyc[-1])
        if nx == z0:
            break
        cyc.append(nx)
    require(len(cyc) == 3)
    say("witness: x = (phi-1)/2 = 1/(2 phi) is irrational over Q; T^n x runs through the 3-cycle (001)^oo = {(phi-1)/2, 1/2, phi/2} forever (x = 0.(001)^oo).")
    Q = 5
    say("   Q = 5, threshold 1/(phi^2 Q) = %s:" % rd(Decimal(1) / (PHI2.val() * 5), 5))
    for z in cyc:
        best = None
        for q in range(1, Q + 1):
            dz = dist_int(E(q) * z)
            if (dz * PHI2 * E(Q) - ONE).sgn() < 0:
                best = (q, dz)
                break
        require(best is not None, "every cycle point has a violating multiplier at Q = 5")
        say("      z = %s: q = %d gives ||q z|| = %s < threshold" % (rd(z.val(), 5), best[0], rd(best[1].val(), 5)))
    say("   hence for x = (phi-1)/2, Q = 5 and every N the inequality ||q T^n x|| >= 1/(phi^2 Q) fails for some q <= 5 at every n >= N: the naive linear-constant orbit theorem is false for a non-terminating x (and Q = 21, 22 fail too)")
    say()
    return None


def sec_golden_positive():
    say("== 10. Restricted analogues that hold, with finite support")
    # Theorem G1 numeric: x outside Q(sqrt5)
    prec = 120
    with localcontext() as c:
        c.prec = prec
        r5 = Decimal(5).sqrt()
        phi = (1 + r5) / 2
        r2 = Decimal(2).sqrt()
        pi = pi_dec(100)
        targets = [("sqrt2", r2), ("pi", pi), ("e", Decimal(1).exp())]
    say("Theorem G1 (power form): number of n in [0,200) at which ALL q <= Q satisfy ||q phi^n x|| >= 1/(3 Q^2)  (finite measurement)")
    say("   x            Q=1   Q=2   Q=4   Q=8   Q=16   Q=32   last such n < 200")
    with localcontext() as c:
        c.prec = 140
        r5 = Decimal(5).sqrt()
        phi = (1 + r5) / 2
        tg = [("sqrt2", Decimal(2).sqrt()), ("pi", pi_dec(120)), ("e", Decimal(1).exp()), ("sqrt3", Decimal(3).sqrt()),
              ("sqrt5", r5), ("phi/3", phi / 3), ("1/7", Decimal(1) / 7)]
        for (nm, xv) in tg:
            cnts = []
            last = None
            for Q in (1, 2, 4, 8, 16, 32):
                cur = xv
                k = 0
                for n in range(0, 200):
                    good = True
                    for q in range(1, Q + 1):
                        w = q * cur
                        fr = w - int(w)
                        if min(fr, 1 - fr) * 3 * Q * Q < 1:
                            good = False
                            break
                    if good:
                        k += 1
                        if Q == 32:
                            last = n
                    cur = cur * phi
                cnts.append(k)
            say("   %-10s %5d %5d %5d %5d %6d %6d   %s" % (nm, cnts[0], cnts[1], cnts[2], cnts[3], cnts[4], cnts[5], last))
    say("   for x in Q(sqrt5) and Q >= D(x) (D = 1, 3, 7 for sqrt5, phi/3, 1/7) only finitely many n are good; for x outside Q(sqrt5) a large proportion of n is good (Theorem G1 guarantees at least one n >= N for every N and Q)")
    # certified digits and frequencies
    S = 10 ** 720
    consts = {}
    consts["sqrt2-1"] = (isqrt(2 * S * S) - S - 2, isqrt(2 * S * S) - S + 2)
    a5 = arctan_inv_int(5, S)
    a239 = arctan_inv_int(239, S)
    pv = 16 * a5 - 4 * a239 - 3 * S
    consts["pi-3"] = (pv - 10 ** 4, pv + 10 ** 4)
    ev = 0
    fct = 1
    for k in range(0, 450):
        if k:
            fct *= k
        ev += S // fct
    consts["e-2"] = (ev - 2 * S - 1000, ev - 2 * S + 1000)
    ND = 2500
    say("Finite measurement: first %d greedy phi-digits (certified: x enclosed in intervals of widths <= 2e-716 whose endpoints give identical digits; digit loss is 0.209 per step)" % ND)
    words = ["0", "1", "00", "01", "10", "000", "001", "010", "100", "101"]
    for nm, (lo, hi) in consts.items():
        dl = greedy_digits_int(lo, S, ND)
        dh = greedy_digits_int(hi, S, ND)
        require(dl == dh, "digits certified")
        ds = "".join(map(str, dl))
        require("11" not in ds)
        say("   %s = 0.%s..." % (nm, ds[:50]))
        cells = []
        for w in words:
            cnt = sum(1 for i in range(0, ND - len(w) + 1) if ds.startswith(w, i))
            freq = Decimal(cnt) / (ND - len(w) + 1)
            cells.append("%s: %s/%s" % (w, rd(freq, 4), rd(markov_mass(w).val(), 4)))
        say("      freq/Parry:  " + "  ".join(cells))
    say("      (equipartition would give 1/2 for the digit 1; the observed frequency tracks the Parry mass 0.2764; finite digit counts are measurements, never evidence of normality)")
    say()


def main():
    sec_family()
    sec_counts()
    sec_neighbours()
    sec_controls()
    sec_liouville()
    sec_roots()
    sec_golden()
    sec_golden_positive()
    say("== 11. exact requirements evaluated without failure: %d" % NCHECK[0])
    sys.stdout.buffer.write(("\n".join(OUT) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
