"""Phase 79 Package E: exact checker for the algebraic-base zero-run study.

Stdlib only.  Proof-bearing statements use integers, Fractions and exact
number-field arithmetic (isolating intervals refined until a sign is decided).
Decimal logarithms appear only in lines marked 'display'.  No `assert` is used,
so `python3 -I -B` and `python3 -I -B -O` must print byte-identical output.
Finite computations below are finite measurements, not proofs of any limsup.
"""
from decimal import Decimal, getcontext, ROUND_FLOOR
from fractions import Fraction as Fr
from math import comb, gcd, isqrt
from itertools import product

getcontext().prec = 40
OUT = []


def say(*a):
    OUT.append(" ".join(str(t) for t in a))


def require(cond, msg="failed exact check"):
    if not cond:
        raise ArithmeticError(msg)


# --------------------------------------------------------------------------
# interval helpers and exact number fields K = Q(theta)
# --------------------------------------------------------------------------
def ivmul(a, b):
    p = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(p), max(p))


def ipoly(c, iv):
    r = (c[-1], c[-1])
    for ci in reversed(c[:-1]):
        m = ivmul(r, iv)
        r = (m[0] + ci, m[1] + ci)
    return r


def sgn(v):
    return (v > 0) - (v < 0)


class Field:
    def __init__(self, name, poly, lo, hi):
        self.name = name
        self.f = [Fr(c) for c in poly]
        self.n = len(poly) - 1
        require(self.f[-1] == 1)
        if self.n == 1:
            self.lo = self.hi = -self.f[0]
            self.sl = 0
        else:
            self.lo, self.hi = Fr(lo), Fr(hi)
            fl, fh = self.peval(self.lo), self.peval(self.hi)
            require(fl * fh < 0, "root not isolated")
            d = [i * self.f[i] for i in range(1, self.n + 1)]
            iv = ipoly(d, (self.lo, self.hi))
            require(iv[0] > 0 or iv[1] < 0, "derivative changes sign")
            self.sl = sgn(fl)

    def peval(self, x):
        r = Fr(0)
        for c in reversed(self.f):
            r = r * x + c
        return r

    def refine(self):
        if self.lo == self.hi:
            return
        m = (self.lo + self.hi) / 2
        fm = self.peval(m)
        require(fm != 0, "rational root of irreducible polynomial")
        if sgn(fm) == self.sl:
            self.lo = m
        else:
            self.hi = m


class Elt:
    __slots__ = ("K", "c")

    def __init__(self, K, c):
        self.K, self.c = K, c

    @staticmethod
    def const(K, v):
        c = [Fr(0)] * K.n
        c[0] = Fr(v)
        return Elt(K, c)

    @staticmethod
    def theta(K):
        require(K.n >= 2)
        c = [Fr(0)] * K.n
        c[1] = Fr(1)
        return Elt(K, c)

    def __add__(a, b):
        if not isinstance(b, Elt):
            b = Elt.const(a.K, b)
        return Elt(a.K, [x + y for x, y in zip(a.c, b.c)])

    __radd__ = __add__

    def __neg__(a):
        return Elt(a.K, [-x for x in a.c])

    def __sub__(a, b):
        if not isinstance(b, Elt):
            b = Elt.const(a.K, b)
        return Elt(a.K, [x - y for x, y in zip(a.c, b.c)])

    def __rsub__(a, b):
        return (-a) + b

    def __mul__(a, b):
        K, n = a.K, a.K.n
        if not isinstance(b, Elt):
            return Elt(K, [x * Fr(b) for x in a.c])
        prod = [Fr(0)] * (2 * n - 1)
        for i, x in enumerate(a.c):
            if x != 0:
                for j, y in enumerate(b.c):
                    prod[i + j] += x * y
        for i in range(2 * n - 2, n - 1, -1):
            t = prod[i]
            if t != 0:
                for j in range(n):
                    prod[i - n + j] -= t * K.f[j]
                prod[i] = Fr(0)
        return Elt(K, prod[:n])

    __rmul__ = __mul__

    def iv(a):
        return ipoly(a.c, (a.K.lo, a.K.hi))

    def sign(a):
        if all(x == 0 for x in a.c):
            return 0
        while True:
            lo, hi = a.iv()
            if lo > 0:
                return 1
            if hi < 0:
                return -1
            a.K.refine()

    def cmp(a, b):
        return (a - b).sign()

    def pw(a, k):
        r, base = Elt.const(a.K, 1), a
        while k:
            if k & 1:
                r = r * base
            k >>= 1
            if k:
                base = base * base
        return r

    def inv(a):
        K, n = a.K, a.K.n
        cols = []
        t = Elt.theta(K) if n >= 2 else None
        cur = a
        for j in range(n):
            cols.append(cur.c[:])
            if j + 1 < n:
                cur = cur * t
        M = [[cols[j][i] for j in range(n)] + [Fr(1 if i == 0 else 0)] for i in range(n)]
        for i in range(n):
            piv = next(r for r in range(i, n) if M[r][i] != 0)
            M[i], M[piv] = M[piv], M[i]
            pv = M[i][i]
            M[i] = [v / pv for v in M[i]]
            for r in range(n):
                if r != i and M[r][i] != 0:
                    fct = M[r][i]
                    M[r] = [u - fct * v for u, v in zip(M[r], M[i])]
        return Elt(K, [M[i][n] for i in range(n)])

    def floor(a):
        K = a.K
        n = (a.iv()[0].numerator) // (a.iv()[0].denominator)
        while (a - (n + 1)).sign() >= 0:
            n += 1
        while (a - n).sign() < 0:
            n -= 1
        return n

    def approx(a, bits=240):
        eps = Fr(1, 2 ** bits)
        while True:
            lo, hi = a.iv()
            if hi - lo < eps:
                return (lo + hi) / 2
            a.K.refine()


def run_exact(r, b):
    """Smallest k with r*b^k >= 1, minus one (power comparisons, binary search)."""
    one = Elt.const(r.K, 1)
    require(r.sign() > 0 and (one - r).sign() > 0 and (b - one).sign() > 0)

    def P(k):
        return (r * b.pw(k) - one).sign() >= 0

    k = 1
    while not P(k):
        k *= 2
    lo, hi = k // 2, k
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if P(mid):
            hi = mid
        else:
            lo = mid
    return hi - 1


def greedy(x, b, nfrac):
    """Greedy (Renyi) expansion of x>=1 in base b>1: integer digits and nfrac fractional digits."""
    K = x.K
    one = Elt.const(K, 1)
    require(x.cmp(one) >= 0 and b.cmp(one) > 0)
    pws = [one]
    while (x - pws[-1] * b).sign() >= 0:
        pws.append(pws[-1] * b)
    r, ints = x, []
    for k in range(len(pws) - 1, -1, -1):
        d = 0
        while (r - pws[k] * (d + 1)).sign() >= 0:
            d += 1
        ints.append(d)
        r = r - pws[k] * d
    require(r.sign() >= 0 and (one - r).sign() > 0)
    frac = []
    for _ in range(nfrac):
        v = b * r
        d = v.floor()
        frac.append(d)
        r = v - d
    return ints, frac


def lead_zeros(frac):
    for i, d in enumerate(frac):
        if d != 0:
            return i
    return None


def hyp_lower(x, b):
    one = Elt.const(x.K, 1)
    return (b - one).sign() > 0 and (x - b).sign() > 0 and (one - (x - b)).sign() > 0 \
        and (b * b - x).sign() > 0


def dln(fr):
    fr = Fr(fr)
    return Decimal(fr.numerator).ln() - Decimal(fr.denominator).ln()


def d4(v):
    return format(v.quantize(Decimal("0.0001")), "f")


def d3(v):
    return format(v.quantize(Decimal("0.001")), "f")


def floor_d4(v):
    """Display of a certified LOWER bound: rounds toward -infinity (never up).

    The 1e-30 guard absorbs the <1e-38 error of 40-digit Decimal logarithms.
    Every printed '>=' bound goes through floor_d3/floor_d4; d3/d4 (round half
    even) are used only for measured scores and the like, never for a bound.
    """
    return format((v - Decimal("1e-30")).quantize(Decimal("0.0001"), rounding=ROUND_FLOOR), "f")


def floor_d3(v):
    return format((v - Decimal("1e-30")).quantize(Decimal("0.001"), rounding=ROUND_FLOOR), "f")


def floor_fr3(fr):
    """Exact floor to 3 decimals of a nonnegative Fraction (a certified lower bound)."""
    fr = Fr(fr)
    k = (fr.numerator * 1000) // fr.denominator
    return f"{k // 1000}.{k % 1000:03d}"


K1 = Field("Q", [0, 1], 0, 0)
K2 = Field("Q(sqrt2)", [-2, 0, 1], 1, 2)
K3 = Field("Q(cbrt2)", [-2, 0, 0, 1], 1, 2)
K5 = Field("Q(phi)", [-1, -1, 1], 1, 2)
X2 = Elt.theta(K2)
X3 = Elt.theta(K3)
PHI = Elt.theta(K5)


def E(K, v):
    return Elt.const(K, v)


def one_over(a):
    return a.inv()


# --------------------------------------------------------------------------
# Section 1: greedy zero runs against the exact characterisation
# --------------------------------------------------------------------------
def section1():
    say("== S1 greedy beta-expansions: zero run versus k_min characterisation ==")
    # (a) sweeps with rational bases below and above x
    for K, x, name, A, qmax in ((K2, X2, "sqrt2", 3, 28), (K3, X3, "cbrt2", 3, 22)):
        low = high = skipped = 0
        for q in range(1, qmax + 1):
            for p in range(q + 1, 3 * q):
                if gcd(p, q) != 1:
                    continue
                beta = E(K, Fr(p, q))
                d = (beta - x).sign()
                if d == 0:
                    continue
                if d < 0:
                    xx, b, r = x, beta, x - beta
                else:
                    xx, b, r = E(K, A) - x, E(K, A) - beta, beta - x
                ok = hyp_lower(xx, b)
                if not ok:
                    skipped += 1
                    continue
                L = run_exact(r, b)
                ints, frac = greedy(xx, b, L + 3)
                require(ints == [1, 0], "leading digits not 10")
                require(lead_zeros(frac) == L, "greedy zero run differs from k_min")
                require(frac[L] >= 1)
                # logarithmic formula, evaluated in 40-digit Decimal away from integer ties
                rd = Decimal(r.approx(260).numerator) / Decimal(r.approx(260).denominator)
                bd = dln(b.approx(260))
                t = -rd.ln() / bd
                nearest = t.to_integral_value()
                if abs(t - nearest) > Decimal("1e-20"):
                    require(int(t.to_integral_value(rounding="ROUND_CEILING")) - 1 == L)
                if d < 0:
                    low += 1
                else:
                    high += 1
        say(f"sweep x={name}: below-approximants {low}, above-approximants (reflected, A={A}) {high}, outside window {skipped}")
        require(low > 10 and high > 10)

    # (b) exact powers x - beta = beta^-m, and one-sided perturbations
    cases = (("phi", K5, PHI), ("sqrt2", K2, X2), ("cbrt2", K3, X3),
             ("3/2", K1, E(K1, Fr(3, 2))), ("7/5", K1, E(K1, Fr(7, 5))), ("2", K1, E(K1, 2)))
    tot = 0
    for name, K, beta in cases:
        binv = beta.inv()
        ms = []
        for m in range(1, 41):
            pm = binv.pw(m)
            x = beta + pm
            if not hyp_lower(x, beta):
                continue
            ms.append(m)
            ints, frac = greedy(x, beta, m + 3)
            require(ints == [1, 0])
            require(frac == [0] * (m - 1) + [1, 0, 0, 0], "boundary expansion is not 0^(m-1) 1")
            require(run_exact(pm, beta) == m - 1)
            eps = Fr(1, 10 ** 6)
            above = pm * (1 + eps)
            below = pm * (1 - eps)
            require(run_exact(above, beta) == m - 1)
            require(run_exact(below, beta) == m)
            xb = beta + below
            ints, frac = greedy(xb, beta, m + 3)
            require(ints == [1, 0] and lead_zeros(frac) == m)
            tot += 1
        say(f"exact power base {name}: m in window {ms[0]}..{ms[-1]} ({len(ms)} values): L=m-1 at r=beta^-m, L=m just below, m-1 just above")
    say("exact-power cases verified:", tot)

    # (c) the formula must be evaluated by exact comparison: precision-12 decimal fails at powers
    bad = 0
    getcontext().prec = 12
    for base in (3, 5, 7):
        for m in range(1, 61):
            t = (Decimal(base) ** (-m)).ln() / Decimal(base).ln()
            if int((-t).to_integral_value(rounding="ROUND_CEILING")) - 1 != m - 1:
                bad += 1
    getcontext().prec = 40
    say("decimal(12 digits) evaluation of the log formula at r=b^-m, b in {3,5,7}, m=1..60: wrong in", bad, "of 180 cases; exact comparison wrong in 0")
    require(bad > 0)

    # (d) beta = x is excluded: expansion is the finite word 10, zero run undefined
    b = E(K2, Fr(7, 5))
    ints, frac = greedy(b, b, 12)
    require(ints == [1, 0] and frac == [0] * 12)
    require((b - b).sign() == 0)
    say("beta = x: greedy expansion is 10.000... (r = 0, no first nonzero digit), formula undefined, excluded")

    # (e) hypotheses are necessary: x<beta^2 and x-beta<1
    beta, x = X3, X3 + Fr(1, 2)
    require((x - beta * beta).sign() > 0)
    ints, frac = greedy(x, beta, 12)
    require(ints == [1, 0, 0])
    Lformula = run_exact(x - beta, beta)
    Lactual = lead_zeros(frac)
    require(Lformula == 2 and Lactual == 7)
    say("necessity of x<beta^2: beta=cbrt2, x=beta+1/2 has integer digits 100; formula gives L=", Lformula, "but actual zero run is", Lactual)
    beta, x = E(K1, Fr(9, 5)), E(K1, Fr(29, 10))
    require((x - beta).cmp(E(K1, 1)) > 0 and (beta * beta - x).sign() > 0)
    ints, frac = greedy(x, beta, 6)
    require(ints == [1, 1])
    # Lemma 1(3) holds only on [beta^-m, min(beta^-m+1, beta^2-beta)): beta=sqrt2, m=2, r=3/5
    beta, r = X2, E(K1, Fr(3, 5))
    rr = E(K2, Fr(3, 5))
    require(rr.cmp(beta.inv().pw(2)) >= 0 and rr.cmp(beta.inv()) < 0)
    x = beta + rr
    require((x - beta * beta).sign() > 0)
    ints, frac = greedy(x, beta, 20)
    require(ints == [1, 0, 0] and lead_zeros(frac) == 12)
    say("necessity of the cap r<beta^2-beta in Lemma 1(3): beta=sqrt2, r=3/5 lies in [beta^-2,beta^-1) but x=beta+r>beta^2: integer digits 100, actual zero run 12 (not m-1=1)")
    say("necessity of x-beta<1: beta=9/5, x=29/10 has integer digits 11 (not 10)")

    # (f) explicit windows for x=sqrt2, A=3
    s = X2
    cases = ((Fr(1189, 1000), False), (Fr(1190, 1000), True), (Fr(1414, 1000), True))
    for beta, expect in cases:
        require(hyp_lower(s, E(K2, beta)) == expect)
    A = 3
    xr = E(K2, A) - s
    for beta, expect in ((Fr(174, 100), True), (Fr(17408, 10000), False), (Fr(2, 1), False)):
        bb = E(K2, A) - E(K2, beta)
        require((E(K2, beta) - s).sign() > 0)
        okh = hyp_lower(xr, bb)
        require(okh == expect)
    say("window x=sqrt2, A=3: lower edge 2^(1/4)=1.1892.. (1.189 fails, 1.190 passes); upper edge A-sqrt(A-x)=1.7407.. (1.74 passes, 1.7408 fails)")


# --------------------------------------------------------------------------
# Section 2: reflection height constants
# --------------------------------------------------------------------------
def reflect_poly(P, A):
    n = len(P) - 1
    Q = [0] * (n + 1)
    for i, a in enumerate(P):
        for j in range(i + 1):
            Q[j] += a * comb(i, j) * A ** (i - j) * (-1) ** j
    return Q


def ksharp(d, A):
    return max(sum(comb(i, j) * A ** (i - j) for i in range(j, d + 1)) for j in range(d + 1))


def content(P):
    g = 0
    for a in P:
        g = gcd(g, abs(a))
    return g


def section2():
    say("== S2 reflection t -> A - t: naive height comparison ==")
    for d, A in product((1, 2, 3, 4), (3, 4, 5)):
        K = ksharp(d, A)
        bound = Fr((A + 1) ** (d + 1) - 1, A)
        require(K <= bound)
        P = [1] * (d + 1)
        Q = reflect_poly(P, A)
        require(max(abs(a) for a in Q) == K, "sharp constant not attained by 1+t+...+t^d")
        require(reflect_poly(Q, A) == P, "reflection is not an involution")
    say("sharp constant K(d,A)=max_j sum_{i>=j} C(i,j)A^(i-j) <= ((A+1)^(d+1)-1)/A, attained by P=1+t+...+t^d (d<=4, A in 3..5)")
    cnt = viol = 0
    for d, A, cb in ((1, 3, 12), (2, 3, 6), (2, 4, 6), (3, 3, 4), (3, 5, 3)):
        K = ksharp(d, A)
        for P in product(range(-cb, cb + 1), repeat=d + 1):
            if all(a == 0 for a in P):
                continue
            h = max(abs(a) for a in P)
            Q = reflect_poly(list(P), A)
            hq = max(abs(a) for a in Q)
            # degree-lowering case: degrees agree because the leading coefficient is (-1)^n a_n
            n = max(i for i, a in enumerate(P) if a)
            require(Q[n] == (-1) ** n * P[n] and all(q == 0 for q in Q[n + 1:]))
            if content(P) == 1:
                require(content(Q) == 1)
            if hq > K * h or h > K * hq:
                viol += 1
            cnt += 1
    require(viol == 0)
    say("exhaustive box check, H(Q)<=K H(P) and H(P)<=K H(Q), degree preserved, content preserved:", cnt, "polynomials, violations", viol)
    say("rational example: alpha=7/5 (5t-7, H=7), A=3: 3-alpha=8/5 (5t-8, H=8); K(1,3)=", ksharp(1, 3))
    require(reflect_poly([-7, 5], 3) == [8, -5])
    # reflected minimal polynomials vanish at A - alpha (exact field arithmetic)
    for name, K, alpha, P in (("phi", K5, PHI, [-1, -1, 1]), ("cbrt2", K3, X3, [-2, 0, 0, 1]),
                              ("sqrt2", K2, X2, [-2, 0, 1])):
        Q = reflect_poly(P, 3)
        val = E(K, 0)
        pw_ = E(K, 1)
        beta = E(K, 3) - alpha
        for a in Q:
            val = val + pw_ * a
            pw_ = pw_ * beta
        require(val.sign() == 0 and content(Q) == 1)
        say(f"  alpha={name}: P={P}, Q=P(3-t)={Q}, Q(3-alpha)=0 exactly, H {max(map(abs, P))} -> {max(map(abs, Q))}")
    # upper approximants with an exact power: beta - x = (A-beta)^(-m)
    cnt = 0
    for m in range(3, 31):
        b = PHI
        xr = b + b.inv().pw(m)
        beta, x = E(K5, 3) - b, E(K5, 3) - xr
        require((beta - x).cmp(b.inv().pw(m)) == 0 and (x - 1).sign() > 0)
        require(hyp_lower(E(K5, 3) - x, E(K5, 3) - beta))
        require(run_exact(beta - x, E(K5, 3) - beta) == m - 1)
        cnt += 1
    say("  reflected exact powers, beta=3-phi above x=3-phi-phi^-m, working base phi: L=m-1 for m=3..30 (x>1 needs m>=3);", cnt, "cases")


# --------------------------------------------------------------------------
# integer representation of Q(sqrt2) and rational-interval zero runs
# --------------------------------------------------------------------------
def sgn_q2(a, b):
    """sign of a + b*sqrt2 for integers a, b."""
    if a >= 0 and b >= 0:
        return 0 if (a == 0 and b == 0) else 1
    if a <= 0 and b <= 0:
        return -1
    if a > 0:       # a>0, b<0: sign of a^2 - 2b^2
        return sgn(a * a - 2 * b * b)
    return sgn(2 * b * b - a * a)    # a<0, b>0


def run_q2(rn, rd, b0, b1, bd):
    """zero run of r=rn/rd in base b=(b0+b1 sqrt2)/bd (b>1, 0<r<1); returns L."""
    require(rn > 0 and rn < rd and sgn_q2(b0 - bd, b1) > 0)
    S0, S1, D = rn, 0, rd
    L = 0
    while True:
        T0 = S0 * b0 + 2 * S1 * b1
        T1 = S0 * b1 + S1 * b0
        TD = D * bd
        if sgn_q2(T0 - TD, T1) >= 0:      # s*b >= 1: first nonzero digit
            return L
        S0, S1, D = T0, T1, TD
        L += 1


def run_rat(rn, rd, p, q):
    require(0 < rn < rd and p > q > 0)
    A, B, L = rn, rd, 0
    while A * p < B * q:
        A *= p
        B *= q
        L += 1
    return L


def sqrt2_iv(m):
    s = isqrt(2 * 10 ** (2 * m))
    return Fr(s, 10 ** m), Fr(s + 1, 10 ** m)


def e_iv(N=60):
    s = Fr(0)
    f = 1
    for k in range(N + 1):
        if k:
            f *= k
        s += Fr(1, f)
    return s, s + Fr(1, f * N)


def cf_terms(lo, hi, maxn):
    out = []
    for _ in range(maxn):
        a, b = lo.numerator // lo.denominator, hi.numerator // hi.denominator
        if a != b:
            break
        out.append(a)
        lo, hi = lo - a, hi - a
        if lo == 0:
            break
        lo, hi = 1 / hi, 1 / lo
    return out


def convergents(cf):
    h0, h1, k0, k1 = 1, cf[0], 0, 1
    res = [(h1, k1)]
    for a in cf[1:]:
        h0, h1 = h1, a * h1 + h0
        k0, k1 = k1, a * k1 + k0
        res.append((h1, k1))
    return res


# --------------------------------------------------------------------------
# Section 3: controls and the score table
# --------------------------------------------------------------------------
def score_row(L, b_fr, H, r_lo, r_hi):
    lnb, lnH = dln(b_fr), Decimal(H).ln()
    lam = Decimal(L) * lnb
    ar_lo, ar_hi = -dln(r_hi), -dln(r_lo)
    # exact bracket => -log r - log b <= L log b < -log r
    require(ar_lo - lnb - Decimal("1e-30") <= lam < ar_hi + Decimal("1e-30"))
    return lam / lnH, ar_lo / lnH, lnb / lnH


def section3():
    say("== S3 controls: rational, quadratic, cubic, e, Liouville ==")
    # rational x = 3/2, d = 1
    x = Fr(3, 2)
    say("rational x=3/2 (lower base beta=(3q-1)/(2q), r=1/(2q), H=(3q-1)/2; upper base A-beta with A=3, same r and b):")
    last = None
    for q in (3, 5, 9, 17, 33, 65, 129, 257, 1025, 4097, 2 ** 20 + 1):
        p = (3 * q - 1) // 2
        require(gcd(p, q) == 1 and Fr(3, 2) - Fr(p, q) == Fr(1, 2 * q))
        L = run_rat(1, 2 * q, p, q)
        # exact bracket in integers
        require(Fr(p, q) ** (-(L + 1)) <= Fr(1, 2 * q) < Fr(p, q) ** (-L))
        sc, e, _ = score_row(L, Fr(p, q), p, Fr(1, 2 * q), Fr(1, 2 * q))
        pu = (3 * q + 1) // 2
        require(Fr(pu, q) - x == Fr(1, 2 * q) and 3 - Fr(pu, q) == Fr(p, q))
        Hu = max(pu, q)
        Hr = max(abs(3 * q - pu), q)
        require(Hr == p)
        say(f"  q={q}: L={L}, H(lower)={p}, H(upper)={pu}, H(reflected upper)={p}, score={d4(sc)}, -log r/log H={d4(e)}")
        last = sc
    say("  score fluctuates within log(b)/log(H) of -log r/log H, which decreases to 1 (rational x: S_d(x)=1, proof in README); finite measurement only")

    # sqrt2: Pell convergents on both sides, d = 1
    say("quadratic x=sqrt2, d=1, Pell convergents (p^2-2q^2=-1 below, +1 above, A=3):")
    s_lo, s_hi = sqrt2_iv(60)
    rows = 0
    for sign_, label in ((-1, "below"), (1, "above")):
        p, q = (1, 1) if sign_ < 0 else (3, 2)
        for i in range(9):
            require(p * p - 2 * q * q == sign_)
            # exact: r = |sqrt2 - p/q| = 1/(q(p+q sqrt2)); r in Q(sqrt2) integer form
            if sign_ < 0:
                b0, b1, bd = p, 0, q
                # r = sqrt2 - p/q = (2q^2-p^2)/(q (q sqrt2 + p)) ; use rational enclosure instead
                r_lo, r_hi = s_lo - Fr(p, q), s_hi - Fr(p, q)
            else:
                b0, b1, bd = 3 * q - p, 0, q
                r_lo, r_hi = Fr(p, q) - s_hi, Fr(p, q) - s_lo
            bfr = Fr(b0, bd)
            # certified window test (interval): lower: b<x, x-b<1, x<b^2 ; reflected likewise with x'=3-x
            if sign_ < 0:
                okw = (bfr > 1 and bfr < s_lo and s_hi - bfr < 1 and s_hi < bfr * bfr)
            else:
                xr_lo, xr_hi = 3 - s_hi, 3 - s_lo
                okw = (bfr > 1 and bfr < xr_lo and xr_hi - bfr < 1 and xr_hi < bfr * bfr)
            if okw:
                Ln = run_rat(r_lo.numerator, r_lo.denominator, bfr.numerator, bfr.denominator)
                Lm = run_rat(r_hi.numerator, r_hi.denominator, bfr.numerator, bfr.denominator)
                require(Ln == Lm, "interval straddles a cell boundary")
                # independent route: the greedy algorithm itself, in exact Q(sqrt2) arithmetic
                if sign_ < 0:
                    gx, gb = X2, E(K2, bfr)
                else:
                    gx, gb = E(K2, 3) - X2, E(K2, bfr)
                gints, gfrac = greedy(gx, gb, Ln + 2)
                require(gints == [1, 0] and lead_zeros(gfrac) == Ln, "greedy zero run differs on Pell row")
                H = p if sign_ < 0 else max(p, q)
                sc, e, _ = score_row(Ln, bfr, H, r_lo, r_hi)
                if i in (2, 4, 6, 8):
                    say(f"  {label} p/q={p}/{q}: window ok, L={Ln}, H={H}, score={d4(sc)}")
                rows += 1
            elif i < 3:
                say(f"  {label} p/q={p}/{q}: outside window")
            p, q = 3 * p + 4 * q, 2 * p + 3 * q
    require(rows > 10)
    say("  scores fluctuate around 2 (mu(sqrt2)=2: Dirichlet and Roth/Liouville, external input); finite table only")

    # cubic x = cbrt2: convergents (d=1) and a finite quadratic search (d=2)
    say("cubic x=cbrt2, d=1: exact convergents of the continued fraction (Q(cbrt2) arithmetic):")
    y, cf = X3, []
    for _ in range(14):
        a = y.floor()
        cf.append(a)
        y = (y - a).inv()
    require(cf[:8] == [1, 3, 1, 5, 1, 1, 4, 1])
    cvs = convergents(cf)
    shown = 0
    for (p, q) in cvs:
        beta = E(K3, Fr(p, q))
        d = (beta - X3).sign()
        require(d != 0)
        if d < 0:
            xx, b, r = X3, beta, X3 - beta
        else:
            xx, b, r = E(K3, 3) - X3, E(K3, 3) - beta, beta - X3
        if not hyp_lower(xx, b):
            continue
        L = run_exact(r, b)
        ints, frac = greedy(xx, b, L + 2)
        require(ints == [1, 0] and lead_zeros(frac) == L)
        rb = r.approx(260)
        H = max(p, q) if d < 0 else max(abs(3 * q - p), q)
        Hn = max(p, q)
        sc, e, _ = score_row(L, b.approx(260), Hn, rb, rb)
        shown += 1
        if shown <= 8 or shown % 2 == 0:
            say(f"  p/q={p}/{q} ({'below' if d < 0 else 'above'}): L={L}, H={Hn}, H(reflected)={H}, score={d4(sc)}")
    say("  cf of cbrt2 begins", cf[:8], "; w_1^*(cbrt2)=1 by Roth (external)")
    # quadratic search: all primitive aX^2+bX+c, |coeff|<=T
    T = 30
    xlo, xhi = None, None
    for _ in range(200):
        X3.K.refine()
    xlo, xhi = X3.K.lo, X3.K.hi
    require(xhi - xlo < Fr(1, 10 ** 40))
    m = 45
    best = []
    for a in range(1, T + 1):
        for b in range(-T, T + 1):
            for c in range(-T, T + 1):
                if gcd(gcd(a, abs(b)), abs(c)) != 1:
                    continue
                D = b * b - 4 * a * c
                if D <= 0:
                    continue
                sq = isqrt(D)
                if sq * sq == D:
                    continue
                H = max(a, abs(b), abs(c))
                if H < 10:
                    continue
                sl = Fr(isqrt(D * 10 ** (2 * m)), 10 ** m)
                sh = sl + Fr(1, 10 ** m)
                for sgn_ in (1, -1):
                    if sgn_ > 0:
                        al, ah = (-b + sl) / (2 * a), (-b + sh) / (2 * a)
                    else:
                        al, ah = (-b - sh) / (2 * a), (-b - sl) / (2 * a)
                    if ah < xlo - Fr(1, 10) or al > xhi + Fr(1, 10):
                        continue
                    # |x - alpha| <= max(|xhi-al|, |xlo-ah|)
                    r_hi = max(abs(xhi - al), abs(xlo - ah))
                    if r_hi == 0 or r_hi >= 1:
                        continue
                    e_lo = -dln(r_hi) / Decimal(H).ln()
                    best.append((e_lo, H, a, b, c, sgn_))
    best.sort(reverse=True)
    say("  finite search, all primitive real quadratics with 10<=H<=30 (certified lower bounds -log|x-alpha|/log H):")
    for e_lo, H, a, b, c, sg in best[:3]:
        say(f"    ({a},{b},{c}) H={H} exponent>={floor_d3(e_lo)}")
    say("  external: w_2^*(cbrt2)=2 (Davenport-Schmidt 1967 for >=, Liouville for <=), i.e. S_2=3 asymptotically; this finite search does not certify it")

    # e with d=1, A=4
    say("transcendental x=e, d=1 (Euler continued fraction [2;1,2,1,1,4,...]; A=4):")
    elo, ehi = e_iv(60)
    cfe = cf_terms(elo, ehi, 60)
    pattern = [2] + [2 * (k + 1) // 3 if k % 3 == 2 else 1 for k in range(1, len(cfe))]
    require(cfe == pattern and len(cfe) >= 40, "interval cf of e differs from Euler pattern")
    cvs = convergents(cfe[:34])
    shown = 0
    for k, (p, q) in enumerate(cvs):
        beta = Fr(p, q)
        if beta < elo:
            below = True
            xl, xh = elo, ehi
            b = beta
            r_lo, r_hi = elo - beta, ehi - beta
            okw = b > 1 and b < xl and xh - b < 1 and xh < b * b
            H = p
        else:
            below = False
            b = 4 - beta
            xl, xh = 4 - ehi, 4 - elo
            r_lo, r_hi = beta - ehi, beta - elo
            okw = b > 1 and b < xl and xh - b < 1 and xh < b * b and r_lo > 0
            H = max(p, q)
        if not okw:
            continue
        Ln = run_rat(r_lo.numerator, r_lo.denominator, b.numerator, b.denominator)
        Lm = run_rat(r_hi.numerator, r_hi.denominator, b.numerator, b.denominator)
        require(Ln == Lm)
        sc, e, _ = score_row(Ln, b, max(p, q), r_lo, r_hi)
        shown += 1
        if shown <= 4 or shown % 5 == 0:
            say(f"  k={k} p/q={p}/{q} ({'below' if below else 'above'}): L={Ln}, H(alpha)={max(p, q)}, score={d4(sc)}")
    say("  cf of e checked against Euler's pattern for", len(cfe), "terms by interval arithmetic; mu(e)=2 (Euler; Cohn 2006) is external")

    # Liouville number
    say("Liouville x=1+sum_{k>=1}10^-k!, d=1, base beta_n = n-th truncation:")
    fact = [1, 1, 2, 6, 24, 120, 720]
    for n in range(1, 5):
        Nn = 10 ** fact[n] + sum(10 ** (fact[n] - fact[k]) for k in range(1, n + 1))
        Dn = 10 ** fact[n]
        require(gcd(Nn, Dn) == 1)
        eps = Fr(2, 10 ** (fact[n + 2] - fact[n + 1]))
        r_lo = Fr(1, 10 ** fact[n + 1])
        r_hi = r_lo * (1 + eps)
        b = Fr(Nn, Dn)
        xh = b + r_hi
        require(b > 1 and xh - b < 1 and xh < b * b)
        Ln = run_rat(r_lo.numerator, r_lo.denominator, Nn, Dn)
        Lm = run_rat(r_hi.numerator, r_hi.denominator, Nn, Dn)
        require(Ln == Lm)
        sc, e, _ = score_row(Ln, b, Nn, r_lo, r_hi)
        say(f"  n={n}: H={Nn}, L={Ln}, score={d4(sc)}, -log r/log H >= {floor_d4(e)} (certified), heuristic limit n+1={n + 1}")
    say("  mu=infinity (Liouville 1844/1851, external); table shows growth only")

    # finite plateau: three numbers, identical runs
    say("finite-run control: sqrt2 (degree 2), x_C rational (60 digits), x_B = sqrt2 + 1e-60*Lambda (Liouville perturbation, transcendental):")
    m = 100
    s_lo, s_hi = sqrt2_iv(m)
    xC = Fr(isqrt(2 * 10 ** 120), 10 ** 60)
    lam_lo = 1 + sum(Fr(1, 10 ** fact[k]) for k in range(1, 5))
    lam_hi = lam_lo + Fr(2, 10 ** 120)
    ivs = {"A": (s_lo, s_hi), "C": (xC, xC),
           "B": (s_lo + lam_lo / 10 ** 60, s_hi + lam_hi / 10 ** 60)}
    p, q = 7, 5
    runs = []
    while q < 10 ** 12:
        b = Fr(p, q)
        Ls = set()
        for key, (xl, xh) in ivs.items():
            require(b > 1 and b < xl and xh - b < 1 and xh < b * b)
            r_lo, r_hi = xl - b, xh - b
            Ls.add(run_rat(r_lo.numerator, r_lo.denominator, p, q))
            Ls.add(run_rat(r_hi.numerator, r_hi.denominator, p, q))
        require(len(Ls) == 1, "runs differ")
        runs.append((q, Ls.pop()))
        p, q = 3 * p + 4 * q, 2 * p + 3 * q
    say("  identical zero runs for all", len(runs), "Pell bases below sqrt2 with q <= 10^12:", [L for _, L in runs[:6]], "...")
    say("  x_A: S_d=2 (all d>=1); x_C: S_d=1 (all d); x_B: S_2=infinity via translates r_n+sqrt2 (below); none of this is visible in the finite runs")
    # translates of x_B
    for n in range(1, 4):
        lam_n = 1 + sum(Fr(1, 10 ** fact[k]) for k in range(1, n + 1))
        r0 = lam_n / 10 ** 60            # alpha_n = r0 + sqrt2
        rl = (lam_lo - lam_n) / 10 ** 60
        rh = (lam_hi - lam_n) / 10 ** 60
        require(rl > 0)
        b0, b1, bd = r0.numerator, r0.denominator, r0.denominator
        # alpha = (r0num + r0den sqrt2)/r0den
        Ln = run_q2(rl.numerator, rl.denominator, b0, b1, bd)
        Lm = run_q2(rh.numerator, rh.denominator, b0, b1, bd)
        require(Ln == Lm)
        p_, q_ = r0.numerator, r0.denominator
        H = max(q_ * q_, 2 * abs(p_) * q_, abs(p_ * p_ - 2 * q_ * q_))
        bfr = r0 + (s_lo + s_hi) / 2
        sc = Decimal(Ln) * dln(bfr) / Decimal(H).ln()
        pred = Decimal(60 + fact[n + 1]) / (2 * Decimal(60 + fact[n]))
        require(abs(sc - pred) < Decimal("0.02"))
        say(f"  translate alpha_{n} = 10^-60*lambda_{n}+sqrt2: L={Ln}, H has {len(str(H))} digits, score={d4(sc)}, heuristic (60+(n+1)!)/(2(60+n!))={d4(pred)}")


# --------------------------------------------------------------------------
# Section 4: restricted families
# --------------------------------------------------------------------------
def section4():
    say("== S4 restricted families ==")
    # quadratic units: roots of t^2 - a t + eps, eps = +-1
    lo_, hi_ = Fr(1, 10), Fr(10)
    inside = []
    maxa = 0
    for a in range(-300, 301):
        for eps in (1, -1):
            D = a * a - 4 * eps
            if D < 0:
                continue
            sq = isqrt(D)
            m = 30
            sl = Fr(isqrt(D * 10 ** (2 * m)), 10 ** m)
            sh = sl + Fr(1, 10 ** m)
            for ivr in ((Fr(a, 2) + sl / 2, Fr(a, 2) + sh / 2), (Fr(a, 2) - sh / 2, Fr(a, 2) - sl / 2)):
                if ivr[1] >= lo_ and ivr[0] <= hi_:
                    inside.append((a, eps, ivr))
                    maxa = max(maxa, abs(a))
    require(maxa <= 20, "root in [1/10,10] with |a|>20")
    say("units t^2-a t+-1 with a root in [1/10,10], |a|<=300 scanned:", len(inside), "pairs; max |a| =", maxa, "(proof: |a| <= M+1/delta = 20)")
    # nearest quadratic unit (or +-1) to targets
    for name, xl, xh in (("sqrt2", *sqrt2_iv(30)), ("3/2", Fr(3, 2), Fr(3, 2)), ("e", *e_iv(30))):
        best = None
        for a, eps, ivr in inside + [(0, 0, (Fr(1), Fr(1)))]:
            dist = max(0, ivr[0] - xh, xl - ivr[1])
            if best is None or dist < best:
                best = dist
        require(best > Fr(1, 10))
        say(f"  nearest unit of degree<=2 to x={name}: distance >= {floor_fr3(best)} (a constant, no sequence approaches x)")
    # units of a fixed field: powers of the fundamental unit are a geometric progression
    s_lo, s_hi = sqrt2_iv(40)
    eps0 = 1 + s_lo
    pows = [eps0 ** k for k in range(-6, 7)]
    require(all(pows[i + 1] / pows[i] == eps0 for i in range(len(pows) - 1)))
    say("Q(sqrt2) units +-(1+sqrt2)^k: consecutive ratio 1+sqrt2=2.414..., so every compact subset of (0,inf) contains finitely many")

    # rational translates r + sqrt2: height formula and content
    cnt = 0
    for q in range(1, 61):
        for p in range(-80, 81):
            if gcd(abs(p), q) != 1:
                continue
            P = [p * p - 2 * q * q, -2 * p * q, q * q]
            require(content(P) == 1)
            D = P[1] * P[1] - 4 * P[0] * P[2]
            require(D == 8 * q * q * q * q)       # disc = 8 q^4, not a square: irreducible
            cnt += 1
    say("minimal polynomial of p/q+sqrt2 is q^2 t^2-2pq t+(p^2-2q^2): primitive, disc 8q^4 (irreducible) for", cnt, "reduced fractions")

    # counting exponent of the translate family in [1,3]: N(T) <= C*T
    say("counting translates alpha=p/q+sqrt2 in [1,3] with H(alpha)<=T (exponent gamma=1 expected, Borel-Cantelli bound in README):")
    for T in (10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5):
        cnt = 0
        for q in range(1, isqrt(T) + 1):
            for p in range(-q, 2 * q + 1):
                if sgn_q2(p - q, q) < 0 or sgn_q2(p - 3 * q, q) > 0 or gcd(abs(p), q) != 1:
                    continue
                if max(q * q, 2 * abs(p) * q, abs(p * p - 2 * q * q)) <= T:
                    cnt += 1
        require(0 < cnt <= 2 * T)
        say(f"  T={T}: count={cnt}, count/T={d4(Decimal(cnt) / Decimal(T))}")

    # translates for the named transcendental target e
    say("translate family alpha=p/q+sqrt2 near x=e (A=4), y=e-sqrt2, p/q the continued-fraction convergents of y:")
    s_lo, s_hi = sqrt2_iv(70)
    elo, ehi = e_iv(60)
    ylo, yhi = elo - s_hi, ehi - s_lo
    cfy = cf_terms(ylo, yhi, 60)
    cvs = convergents(cfy[:30])
    rows = []
    for k, (p, q) in enumerate(cvs):
        if q < 2:
            continue
        pq = Fr(p, q)
        if pq < ylo:
            below = True
            r_lo, r_hi = ylo - pq, yhi - pq
            b0, b1, bd = p, q, q          # alpha = (p + q sqrt2)/q
        elif pq > yhi:
            below = False
            r_lo, r_hi = pq - yhi, pq - ylo
            b0, b1, bd = 4 * q - p, -q, q     # A - alpha = (4q-p - q sqrt2)/q
        else:
            continue
        # window (rational interval for x, exact sign test for b in Q(sqrt2))
        if below:
            # b<x: x_lo - b >0 ; x-b<1 ; x<b^2
            xl, xh = elo, ehi
            c_lt = sgn_q2(xl.numerator * bd - b0 * xl.denominator, -b1 * xl.denominator) > 0
            c_gap = sgn_q2(bd - 0, 0) > 0 and (r_hi < 1)
            bb0, bb1, bbd = b0 * b0 + 2 * b1 * b1, 2 * b0 * b1, bd * bd
            c_sq = sgn_q2(bb0 * xh.denominator - xh.numerator * bbd, bb1 * xh.denominator) > 0
        else:
            xl, xh = 4 - ehi, 4 - elo
            c_lt = sgn_q2(xl.numerator * bd - b0 * xl.denominator, -b1 * xl.denominator) > 0
            c_gap = r_hi < 1
            bb0, bb1, bbd = b0 * b0 + 2 * b1 * b1, 2 * b0 * b1, bd * bd
            c_sq = sgn_q2(bb0 * xh.denominator - xh.numerator * bbd, bb1 * xh.denominator) > 0
        if not (c_lt and c_gap and c_sq and sgn_q2(b0 - bd, b1) > 0):
            continue
        Ln = run_q2(r_lo.numerator, r_lo.denominator, b0, b1, bd)
        Lm = run_q2(r_hi.numerator, r_hi.denominator, b0, b1, bd)
        require(Ln == Lm)
        H = max(q * q, 2 * abs(p) * q, abs(p * p - 2 * q * q))
        bfr = Fr(b0, bd) + Fr(b1, bd) * (s_lo + s_hi) / 2
        sc = Decimal(Ln) * dln(bfr) / Decimal(H).ln()
        eT = -dln(r_hi) / Decimal(H).ln()
        rows.append((k, p, q, below, Ln, H, sc, eT, r_hi))
    require(len(rows) >= 6)
    for k, p, q, below, Ln, H, sc, eT, r_hi in rows[:4] + rows[-3:]:
        say(f"  k={k} p/q={p}/{q} ({'below' if below else 'above'}): L={Ln}, H(alpha)~10^{len(str(H)) - 1}, score={d4(sc)}")
    # matched-error comparison with rational convergents of e itself
    cfe = cf_terms(elo, ehi, 60)
    cve = convergents(cfe[:40])
    say("  matched error: height of the translate vs height of the first rational convergent of e with error <= the translate's error:")
    for k, p, q, below, Ln, H, sc, eT, r_hi in rows[3:6]:
        eps = r_hi
        match = next(((a, b) for (a, b) in cve if abs(Fr(a, b) - elo) + (ehi - elo) <= eps), None)
        if match is None:
            continue
        Hm = max(match)
        ratio = Decimal(H).ln() / Decimal(Hm).ln()
        say(f"    translate H~10^{len(str(H)) - 1} vs rational H~10^{len(str(Hm)) - 1} at error <= 10^-{int((-dln(eps) / Decimal(10).ln()).to_integral_value(rounding='ROUND_FLOOR'))}: log-height ratio {d3(ratio)}")
    # translate score of a rational translate target: x = r0 + sqrt2 is quadratic but translates fail
    say("target x=1/3+sqrt2 (quadratic): every alpha=p/q+sqrt2 with p/q!=1/3 has r=|1/3-p/q|>=1/(3q), H~(17/9)q^2: exponent -> 1/2, while d=1 convergents give 2")
    for q in (10 ** 3 + 1, 10 ** 6 + 1, 10 ** 9 + 1):
        p = (q - 1) // 3 if (q - 1) % 3 == 0 else (q + 1) // 3
        require(abs(3 * p - q) == 1)
        H = max(q * q, 2 * p * q, abs(p * p - 2 * q * q))
        e_ = Decimal(3 * q).ln() / Decimal(H).ln()
        say(f"  q={q}: exponent log(3q)/log H = {d4(e_)}")


# --------------------------------------------------------------------------
# Section 5: integer multiplication modulo one in a non-integer base
# --------------------------------------------------------------------------
def lucas(n):
    a, b = 2, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def section5():
    say("== S5 integer-base separation in a non-integer base ==")
    # (a) shift identity fract(beta*fract(y)) = fract(beta*y) fails for beta=phi, y=3/2
    half = PHI * Fr(1, 2)
    require(half.cmp(E(K5, 1)) < 0 and half.sign() > 0)
    f1 = half                              # fract(phi * fract(3/2)) = phi/2
    t = PHI * Fr(3, 2)
    f2 = t - 2                             # fract(phi*3/2) = 3phi/2 - 2
    require(t.cmp(E(K5, 2)) > 0 and t.cmp(E(K5, 3)) < 0 and f2.sign() > 0)
    require((f1 - f2).cmp(E(K5, 2) - PHI) == 0 and (f1 - f2).sign() != 0)
    say("fract(phi*fract(3/2)) - fract(phi*3/2) = 2 - phi != 0: the identity shift(n+i) = fract(b^i shift(n)) of Phase78Multipliers.lean:44-50 needs b in Z")
    # (b) exact counterexample to the conclusion of common_cut for beta=phi, x=phi, Q=1
    one = E(K5, 1)
    cnt = 0
    for n in range(2, 80):
        pn = PHI.pw(n + 1)               # beta^n x = phi^(n+1)
        a = lucas(n + 1)
        diff = pn - a
        require(diff.sign() != 0)
        # (phi+1) |phi^(n+1) - L_(n+1)| < 1, i.e. fails the separation 1 <= (b+1) Q |q b^n x - a| for the nearest integer a
        sig = diff.sign()
        val = (PHI + 1) * diff * sig
        require((one - val).sign() > 0, "separation unexpectedly holds")
        # no other integer is nearer
        require((diff * sig - Fr(1, 2)).sign() < 0)
        cnt += 1
    say("beta=phi, x=phi (irrational), Q=1: for every n in 2..79, (beta+1)|beta^n x - L_(n+1)| = phi^(1-n) < 1, so NO cut n>=2 separates; common_cut's conclusion is false for beta=phi (checked", cnt, "values; all n by phi^(n+1)+(-1/phi)^(n+1)=L_(n+1))")
    # (c) determinant is not an integer: beta=3/2, Q=2, D=(beta+1)Q=5
    beta, Q = Fr(3, 2), 2
    D = (beta + 1) * Q
    hits = []
    for q, qq in product(range(1, Q + 1), repeat=2):
        for a in range(0, 13):
            for aa in range(0, 13):
                lo1, hi1 = Fr(a, q) - 1 / (D * q), Fr(a, q) + 1 / (D * q)
                c = Fr(aa, qq * 1) / beta
                lo2, hi2 = c - 1 / (D * beta * qq), c + 1 / (D * beta * qq)
                lo, hi = max(lo1, lo2), min(hi1, hi2)
                if lo < hi:
                    det = beta * qq * a - q * aa
                    if det != 0:
                        hits.append((q, a, qq, aa, det, (lo + hi) / 2))
    require(hits and all(abs(h[4]) < 1 for h in hits))
    q, a, qq, aa, det, y0 = hits[0]
    say(f"beta=3/2, Q=2, D=5: y={y0} gives |{q}*y-{a}|<1/5 and |{qq}*(3/2)*y-{aa}|<1/5, but (3/2)*{qq}*{a}-{q}*{aa} = {det}, nonzero and not in Z; the integer-base step 'det in Z and |det|<1 => det=0' fails ({len(hits)} such tuples with 0<=a,a'<=12)")
    # (d) rational replacement: threshold 1/((u+v)Q) forces det_v = u q' a - v q a' = 0
    u, v, Q = 3, 2, 2
    Dp = (u + v) * Q
    bad = found = 0
    for q, qq in product(range(1, Q + 1), repeat=2):
        for a in range(-14, 15):
            for aa in range(-14, 15):
                lo1, hi1 = Fr(a, q) - Fr(1, Dp * q), Fr(a, q) + Fr(1, Dp * q)
                c = Fr(aa * v, qq * u)
                lo2, hi2 = c - Fr(v, Dp * u * qq), c + Fr(v, Dp * u * qq)
                if max(lo1, lo2) < min(hi1, hi2):
                    found += 1
                    if u * qq * a - v * q * aa != 0:
                        bad += 1
    require(bad == 0 and found > 0)
    say(f"replacement threshold 1/((u+v)Q) for beta=u/v=3/2, Q=2: {found} compatible consecutive pairs found, every one has u q' a - v q a' = 0 (Lemma R)")
    say("a finite zero run, plateau, or absence of separation cannot certify algebraic degree, transcendence, or beta-normality")


def main():
    section1()
    section2()
    section3()
    section4()
    section5()
    say("ALL CHECKS PASSED")
    print("\n".join(OUT))


main()
